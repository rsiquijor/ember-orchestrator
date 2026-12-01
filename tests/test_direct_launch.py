"""Direct tool-launch tests (Nov 30, 2026, Rom-directed).

Admins can call Metatron tools directly in the MAC chat ("run
Ansible", "show Dashboard", …) — deterministic, $0, no Ember call,
staged approval gates intact. Non-admins get Rom's exact refusal
prompt. Ordinary commands must fall through to Ember untouched.

    python3 -m unittest discover -s tests -v
"""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import serve
from orchestrator.cube_tools import load_catalog
from tests.test_ui import OPERATOR, VIEWER, UiTestCase

ADMIN = {"email": "admin@test.local", "role": "Admin"}
WORKFLOWS = load_catalog()["workflows"]


class TestParse(unittest.TestCase):
    def test_positives(self):
        cases = {
            "run Ansible": ("run_sysops_automation",
                            "Patch servers & network devices (Ansible)"),
            "run terraform": ("run_sysops_automation",
                              "Deploy Kubernetes container (Terraform)"),
            "Run Terraform provision": ("run_sysops_automation",
                                        "Provision server (Terraform)"),
            "run RPA": ("list_workflows", None),
            "launch automate": ("list_workflows", None),
            "show Dashboard": ("list_dashboards", None),
            "open dashboards": ("list_dashboards", None),
            "check watcher": ("get_watcher_status", None),
            "run capacity": ("capacity_report", None),
            "list tickets": ("list_tickets", None),
            "please run ansible": ("run_sysops_automation",
                                   "Patch servers & network devices (Ansible)"),
            "run the ansible": ("run_sysops_automation",
                                "Patch servers & network devices (Ansible)"),
            "run Ansible —": ("run_sysops_automation",
                              "Patch servers & network devices (Ansible)"),
            "run ansible please": ("run_sysops_automation",
                                   "Patch servers & network devices (Ansible)"),
            "run ansible now": ("run_sysops_automation",
                                "Patch servers & network devices (Ansible)"),
            "run ansible!": ("run_sysops_automation",
                             "Patch servers & network devices (Ansible)"),
        }
        for cmd, (tool, arg) in cases.items():
            got = serve.parse_direct_launch(cmd, WORKFLOWS)
            self.assertIsNotNone(got, cmd)
            self.assertEqual(got["steps"][0]["name"], tool, cmd)
            if arg:
                self.assertEqual(
                    got["steps"][0]["arguments"].get("automation"), arg, cmd)

    def test_named_workflow(self):
        got = serve.parse_direct_launch(
            "run rpa watcher status whatsapp", WORKFLOWS)
        self.assertIsNotNone(got)
        self.assertEqual(got["steps"][0]["name"], "run_workflow")
        self.assertEqual(got["steps"][0]["arguments"]["workflow_id"],
                         "watcher-status-whatsapp")

    def test_graph_component(self):
        got = serve.parse_direct_launch("run graph stt-service", WORKFLOWS)
        self.assertIsNotNone(got)
        self.assertEqual(got["steps"][0]["name"], "graph_dependents")
        self.assertEqual(got["steps"][0]["arguments"]["component"],
                         "stt-service")

    def test_negatives(self):
        for cmd in ("What can you do?",
                    "How is our capacity looking?",
                    "Send the Watcher status to my WhatsApp.",
                    "Build a dashboard showing capacity",
                    "run the ansible patch on all servers tonight "
                    "and email me the report when it finishes",
                    "run rpa something unknown xyz",
                    "ansible",
                    "Order a pizza",
                    "", "   "):
            self.assertIsNone(serve.parse_direct_launch(cmd, WORKFLOWS), cmd)


class TestService(UiTestCase):
    def test_admin_gets_deterministic_plan_free(self):
        svc = self.make_service(user=ADMIN)
        code, body = svc.propose("run Ansible", "c")
        self.assertEqual(code, 200)
        self.assertFalse(body["refusal"])
        self.assertEqual(body["via"], "direct-admin")
        self.assertEqual(body["steps"][0]["name"], "run_sysops_automation")
        self.assertEqual(body["run"],
                         {"tokens_in": 0, "tokens_out": 0,
                          "calls": 0, "cost_usd": 0.0})
        plan = svc.orch.plans[body["id"]]
        self.assertEqual(plan["status"], "proposed")

    def test_operator_gets_exact_refusal(self):
        svc = self.make_service(user=OPERATOR)
        code, body = svc.propose("run Ansible", "c")
        self.assertEqual(code, 200)
        self.assertTrue(body["refusal"])
        self.assertEqual(body["type"], "admin_required")
        self.assertEqual(
            body["rationale"],
            "You need an admin account to run or call the Metatron "
            "tools directly in this chat interface.")
        self.assertEqual(body["steps"], [])

    def test_viewer_refused_before_live_gate(self):
        # Viewer cannot run live at all — the live gate fires first.
        svc = self.make_service(user=VIEWER)
        code, body = svc.propose("run Ansible", "c")
        self.assertEqual(code, 403)

    def test_admin_read_tool_plan(self):
        svc = self.make_service(user=ADMIN)
        code, body = svc.propose("show Dashboard", "c")
        self.assertEqual(code, 200)
        self.assertEqual(body["steps"][0]["name"], "list_dashboards")

    def test_admin_plan_executes_through_stages(self):
        svc = self.make_service(user=ADMIN)
        code, body = svc.propose("check watcher", "c")
        self.assertEqual(code, 200)
        code, done = svc.stage_do(body["id"], "c")
        self.assertEqual(code, 200)
        self.assertEqual(done["stage"], "do")
        self.assertTrue(done["trace"])


class TestSlashApps(UiTestCase):
    def test_mcp_systems_mapping_and_unmapped_prompt(self):
        fake_tools = [
            {"name": "list_assets", "description": "assets"},
            {"name": "knowledge_search", "description": "search"},
            {"name": "predictions", "description": "risk"},
            {"name": "brand_new_tool", "description": "A new capability."},
        ]
        orig = serve._bus_tools_list
        serve._bus_tools_list = lambda *a, **k: fake_tools
        try:
            systems = serve._mcp_systems_live()
        finally:
            serve._bus_tools_list = orig
        by_cmd = {s["cmd"]: s for s in systems}
        self.assertEqual(by_cmd["cmdb"]["url"],
                         "https://sysops.metatroncube.online")
        self.assertEqual(by_cmd["brain"]["tools"], ["knowledge_search"])
        self.assertEqual(by_cmd["predictions"]["url"],
                         "https://aiops.metatroncube.online")
        new = by_cmd["brand_new_tool"]
        self.assertNotIn("url", new)
        self.assertIn("brand_new_tool", new["prompt"])

    def test_slash_apps_payload_and_cache(self):
        svc = self.make_service()
        orig_mcp, orig_conn = serve._mcp_systems_live, serve._connectors_live
        serve._mcp_systems_live = lambda: [
            {"cmd": "brain", "label": "Core Brain", "desc": "d",
             "url": "https://metatroncube.online", "via": "MCP",
             "tools": ["brain_status"]}]
        serve._connectors_live = lambda: [
            {"cmd": "servicenow", "label": "ServiceNow (demo)",
             "desc": "CMDB connector · servicenow · awaiting_credentials",
             "url": "https://sysops.metatroncube.online/#connectors",
             "via": "Connector"}]
        serve._SLASH_CACHE["payload"] = None
        try:
            payload = svc.slash_apps()
        finally:
            serve._mcp_systems_live, serve._connectors_live = \
                orig_mcp, orig_conn
            serve._SLASH_CACHE["payload"] = None
        self.assertEqual(payload["source"], "live")
        self.assertEqual(payload["mcp_systems"][0]["cmd"], "brain")
        self.assertEqual(payload["connectors"][0]["cmd"], "servicenow")

    def test_applications_auto_discovery(self):
        fake = {"components": [
            {"component": "agents", "name": "Metatron Agents"},
            {"component": "datacat", "name": "Metatron Watcher"},
            {"component": "model-endpoint", "name": "Private LLM"},
            {"component": "brand-new-app", "name": "Brand New App"},
        ]}
        orig = serve.urllib.request.urlopen

        class FakeResp:
            def read(self):
                return json.dumps(fake).encode()

            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

        serve.urllib.request.urlopen = lambda *a, **k: FakeResp()
        orig_key = serve._cube_service_key
        serve._cube_service_key = lambda: "test-key"
        try:
            apps = serve._applications_live()
        finally:
            serve.urllib.request.urlopen = orig
            serve._cube_service_key = orig_key
        by_cmd = {a["cmd"]: a for a in apps}
        self.assertEqual(by_cmd["agents"]["url"],
                         "https://agents.metatroncube.online")
        self.assertEqual(by_cmd["watcher"]["url"],
                         "https://watcher.metatroncube.online")
        self.assertNotIn("model-endpoint", by_cmd)
        # A future app following slug == subdomain appears with no
        # code change.
        self.assertEqual(by_cmd["brand-new-app"]["url"],
                         "https://brand-new-app.metatroncube.online")

    def test_slash_apps_bus_down_falls_back(self):
        def boom(*a, **k):
            raise OSError("bus down")
        orig = serve._bus_tools_list
        serve._bus_tools_list = boom
        try:
            self.assertEqual(serve._mcp_systems_live(), [])
        finally:
            serve._bus_tools_list = orig


if __name__ == "__main__":
    unittest.main()

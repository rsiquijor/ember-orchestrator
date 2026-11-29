"""SysOps IaC tools (Nov 29, 2026): list_sysops_automations +
run_sysops_automation — the Ansible patching and Terraform
Kubernetes demos. Fixture-backed: no network, no execution."""
import json
import os
import unittest

from orchestrator.cube_tools import (ApprovalError, ApprovalTokens,
                                     FixtureCubeTools)
from orchestrator.ember_client import StubEmberClient
from orchestrator.orchestrator import Orchestrator
from orchestrator.spend import SpendMeter
from orchestrator.verifier import verify_trace

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def make_orchestrator():
    tokens = ApprovalTokens()
    return Orchestrator(StubEmberClient(), FixtureCubeTools(tokens),
                        SpendMeter(), tokens)


class TestSysopsTools(unittest.TestCase):
    def test_list_automations(self):
        tools = FixtureCubeTools(ApprovalTokens())
        out = tools.call("list_sysops_automations", {})
        names = [a["name"] for a in out["automations"]]
        self.assertIn("Patch servers & network devices (Ansible)", names)
        self.assertIn("Deploy Kubernetes container (Terraform)", names)
        self.assertEqual(out["count"], len(names))

    def test_run_requires_approval_token(self):
        tools = FixtureCubeTools(ApprovalTokens())
        with self.assertRaises(ApprovalError):
            tools.run_sysops_automation(
                "Patch servers & network devices (Ansible)")

    def test_run_human_only_refused(self):
        tokens = ApprovalTokens()
        tools = FixtureCubeTools(tokens)
        with self.assertRaises(ValueError):
            tools.run_sysops_automation(
                "Provision server (Terraform)",
                approval_token=tokens.issue())

    def test_run_unknown_refused(self):
        tokens = ApprovalTokens()
        tools = FixtureCubeTools(tokens)
        with self.assertRaises(ValueError):
            tools.run_sysops_automation(
                "No such automation", approval_token=tokens.issue())

    def test_stub_plans_ansible_and_terraform(self):
        orch = make_orchestrator()
        plan = orch.propose(
            "Patch the servers and network devices with Ansible.")
        tools_planned = [s["name"] for s in plan["steps"]]
        self.assertIn("run_sysops_automation", tools_planned)
        step = next(s for s in plan["steps"]
                    if s["name"] == "run_sysops_automation")
        self.assertIn("Ansible", step["arguments"]["automation"])

        plan = orch.propose(
            "Deploy a Kubernetes container with Terraform.")
        step = next(s for s in plan["steps"]
                    if s["name"] == "run_sysops_automation")
        self.assertIn("Terraform", step["arguments"]["automation"])

    def test_approve_executes_and_verifies(self):
        orch = make_orchestrator()
        plan = orch.propose(
            "Deploy a Kubernetes container with Terraform.")
        done = orch.approve(plan["id"])
        self.assertEqual(done["status"], "executed")
        run = next(t for t in done["trace"]
                   if t["tool"] == "run_sysops_automation")
        self.assertEqual(run["result"]["status"], "executed")
        self.assertEqual(run["result"]["executor"], "terraform")
        checks = verify_trace(done["trace"], orch.tools)
        bad = [c for c in checks if not c["ok"]]
        self.assertEqual(bad, [], f"verification failed: {bad}")

    def test_catalog_entries(self):
        with open(os.path.join(ROOT, "tools", "catalog.json")) as f:
            cat = json.load(f)
        self.assertEqual(len(cat["tools"]), 36)
        self.assertEqual(cat["version"], "1.4.0-web")
        names = {t["name"] for t in cat["tools"]}
        self.assertIn("list_sysops_automations", names)
        self.assertIn("run_sysops_automation", names)
        tool = next(t for t in cat["tools"]
                    if t["name"] == "run_sysops_automation")
        self.assertEqual(tool["parameters"]["required"], ["automation"])


if __name__ == "__main__":
    unittest.main()

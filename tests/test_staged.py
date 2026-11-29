"""Staged lifecycle tests (Rom, Nov 29, 2026).

MAC interactions follow Plan -> approve -> Do -> approve -> Check ->
approve -> Modify -> approve, looping until the user selects Done.
These tests pin the stage methods (execute_plan / check_plan /
summarize_plan / modify_plan / close_plan), the serve stage
endpoints, and the guarantee that one-shot approve() still ends in
exactly the old observable state.

Offline, $0: stub Ember + fixture tools + fake auth. No network.

    python3 -m unittest discover -s tests -v
"""
import http.client
import json
import os
import sys
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import serve
from orchestrator.cube_tools import ApprovalTokens, FixtureCubeTools
from orchestrator.ember_client import StubEmberClient
from orchestrator.orchestrator import Orchestrator
from orchestrator.spend import SpendMeter

CMD = "Send the Watcher status to WhatsApp"


def make_orchestrator():
    tokens = ApprovalTokens()
    tools = FixtureCubeTools(tokens)
    return Orchestrator(StubEmberClient(), tools, SpendMeter(), tokens), tools


class TestOrchestratorStages(unittest.TestCase):
    def test_full_staged_walk(self):
        orch, tools = make_orchestrator()
        plan = orch.propose(CMD)
        self.assertEqual(plan["status"], "proposed")
        self.assertTrue(plan["steps"])
        # Nothing executed yet: no trace, last-run trace untouched.
        self.assertNotIn("trace", plan)
        self.assertEqual(tools.last_run_trace, [])

        done = orch.execute_plan(plan["id"])
        self.assertEqual(done["status"], "executed")
        self.assertTrue(done["trace"])
        self.assertFalse(done.get("checked"))
        self.assertNotIn("final_text", done)
        # Do alone must not publish the last-run trace.
        self.assertEqual(tools.last_run_trace, [])

        checked = orch.check_plan(plan["id"])
        self.assertTrue(checked["checked"])
        self.assertTrue(checked["verification"])
        self.assertIn("Verified", checked["verification_summary"])
        self.assertEqual(tools.last_run_trace, [])

        final = orch.summarize_plan(plan["id"])
        self.assertTrue(final["summarized"])
        self.assertTrue(final["final_text"])
        self.assertEqual(final["status"], "executed")
        self.assertEqual(tools.last_run_trace, final["trace"])
        # Private compose state is consumed, not left on the plan.
        self.assertNotIn("_compose_messages", final)
        # Summarize is idempotent.
        again = orch.summarize_plan(plan["id"])
        self.assertEqual(again["final_text"], final["final_text"])

    def test_done_skips_check_still_verifies(self):
        orch, _ = make_orchestrator()
        plan = orch.propose(CMD)
        orch.execute_plan(plan["id"])
        final = orch.summarize_plan(plan["id"])
        self.assertTrue(final["checked"])
        self.assertTrue(final["verification"])

    def test_stage_guards(self):
        orch, _ = make_orchestrator()
        plan = orch.propose(CMD)
        with self.assertRaises(ValueError):
            orch.check_plan(plan["id"])
        with self.assertRaises(ValueError):
            orch.summarize_plan(plan["id"])
        orch.execute_plan(plan["id"])
        with self.assertRaises(ValueError):
            orch.execute_plan(plan["id"])  # Do runs once
        with self.assertRaises(ValueError):
            orch.close_plan(plan["id"])  # too late to close

    def test_modify_before_do(self):
        orch, _ = make_orchestrator()
        plan = orch.propose(CMD)
        new = orch.modify_plan(plan["id"], "also include capacity")
        self.assertNotEqual(new["id"], plan["id"])
        self.assertEqual(new["parent_id"], plan["id"])
        self.assertEqual(new["status"], "proposed")
        self.assertTrue(new["steps"])
        self.assertEqual(plan["status"], "superseded")
        with self.assertRaises(ValueError):
            orch.execute_plan(plan["id"])  # superseded cannot run

    def test_modify_after_do_keeps_trace(self):
        orch, _ = make_orchestrator()
        plan = orch.propose(CMD)
        orch.execute_plan(plan["id"])
        trace_before = list(plan["trace"])
        new = orch.modify_plan(plan["id"], "send it again to the team")
        self.assertEqual(plan["status"], "superseded")
        self.assertEqual(plan["trace"], trace_before)
        self.assertEqual(new["status"], "proposed")
        # The revised plan runs its own gated path.
        orch.execute_plan(new["id"])
        self.assertEqual(new["status"], "executed")

    def test_modify_guards(self):
        orch, _ = make_orchestrator()
        plan = orch.propose(CMD)
        with self.assertRaises(ValueError):
            orch.modify_plan(plan["id"], "   ")
        orch.execute_plan(plan["id"])
        orch.summarize_plan(plan["id"])
        with self.assertRaises(ValueError):
            orch.modify_plan(plan["id"], "too late")

    def test_close_before_do(self):
        orch, _ = make_orchestrator()
        plan = orch.propose(CMD)
        closed = orch.close_plan(plan["id"])
        self.assertEqual(closed["status"], "closed")
        with self.assertRaises(ValueError):
            orch.execute_plan(plan["id"])

    def test_approve_wrapper_parity(self):
        orch, _ = make_orchestrator()
        plan = orch.propose(CMD)
        done = orch.approve(plan["id"])
        # The one-shot path ends exactly where it always did.
        self.assertEqual(done["status"], "executed")
        self.assertTrue(done["trace"])
        self.assertTrue(done["verification"])
        self.assertTrue(done["final_text"])


def fake_auth_factory(user):
    def _auth(cookie):
        if not user:
            return None, 0
        return user, serve.ROLE_RANK.get(user.get("role"), 0)
    return _auth


OPERATOR = {"email": "op@test.local", "role": "Operator"}
VIEWER = {"email": "view@test.local", "role": "Viewer"}


class StagedServiceTestCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self._old = os.environ.get("EMBER_BOARD_PATH")
        os.environ["EMBER_BOARD_PATH"] = os.path.join(
            self._tmp.name, "board.json")
        self.cap_path = os.path.join(self._tmp.name, "cap.json")
        self.recorded_path = os.path.join(self._tmp.name, "recorded.json")

    def tearDown(self):
        if self._old is None:
            os.environ.pop("EMBER_BOARD_PATH", None)
        else:
            os.environ["EMBER_BOARD_PATH"] = self._old
        self._tmp.cleanup()

    def make_service(self, user=OPERATOR, daily_cap=25):
        meter = SpendMeter()
        tokens = ApprovalTokens()
        orch = Orchestrator(StubEmberClient(),
                            FixtureCubeTools(tokens), meter, tokens)
        return serve.DemoService(
            orch, meter, auth_fn=fake_auth_factory(user),
            cap_path=self.cap_path, recorded_path=self.recorded_path,
            daily_cap=daily_cap)

    def propose(self, svc):
        code, plan = svc.propose(CMD, "c")
        self.assertEqual(code, 200)
        self.assertTrue(plan["steps"])
        return plan


class TestStageEndpoints(StagedServiceTestCase):
    def test_do_check_done_walk(self):
        svc = self.make_service()
        plan = self.propose(svc)
        code, body = svc.stage_check(plan["id"], "c")
        self.assertEqual(code, 409)  # Check before Do
        code, body = svc.stage_do(plan["id"], "c")
        self.assertEqual(code, 200)
        self.assertEqual(body["stage"], "do")
        self.assertTrue(body["trace"])
        code, _ = svc.stage_do(plan["id"], "c")
        self.assertEqual(code, 409)  # Do runs once
        code, body = svc.stage_check(plan["id"], "c")
        self.assertEqual(code, 200)
        self.assertEqual(body["stage"], "check")
        self.assertTrue(body["verification"])
        code, body = svc.stage_done(plan["id"], "c")
        self.assertEqual(code, 200)
        self.assertEqual(body["stage"], "done")
        self.assertEqual(body["status"], "done")
        self.assertTrue(body["final_text"])
        self.assertTrue(body["verification"])
        # Done is idempotent.
        code, body = svc.stage_done(plan["id"], "c")
        self.assertEqual(code, 200)
        self.assertEqual(body["status"], "done")

    def test_done_before_do_closes(self):
        svc = self.make_service()
        plan = self.propose(svc)
        code, body = svc.stage_done(plan["id"], "c")
        self.assertEqual(code, 200)
        self.assertEqual(body["status"], "closed")
        self.assertFalse(body["executed"])
        code, _ = svc.stage_do(plan["id"], "c")
        self.assertEqual(code, 409)

    def test_done_skips_check_still_verifies(self):
        svc = self.make_service()
        plan = self.propose(svc)
        svc.stage_do(plan["id"], "c")
        code, body = svc.stage_done(plan["id"], "c")
        self.assertEqual(code, 200)
        self.assertTrue(body["verification"])

    def test_modify_endpoint(self):
        svc = self.make_service()
        plan = self.propose(svc)
        cap_before = serve.load_cap_state(self.cap_path)["count"]
        code, body = svc.stage_modify(plan["id"], "add capacity too", "c")
        self.assertEqual(code, 200)
        self.assertEqual(body["stage"], "plan")
        self.assertEqual(body["parent_id"], plan["id"])
        self.assertNotEqual(body["id"], plan["id"])
        self.assertTrue(body["steps"])
        # Modify consumes daily cap like any propose.
        self.assertEqual(serve.load_cap_state(self.cap_path)["count"],
                         cap_before + 1)
        # Old plan is superseded: Do on it conflicts.
        code, _ = svc.stage_do(plan["id"], "c")
        self.assertEqual(code, 409)
        # Empty feedback and unknown plan.
        code, _ = svc.stage_modify(body["id"], "  ", "c")
        self.assertEqual(code, 400)
        code, _ = svc.stage_modify("plan-nope", "x", "c")
        self.assertEqual(code, 404)

    def test_stage_auth(self):
        svc = self.make_service(user=VIEWER)
        code, _ = svc.stage_do("plan-x", "c")
        self.assertEqual(code, 403)

    def test_unknown_plan(self):
        svc = self.make_service()
        for fn in (svc.stage_do, svc.stage_check, svc.stage_done):
            code, _ = fn("plan-nope", "c")
            self.assertEqual(code, 404)


class TestStageHttp(StagedServiceTestCase):
    def test_stage_routes(self):
        svc = self.make_service()
        server = ThreadingHTTPServer(("127.0.0.1", 0),
                                     serve.make_handler(svc))
        port = server.server_address[1]
        t = threading.Thread(target=server.serve_forever, daemon=True)
        t.start()
        try:
            def post(path, payload):
                conn = http.client.HTTPConnection("127.0.0.1", port,
                                                  timeout=10)
                conn.request("POST", path, json.dumps(payload),
                             {"Content-Type": "application/json",
                              "Cookie": "cube_session=x"})
                resp = conn.getresponse()
                data = json.loads(resp.read() or b"{}")
                conn.close()
                return resp.status, data

            code, plan = post("/api/propose", {"command": CMD})
            self.assertEqual(code, 200)
            pid = plan["id"]
            code, body = post("/api/stage/do", {"plan_id": pid})
            self.assertEqual(code, 200)
            self.assertEqual(body["stage"], "do")
            code, body = post("/api/stage/check", {"plan_id": pid})
            self.assertEqual(code, 200)
            self.assertEqual(body["stage"], "check")
            code, body = post("/api/stage/done", {"plan_id": pid})
            self.assertEqual(code, 200)
            self.assertEqual(body["status"], "done")
            # Modify route on a fresh plan.
            code, plan2 = post("/api/propose", {"command": CMD})
            code, body = post("/api/stage/modify",
                              {"plan_id": plan2["id"],
                               "feedback": "include capacity"})
            self.assertEqual(code, 200)
            self.assertEqual(body["parent_id"], plan2["id"])
        finally:
            server.shutdown()


if __name__ == "__main__":
    unittest.main()

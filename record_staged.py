#!/usr/bin/env python3
"""Re-record ALL 21 demo replays through the STAGED lifecycle
(Rom, Nov 29, 2026) from REAL live Ember runs, and MERGE them into
demos/recorded.json (existing entries replaced by key; order kept).

Drives the production DemoService exactly as the page does:
propose -> /stage/do -> /stage/check -> /stage/done, with
UiCubeTools (real Cube reads + real execution). This doubles as the
fluidity validation: every demo must complete all four stages; a
demo that fails a stage keeps its OLD recording and is reported.

Entries gain "staged": true plus the verification verdict, so the
page replays every gate. Side-effect cleanup mirrors the earlier
recorders: the Agent Builder draft flow is deleted after capture;
created dashboards / PLC conversions / board tickets are undone
via the service undo path where available.

Run on the Cube via ./run_live.sh record_staged.py. Refuses to run
unless meter rates are set (a live call must never meter at $0).
"""
import base64
import json
import os
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

from orchestrator.cube_tools import ApprovalTokens
from orchestrator.ember_client import MetaEmberClient
from orchestrator.orchestrator import Orchestrator
from orchestrator.spend import SpendMeter
from record_demos import trim_result
from serve import DemoService, UiCubeTools, derive_automate_command

AP_BASE = os.environ.get("AP_API_BASE", "http://127.0.0.1:8085/api/v1")
COOKIE = "cube_session=recorder"


def fake_auth(cookie):
    return {"email": "recorder@metatron.local", "role": "Admin"}, 4


def ap_delete_flow(flow_id: str) -> int:
    tok_path = os.environ.get("AP_TOKEN_PATH",
                              "/root/metatron/.ap-admin-token")
    with open(tok_path) as f:
        token = f.read().strip()
    req = urllib.request.Request(
        AP_BASE + "/flows/" + flow_id, method="DELETE",
        data=b"{}",
        headers={"Authorization": "Bearer " + token,
                 "Content-Type": "application/json",
                 "User-Agent": "ember-orchestrator/0.5"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.status


def fixture_b64(name: str) -> str:
    with open(os.path.join(ROOT, "fixtures", name), "rb") as f:
        return base64.b64encode(f.read()).decode()


def propose_for(svc, key, command):
    """The propose call the page would make for this demo."""
    if key == "intake":
        return svc.intake(fixture_b64("sample-invoice.png"),
                          "image/png", "", COOKIE)
    if key == "pdf-intake":
        return svc.intake_file("sample-invoice.pdf", "application/pdf",
                               fixture_b64("sample-invoice.pdf"), "",
                               COOKIE)
    if key == "audio-intake":
        return svc.intake_file("sample-workorder.wav", "audio/wav",
                               fixture_b64("sample-workorder.wav"), "",
                               COOKIE)
    if key == "video-intake":
        return svc.intake_file("sample-fault.mp4", "video/mp4",
                               fixture_b64("sample-fault.mp4"), "",
                               COOKIE)
    if key == "document":
        with open(os.path.join(ROOT, "fixtures", "sample-server.log")) as f:
            return svc.document(f.read(), "sample-server.log", COOKIE)
    return svc.propose(command, COOKIE)


def cleanup(svc, key, trace):
    """Undo demo side effects where the service offers an undo."""
    for t in trace:
        r = t.get("result") or {}
        try:
            if key == "agent-builder" and t["tool"] == "create_agent_flow" \
                    and r.get("flow_id"):
                print(f"  cleanup: AP flow {r['flow_id']} deleted "
                      f"(HTTP {ap_delete_flow(r['flow_id'])})")
            elif t["tool"] == "create_dashboard" and r.get("slug"):
                code, _ = svc.undo({"kind": "dashboard_delete",
                                    "id": r["slug"]}, COOKIE)
                print(f"  cleanup: dashboard {r['slug']} undo -> {code}")
            elif t["tool"] == "convert_plc_code" and r.get("conversion_id"):
                code, _ = svc.undo({"kind": "plc_delete",
                                    "id": r["conversion_id"]}, COOKIE)
                print(f"  cleanup: conversion {r['conversion_id']} "
                      f"undo -> {code}")
            elif t["tool"] == "file_tickets":
                for tid in r.get("ticket_ids", []):
                    svc.undo({"kind": "board_ticket", "id": tid}, COOKIE)
                print(f"  cleanup: {len(r.get('ticket_ids', []))} "
                      "board tickets undone")
        except Exception as e:  # noqa: BLE001 — cleanup is best-effort
            print(f"  cleanup WARNING ({key}/{t['tool']}): {e}")


def record_one(svc, meter, key, command):
    before_calls = len(meter.ledger)
    before_cost = meter.spent_usd
    code, plan = propose_for(svc, key, command)
    if code != 200:
        raise RuntimeError(f"propose -> {code}: {plan.get('error')}")
    stages = ["plan"]
    verification, verification_summary = [], ""
    trace, final_text = [], plan.get("rationale") or ""
    next_steps, automate_command, default_action = [], "", None
    if plan.get("steps"):
        code, do = svc.stage_do(plan["id"], COOKIE)
        if code != 200:
            raise RuntimeError(f"stage/do -> {code}: {do.get('error')}")
        stages.append("do")
        trace = do.get("trace", [])
        code, chk = svc.stage_check(plan["id"], COOKIE)
        if code != 200:
            raise RuntimeError(f"stage/check -> {code}: {chk.get('error')}")
        stages.append("check")
        verification = chk.get("verification", [])
        verification_summary = chk.get("verification_summary", "")
        code, done = svc.stage_done(plan["id"], COOKIE)
        if code != 200:
            raise RuntimeError(f"stage/done -> {code}: {done.get('error')}")
        stages.append("done")
        final_text = done.get("final_text") or final_text
        next_steps = done.get("next_steps", [])
        automate_command = done.get("automate_command", "")
        default_action = done.get("default_action")
        cleanup(svc, key, trace)
    new = meter.ledger[before_calls:]
    entry = {
        "key": key,
        "command": command,
        "rationale": plan.get("rationale") or "",
        "steps": [{"name": s["name"], "arguments": s["arguments"]}
                  for s in plan.get("steps", [])],
        "trace": [{"tool": t["tool"], "arguments": t["arguments"],
                   "result": trim_result(t["result"])} for t in trace],
        "final_text": final_text,
        "next_steps": next_steps,
        # Refusals never reach stage_done; derive deterministically
        # (bare Agent Builder phrase), as record_demos.py did.
        "automate_command": automate_command or derive_automate_command(trace),
        "refusal": len(plan.get("steps", [])) == 0,
        "staged": True,
        "verification": verification,
        "verification_summary": verification_summary,
        "tokens_in": sum(e["prompt_tokens"] for e in new),
        "tokens_out": sum(e["completion_tokens"] for e in new),
        "calls": len(new),
        "cost_usd": round(meter.spent_usd - before_cost, 6),
        "recorded_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    if default_action:
        entry["default_action"] = default_action
    ok = all(c.get("ok") for c in verification) if verification else None
    print(f"[{key}] stages={'+'.join(stages)} steps={len(entry['steps'])} "
          f"verify={'n/a' if ok is None else ('OK' if ok else 'FAIL')} "
          f"cost=${entry['cost_usd']:.6f} final={final_text[:80]!r}")
    return entry


def main() -> int:
    rate_in = os.environ.get("EMBER_RATE_INPUT_PER_1K")
    rate_out = os.environ.get("EMBER_RATE_OUTPUT_PER_1K")
    if rate_in is None or rate_out is None:
        print("REFUSING: EMBER_RATE_INPUT_PER_1K / EMBER_RATE_OUTPUT_PER_1K "
              "not set.")
        return 2
    spend_dir = os.path.join(ROOT, "spend")
    os.makedirs(spend_dir, exist_ok=True)
    meter = SpendMeter(state_path=os.path.join(spend_dir, "state.json"),
                       rate_input_per_1k=float(rate_in),
                       rate_output_per_1k=float(rate_out))
    client = MetaEmberClient(timeout=180)
    print(f"model {client.model} · meter before: ${meter.spent_usd:.6f} "
          f"({len(meter.ledger)} calls)")

    path = os.path.join(ROOT, "demos", "recorded.json")
    with open(path, encoding="utf-8") as f:
        out = json.load(f)
    demos = [(d["key"], d["command"]) for d in out["demos"]]
    print(f"re-recording {len(demos)} demos through the staged lifecycle")

    fresh, failed = [], []
    for key, command in demos:
        tokens = ApprovalTokens()
        orch = Orchestrator(client, UiCubeTools(tokens), meter, tokens)
        svc = DemoService(orch, meter, auth_fn=fake_auth,
                          cap_path=os.path.join(
                              spend_dir, "ui-live-runs-record.json"),
                          daily_cap=100000)
        try:
            fresh.append(record_one(svc, meter, key, command))
        except Exception as e:  # noqa: BLE001 — keep old entry, report
            failed.append((key, f"{type(e).__name__}: {e}"))
            print(f"[{key}] FAILED — old recording kept: {e}")

    by_key = {d["key"]: d for d in out["demos"]}
    order = [d["key"] for d in out["demos"]]
    for e in fresh:
        by_key[e["key"]] = e
    out["demos"] = [by_key[k] for k in order]
    out["recorded_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    out["model"] = client.model
    out["note"] = ("Recorded from real live runs on the production "
                   "Cube through the staged lifecycle (Plan -> Do -> "
                   "Check -> Done, Nov 29, 2026). Live runs execute "
                   "for real (the WhatsApp demo sends); Agent Builder "
                   "recordings created a real DISABLED draft that was "
                   "deleted after capture. All reads are real Cube "
                   "data.")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    os.replace(tmp, path)
    with open(os.path.join(spend_dir, "trace.json"), "w") as f:
        f.write(meter.export_json())
    with open(os.path.join(spend_dir, "trace.csv"), "w") as f:
        f.write(meter.export_csv())
    print(f"WROTE {path} ({len(out['demos'])} demos, "
          f"{len(fresh)} re-recorded, {len(failed)} failed)")
    for key, err in failed:
        print(f"  FAILED {key}: {err}")
    print(f"meter after: ${meter.spent_usd:.6f} ({len(meter.ledger)} calls)")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

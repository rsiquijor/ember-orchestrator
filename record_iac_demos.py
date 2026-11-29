#!/usr/bin/env python3
"""Record the two SysOps IaC demo replays (Ansible patching +
Terraform Kubernetes) from REAL live Ember runs and MERGE them into
demos/recorded.json (existing recordings preserved).

Same pattern as record_demos.py: UiCubeTools (real Cube reads AND
real SysOps execution — the demo targets are local and idempotent),
metered as purpose=integration with notes ui-record-<key>.

Run on the Cube via ./run_live.sh record_iac_demos.py. Refuses to run
unless meter rates are set (a live call must never meter at $0).
"""
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

from orchestrator.cube_tools import ApprovalTokens
from orchestrator.ember_client import MetaEmberClient
from orchestrator.orchestrator import Orchestrator
from orchestrator.spend import SpendMeter
from serve import UiCubeTools, derive_automate_command

DEMOS = [
    ("ansible-patch", "Patch the servers and network devices with Ansible."),
    ("terraform-k8s", "Deploy a Kubernetes container with Terraform."),
]


def trim_result(result) -> object:
    text = json.dumps(result)
    if len(text) <= 6000:
        return result
    return {"_trimmed_for_replay": True, "preview": text[:6000]}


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
    client = MetaEmberClient(timeout=120)
    print(f"model {client.model} · meter before: ${meter.spent_usd:.6f} "
          f"({len(meter.ledger)} calls)")

    fresh = []
    for key, prompt in DEMOS:
        tokens = ApprovalTokens()
        tools = UiCubeTools(tokens)
        orch = Orchestrator(client, tools, meter, tokens)
        before_calls = len(meter.ledger)
        before_cost = meter.spent_usd
        note = f"ui-record-{key}"
        plan = orch.propose(prompt, purpose="integration", note_suffix=note)
        done = plan
        if plan["steps"]:
            done = orch.approve(plan["id"], note_suffix=note)
        new = meter.ledger[before_calls:]
        entry = {
            "key": key,
            "command": prompt,
            "rationale": plan["rationale"],
            "steps": [{"name": s["name"], "arguments": s["arguments"]}
                      for s in plan["steps"]],
            "trace": [{"tool": t["tool"], "arguments": t["arguments"],
                       "result": trim_result(t["result"])}
                      for t in done.get("trace", [])],
            "final_text": done.get("final_text") or plan["rationale"],
            "next_steps": done.get("next_steps", []),
            "automate_command": derive_automate_command(
                done.get("trace", [])),
            "refusal": len(plan["steps"]) == 0,
            "tokens_in": sum(e["prompt_tokens"] for e in new),
            "tokens_out": sum(e["completion_tokens"] for e in new),
            "calls": len(new),
            "cost_usd": round(meter.spent_usd - before_cost, 6),
            "recorded_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }
        fresh.append(entry)
        print(f"[{key}] steps={len(entry['steps'])} "
              f"status={done.get('status')} "
              f"cost=${entry['cost_usd']:.6f} "
              f"final={entry['final_text'][:90]!r}")

    path = os.path.join(ROOT, "demos", "recorded.json")
    with open(path, encoding="utf-8") as f:
        out = json.load(f)
    by_key = {d["key"]: d for d in out["demos"]}
    order = [d["key"] for d in out["demos"]]
    for e in fresh:
        if e["key"] not in by_key:
            order.append(e["key"])
        by_key[e["key"]] = e
    out["demos"] = [by_key[k] for k in order]
    out["recorded_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    out["model"] = client.model
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    os.replace(tmp, path)
    with open(os.path.join(spend_dir, "trace.json"), "w") as f:
        f.write(meter.export_json())
    with open(os.path.join(spend_dir, "trace.csv"), "w") as f:
        f.write(meter.export_csv())
    print(f"WROTE {path} ({len(out['demos'])} demos)")
    print(f"meter after: ${meter.spent_usd:.6f} ({len(meter.ledger)} calls)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

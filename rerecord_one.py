#!/usr/bin/env python3
"""Re-record ONE demo through the staged lifecycle and merge it
into demos/recorded.json. Usage: ./run_live.sh rerecord_one.py <key>
Refuses to overwrite unless the new run has steps AND next_steps
(refusal demo exempt). Box-only helper for record_staged.py fixes.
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
from record_staged import fake_auth, record_one
from serve import DemoService, UiCubeTools


def main() -> int:
    key = sys.argv[1]
    rate_in = os.environ["EMBER_RATE_INPUT_PER_1K"]
    rate_out = os.environ["EMBER_RATE_OUTPUT_PER_1K"]
    spend_dir = os.path.join(ROOT, "spend")
    meter = SpendMeter(state_path=os.path.join(spend_dir, "state.json"),
                       rate_input_per_1k=float(rate_in),
                       rate_output_per_1k=float(rate_out))
    client = MetaEmberClient(timeout=180)
    path = os.path.join(ROOT, "demos", "recorded.json")
    with open(path, encoding="utf-8") as f:
        out = json.load(f)
    command = next(d["command"] for d in out["demos"] if d["key"] == key)
    tokens = ApprovalTokens()
    orch = Orchestrator(client, UiCubeTools(tokens), meter, tokens)
    svc = DemoService(orch, meter, auth_fn=fake_auth,
                      cap_path=os.path.join(
                          spend_dir, "ui-live-runs-record.json"),
                      daily_cap=100000)
    entry = record_one(svc, meter, key, command)
    if key != "refusal" and not entry["next_steps"]:
        print("REFUSING to overwrite: new run has no next_steps")
        return 3
    out["demos"] = [entry if d["key"] == key else d for d in out["demos"]]
    out["recorded_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    os.replace(tmp, path)
    with open(os.path.join(spend_dir, "trace.json"), "w") as f:
        f.write(meter.export_json())
    with open(os.path.join(spend_dir, "trace.csv"), "w") as f:
        f.write(meter.export_csv())
    print(f"MERGED {key}; meter ${meter.spent_usd:.6f} "
          f"({len(meter.ledger)} calls)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

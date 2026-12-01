#!/bin/bash
# Deploy staged-lifecycle MAC (serve.py, orchestrator.py,
# demo_page.html) — files staged at /root/metatron/stage-staged/
# by scp beforehand.
set -u
APP=/opt/cube/ember-orchestrator
STAGE=/root/metatron/stage-staged
cp "$APP/serve.py" "$APP/serve.py.bak-nov29-staged"
cp "$APP/orchestrator/orchestrator.py" "$APP/orchestrator/orchestrator.py.bak-nov29-staged"
cp "$APP/demo_page.html" "$APP/demo_page.html.bak-nov29-staged"
cp "$STAGE/serve.py" "$APP/serve.py"
cp "$STAGE/orchestrator.py" "$APP/orchestrator/orchestrator.py"
cp "$STAGE/demo_page.html" "$APP/demo_page.html"
kill "$(cat /root/metatron/ember.pid)" 2>/dev/null
sleep 2
bash /root/metatron/start-ember.sh
sleep 3
curl -s -m 8 http://127.0.0.1:8023/api/status | head -c 300; echo
curl -s -m 8 http://127.0.0.1:8023/ | grep -o 'class="rlab">PLAN<\|class="rlab">DO<\|class="rlab">CHECK<\|class="rlab">MODIFY<\|class="rlab">DONE<\|Auto-approve' | sort | uniq -c
curl -s -m 8 -X POST http://127.0.0.1:8023/api/stage/do -H 'content-type: application/json' -d '{"plan_id":"plan-nope"}'; echo
echo DEPLOYED

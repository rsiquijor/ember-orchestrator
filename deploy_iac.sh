#!/bin/bash
# Deploy SysOps IaC tools + demos to the production Ember service.
# New files staged at /root/metatron/iac-stage/ by scp beforehand.
set -u
APP=/opt/cube/ember-orchestrator
STAGE=/root/metatron/iac-stage
for f in orchestrator/cube_tools.py orchestrator/verifier.py orchestrator/ember_client.py tools/catalog.json demo_page.html docs_html/readme.html docs_html/architecture.html docs_html/demo-guide.html; do
  cp "$APP/$f" "$APP/$f.bak-nov29-iac"
  cp "$STAGE/$f" "$APP/$f"
done
cp "$STAGE/record_iac_demos.py" "$APP/record_iac_demos.py"
# Restart the Ember service
OLD=$(cat /root/metatron/ember.pid 2>/dev/null || echo "")
[ -n "$OLD" ] && kill "$OLD" 2>/dev/null
sleep 2
bash /root/metatron/start-ember.sh
sleep 3
curl -s -m 8 http://127.0.0.1:8023/api/status | head -c 400
echo
echo DEPLOYED

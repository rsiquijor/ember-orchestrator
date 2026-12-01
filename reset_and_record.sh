#!/bin/bash
# Reset IaC demo state so recordings show real changes, then record.
set -u
cd /opt/cube/sysops/iac/terraform && /opt/cube/sysops/bin/terraform destroy -no-color -input=false -auto-approve 2>&1 | tail -2
rm -f /opt/cube/sysops/demo/patch-report.txt /opt/cube/sysops/demo/server-patch-policy.txt /opt/cube/sysops/demo/switch-patch-config.txt /opt/cube/sysops/demo/k8s-deployment.yaml
cd /opt/cube/ember-orchestrator && ./run_live.sh record_iac_demos.py

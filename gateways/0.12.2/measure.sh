#!/usr/bin/env bash
set -euo pipefail
cd /root
exec 9>/run/kaeso-bench-lane.lock
flock 9
harness=/root/kaeso-gateway-bench
cp "$harness"/{plan,run,run_capacity,smoke,validate,analyze,analyze_cap}.py "$harness"/versions.txt .
mkdir -p evidence
(cd "$harness" && bash record-host.sh) > evidence/host.txt
py=/root/ai-gateway-bench/.venv/bin/python
"$py" smoke.py | tee evidence/smoke.txt
"$py" run.py | tee evidence/latency-progress.txt
"$py" run_capacity.py | tee evidence/capacity-progress.txt
# plan.py's rule: two more rounds of both passes when three lie too far apart.
ROUNDS="$("$py" plan.py 2> evidence/rounds.txt)"; export ROUNDS
if [ "$ROUNDS" != 3 ]; then
  "$py" run.py | tee -a evidence/latency-progress.txt
  "$py" run_capacity.py | tee -a evidence/capacity-progress.txt
fi
"$py" validate.py | tee evidence/validation.json
"$py" analyze.py out report > evidence/latency-report.md
"$py" analyze_cap.py cap report > evidence/capacity-report.md
date -u +%FT%TZ >> evidence/host.txt
bash "$harness/archive.sh"

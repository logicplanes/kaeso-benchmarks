#!/usr/bin/env bash
# On the droplet, as root: the whole test, from a fresh machine to the results. Progress goes to /root/status, one line a step.
set -euo pipefail
cd /root
here=/root/kaeso-paired-bench
status() { echo "$1 $(date -u +%FT%TZ)" >> /root/status; }
trap 'status "FAILED rc=$? line=$LINENO"' ERR
mkdir -p evidence
# The machine can't tell its own size: SIZE=s-8vcpu-16gb-amd names it in the results.
echo "${SIZE:-of a size not given}" > /root/size
status SETUP; bash "$here/setup.sh"
status SIBLINGS
# Kept when a run is started again: measurements with another layout can't be paired.
if [ ! -s layout.json ]; then
  for try in 1 2 3; do python3 siblings.py > evidence/siblings.txt && break; sleep 20; [ "$try" != 3 ]; done
fi
bash "$here/record-host.sh" > evidence/host.txt
own="$(jq -r .scripts layout.json)"
py=(taskset -c "$own" /root/ai-gateway-bench/.venv/bin/python paired.py)
status SMOKE; "${py[@]}" smoke | tee evidence/smoke.txt
# Stops here when the load has too little room, before the long part.
status ROOM; "${py[@]}" room 8 | tee evidence/room.txt
status CAPACITY; "${py[@]}" capacity 20 | tee evidence/capacity.txt
status LATENCY; "${py[@]}" latency 20 | tee evidence/latency.txt
mkdir -p raw && for lane in room capacity latency; do cp "$lane/results.json" "raw/$lane.json"; done
cp evidence/host.txt versions.txt layout.json raw/
tar -czf results.tar.gz raw evidence status room capacity latency kaeso-paired-bench
sha256sum results.tar.gz > results.tar.gz.sha256
status DONE

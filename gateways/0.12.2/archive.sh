#!/usr/bin/env bash
set -euo pipefail
cd /root
harness=/root/kaeso-gateway-bench
py=/root/ai-gateway-bench/.venv/bin/python
mkdir -p download
"$py" "$harness/export.py" report download
# Only measurements and public host/software details. Logs can contain temporary local configuration.
lanes=(out cap)
[ ! -d side ] || lanes+=(side)
find "${lanes[@]}" -type f -name '*.json' -print0 | sort -z > /root/measurement-files
tar -czf download/raw.tar.gz --null -T measurement-files evidence/host.txt evidence/validation.json
tar -czf download/harness.tar.gz --exclude='__pycache__' --exclude='._*' kaeso-gateway-bench
(cd download && sha256sum harness.tar.gz raw.tar.gz results.csv results.json > sha256sums.txt)

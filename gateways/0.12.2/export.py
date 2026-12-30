"""Join the analysis outputs and extend the CSV with capacity medians and ranges."""

import csv
import json
from pathlib import Path
import sys

report = Path(sys.argv[1])
output = Path(sys.argv[2])
output.mkdir(parents=True, exist_ok=True)
latency = json.loads((report / "summary.json").read_text())
capacity = json.loads((report / "capacity.json").read_text())
validation = json.loads(Path("evidence/validation.json").read_text())
assert len(latency) == len(capacity) == validation["configurations"]
assert set(latency) == set(capacity)
assert not validation["failures"]
host = Path("evidence/host.txt").read_text()
date = host.splitlines()[0].split(": ", 1)[1][:10]
results = {
    "date": date,
    "benchmark": "BerriAI/ai-gateway-bench@44365ca99307c2fde47c7ca0aa5e17c1665dcf38",
    "rounds": validation["rounds"],
    "configurations": validation["configurations"],
    "validation": validation["counts"],
    "host": host,
    "note": f"The latency lane pairs each gateway with a direct-to-mock run. The separate capacity lane uses a zero-delay mock. Ranges span the {validation['rounds']} measured rounds.",
    "latency": latency,
    "capacity": capacity,
}
(output / "results.json").write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n")

metrics = ("rps", "direct_ceiling_rps", "p50_ms", "p99_ms", "gw_cpu_us", "deps_cpu_us", "gw_cpu_pct", "gw_rss_mb", "deps_rss_mb")
with (report / "results.csv").open(newline="") as source, (output / "results.csv").open("w", newline="") as target:
    rows = csv.DictReader(source)
    cols = list(rows.fieldnames or []) + [f"capacity_{metric}_{stat}" for metric in metrics for stat in ("median", "min", "max")]
    writer = csv.DictWriter(target, fieldnames=cols)
    writer.writeheader()
    for row in rows:
        result = capacity[row["gateway"]]
        for metric in metrics:
            for stat in ("median", "min", "max"):
                row[f"capacity_{metric}_{stat}"] = round(result[metric][stat], 6)
        writer.writerow(row)

"""Check the shape and integrity of every paired measurement. Keep failures in the record."""

import collections
import json
import math
import sys
from pathlib import Path

import run
import run_capacity

ROUNDS = run.ROUNDS

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
sessions = ("claude_code_nonstream", "claude_code_stream", "codex_nonstream", "codex_stream")
expected = {f"r{n}:{gateway}" for n in range(1, ROUNDS + 1) for gateway in run.GATEWAYS}
checks = collections.Counter()
failures = []


def require(condition, label):
    if not condition:
        failures.append(label)


def read(path):
    return json.loads(path.read_text())


def probe(path, count, clients):
    data = read(path)
    errors = len(data["errors"])
    checks["request_errors"] += errors
    require(errors == 0, f"{path}: {errors} errors")
    require((data["count"], data["concurrency"]) == (count, clients), f"{path}: wrong request/client count")
    for key in ("latency_p50_ms", "latency_p99_ms", "rps"):
        require(math.isfinite(data[key]) and data[key] >= 0, f"{path}: invalid {key}")
    checks["requests"] += data["count"]


def resources(path):
    data = read(path)
    require(bool(data) and all(len(point) == 2 and all(math.isfinite(x) and x >= 0 for x in point) for point in data),
            f"{path}: invalid resource samples")
    checks["resource_samples"] += len(data)


for lane in ("out", "cap"):
    folder = root / lane
    summary = read(folder / "results.json")
    require(set(summary) == expected, f"{lane}: unexpected or missing scenarios: {sorted(set(summary) ^ expected)}")
    for key in sorted(expected.intersection(summary)):
        rnd, gateway = key.split(":")
        base = folder / rnd / gateway
        for label, path in ((gateway, base), ("direct", base / "direct")):
            if lane == "cap":
                count = run_capacity.COUNTS.get(label, run_capacity.DEFAULT_COUNT)
                probe(path / "warm.json", max(count // 10, 500), 64)
                probe(path / "cap.json", count, 64)
                if label != "direct":
                    resources(path / "cap-resources.json")
                    names = ("kpg", "kvk", "kch") if gateway.startswith("kaeso-logs-") else ("kpg", "kvk") if gateway.startswith("kaeso-") else ()
                    for name in names:
                        resources(path / f"cap-{name}-resources.json")
                continue
            probe(path / "warmup.json", 400, 4)
            for clients, count in run.SWEEP:
                probe(path / f"c{clients}.json", count, clients)
                if label != "direct":
                    resources(path / f"c{clients}-resources.json")
            stream = read(path / "stream.json")
            stream_errors = len(stream.get("errors", []))
            checks["stream_errors"] += stream_errors
            checks["streams"] += stream["count"]
            require((stream["count"], stream["concurrency"], stream["streaming"]) == (200, 16, True), f"{path}: wrong stream count")
            require(stream_errors == 0 and math.isclose(stream["chunk_fidelity"], 1), f"{path}: {stream_errors} stream errors, fidelity {stream['chunk_fidelity']}")
            if label != "direct":
                resources(path / "stream-resources.json")
            for session in sessions:
                sample = read(path / f"session_{session}.json")
                errors = len(sample["errors"])
                invalid = len(sample["invalid_tool_turns"])
                tools = sum(turn["tool"] for turn in sample["turns"])
                checks["session_errors"] += errors
                checks["invalid_tool_turns"] += invalid
                checks["tool_turns"] += tools
                checks["sessions"] += 1
                require(sample["turn_count"] == len(sample["turns"]) == 30 and tools > 0, f"{path} {session}: missing tool turns")
                require(errors == invalid == 0, f"{path} {session}: {errors} errors, {invalid} invalid tool turns")

report = {"configurations": len(run.GATEWAYS), "rounds": ROUNDS, "counts": dict(checks), "failures": failures}
print(json.dumps(report, indent=2))
sys.exit(bool(failures))

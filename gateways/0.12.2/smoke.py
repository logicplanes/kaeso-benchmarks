"""Smoke test before the long run: every gateway answers the sweep's request, a stream and one session, with 0 errors."""

from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, "/root")
import run  # noqa: E402

run.OUT = Path("/root/smoke")
NAMES = sys.argv[1:] or list(run.GATEWAYS)


def main() -> int:
    run.sh("pkill -x mock-upstream", check=False)
    mock = subprocess.Popen(run.pinned([str(run.BENCH / "target/release/mock-upstream")]),
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    run.wait_http(f"{run.MOCK}/health")
    bad = 0
    try:
        for name in NAMES:
            d = run.OUT / name
            d.mkdir(parents=True, exist_ok=True)
            t0 = time.time()
            try:
                target = run.GATEWAYS[name]()
            except Exception as e:  # noqa: BLE001
                print(f"{name}: START FAILED {str(e)[:400]}", flush=True)
                bad += 1
                run.docker_rm("gw", "kpg", "kvk", "kch")
                continue
            try:
                p = run.probe(target, f"{name}-smoke", 4, 200, d / "probe.json")
                s = run.stream(target, f"{name}-stream", d / "stream.json")
                c = run.session(target, "claude_code", True, d / "session.json")
                errs = len(p["errors"]) + len(s.get("errors", [])) + len(c["errors"]) + len(c["invalid_tool_turns"])
                print(f"{name}: probe p50 {p['latency_p50_ms']:.2f} ms, stream chunks ok, session {c['total_wall_time_ms']:.0f} ms, "
                      f"errors {errs} ({time.time() - t0:.0f} s)", flush=True)
                if errs:
                    print(json.dumps({"probe": p["errors"][:2], "stream": s.get("errors", [])[:2], "session": c["errors"][:2]})[:800])
                    bad += 1
            except Exception as e:  # noqa: BLE001
                print(f"{name}: FAILED {str(e)[:600]}", flush=True)
                run.sh(f"docker logs --tail 40 gw > {d}/gateway.log 2>&1", check=False)
                bad += 1
            finally:
                run.docker_rm("gw", *target.get("cleanup", []))
    finally:
        mock.terminate()
    print("SMOKE_OK" if bad == 0 else f"SMOKE_BAD {bad}", flush=True)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

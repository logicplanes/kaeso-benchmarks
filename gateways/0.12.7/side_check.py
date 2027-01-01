"""Which settings each of these gateways runs best with: its defaults, or the ones its own documentation gives for a server.

The capacity pass and the added time at 16 clients for each setting, three rounds in changing order. The comparison uses the
setting that answers more requests a second. Raw results go to /root/side.
"""

from __future__ import annotations

import json
import os
import random
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, "/root")
import run  # noqa: E402
import run_capacity  # noqa: E402

OUT = Path("/root/side")
SETTINGS = {
    "bifrost-default": lambda: run.start_bifrost(""),
    "bifrost-documented": run.start_bifrost,
    "agentgateway-default": lambda: run.start_agentgateway(""),
    "agentgateway-quiet": run.start_agentgateway,
    "litellm-python-one-worker": lambda: run.start_litellm_python(1),
    "litellm-python-two-workers": lambda: run.start_litellm_python(2),
}


def mock(delay: bool) -> subprocess.Popen:
    run.sh("pkill -x mock-upstream", check=False)
    env = {} if delay else {"MOCK_TTFT_MS": "0", "MOCK_ITL_MS": "0"}
    p = subprocess.Popen(run.pinned([str(run.BENCH / "target/release/mock-upstream")]), env={**os.environ, **env},
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    run.wait_http(f"{run.MOCK}/health")
    return p


def main() -> None:
    OUT.mkdir(exist_ok=True)
    path = OUT / "results.json"
    done = json.loads(path.read_text()) if path.exists() else {}
    names = sys.argv[1:] or list(SETTINGS)
    for r in range(1, 4):
        order = names[:]
        random.Random(300 + r).shuffle(order)
        for name in order:
            key = f"r{r}:{name}"
            if key in done:
                continue
            d = OUT / f"r{r}" / name
            d.mkdir(parents=True, exist_ok=True)
            count = 3000 if name.startswith("litellm-python") else run_capacity.DEFAULT_COUNT
            out = {}
            for lane, delay in (("capacity", False), ("added", True)):
                p = mock(delay)
                try:
                    clients, n = (64, count) if lane == "capacity" else (16, 4000)
                    direct = run.probe(run.DIRECT, "direct", clients, 60000 if lane == "capacity" else n, d / f"{lane}-direct.json")
                    target = SETTINGS[name]()
                    try:
                        run.probe(target, "warm", clients, max(n // 10, 400), d / f"{lane}-warm.json")
                        with run.Sampler("gw") as s:
                            g = run.probe(target, lane, clients, n, d / f"{lane}.json")
                    finally:
                        run.docker_rm("gw")
                finally:
                    p.terminate()
                    p.wait()
                out[lane] = {"rps": g["rps"], "p50_added_ms": g["latency_p50_ms"] - direct["latency_p50_ms"], "p99_added_ms": g["latency_p99_ms"] - direct["latency_p99_ms"],
                             "errors": len(g["errors"]), **s.summary()}
            done[key] = out
            path.write_text(json.dumps(done, indent=1))
            c, a = out["capacity"], out["added"]
            print(f"[{time.strftime('%H:%M:%S')}] {key}: {c['rps']:.0f} req/s, {c['avg_cpu_percent']:.0f}% CPU, {c['peak_rss_mb']:.0f} MB; "
                  f"16 clients +{a['p50_added_ms']:.2f}/+{a['p99_added_ms']:.2f} ms; errors {c['errors'] + a['errors']}", flush=True)
    print("SIDE_DONE", flush=True)


if __name__ == "__main__":
    main()

"""Run BerriAI/ai-gateway-bench's local lane for every gateway, Kaeso included.

Gateways run one at a time as containers on host networking, pinned to cores
GW_CPUS. The mock, the load drivers and gateway dependencies (Postgres, Valkey,
ClickHouse) run on DRIVER_CPUS. Every measurement uses the bench's own drivers
unchanged (load-probe, tools/run_http_bench.py, agents/session_runner.py) and is
paired with a direct-to-mock run of the same shape taken right before it.
"""

from __future__ import annotations

import base64
import json
import os
import random
import secrets
import subprocess
import sys
import threading
import time
from pathlib import Path

import httpx
import psutil

import plan
from plan import KAESO_VERSIONS

BENCH = Path("/root/ai-gateway-bench")
OUT = Path("/root/out")
GW_CPUS = "2,3"
DRIVER_CPUS = "0,1"
MOCK = "http://127.0.0.1:9000"
ROUNDS = int(os.environ.get("ROUNDS", plan.ROUNDS))
PY = str(BENCH / ".venv/bin/python")
PROBE = str(BENCH / "target/release/load-probe")
SWEEP = [(1, 1000), (4, 2000), (16, 4000), (64, 16000)]
CFG = Path("/root/cfg")


def sh(cmd: str, check: bool = True) -> str:
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if check and result.returncode != 0:
        raise RuntimeError(f"{cmd}\n{result.stdout}\n{result.stderr}")
    return result.stdout.strip()


def pinned(args: list[str]) -> list[str]:
    return ["taskset", "-c", DRIVER_CPUS, *args]


def docker_rm(*names: str) -> None:
    for name in names:
        # With its volumes: a database left behind takes about 50 MB, and hundreds of them fill the disk.
        sh(f"docker rm -f -v {name} >/dev/null 2>&1", check=False)


def require_running(containers: list[str]) -> None:
    for container in containers:
        if sh(f"docker inspect -f '{{{{.State.Running}}}}' {container}", check=False) != "true":
            raise RuntimeError(f"Benchmark container {container} exited before measurement")


def wait_http(url: str, timeout: float = 180, ok=lambda r: r.status_code < 500) -> None:
    deadline = time.time() + timeout
    last = None
    while time.time() < deadline:
        try:
            r = httpx.get(url, timeout=2)
            if ok(r):
                return
            last = r.status_code
        except httpx.HTTPError as e:
            last = e
        time.sleep(0.5)
    raise RuntimeError(f"{url} not ready: {last}")


class Sampler:
    """CPU and RSS of a container's whole process tree, sampled every 0.25 s."""

    def __init__(self, container: str):
        self.root = psutil.Process(int(sh(f"docker inspect -f '{{{{.State.Pid}}}}' {container}")))
        self.samples: list[tuple[float, float]] = []
        self._stop = threading.Event()
        self._procs: dict[int, psutil.Process] = {}

    def _tree(self) -> list[psutil.Process]:
        procs = [self.root, *self.root.children(recursive=True)]
        out = []
        for p in procs:
            known = self._procs.get(p.pid)
            if known is None:
                known = p
                known.cpu_percent(None)
                self._procs[p.pid] = known
            out.append(known)
        return out

    def rss_mb(self) -> float:
        total = 0
        for p in self._tree():
            try:
                total += p.memory_info().rss
            except psutil.Error:
                pass
        return total / 1_000_000

    def _run(self) -> None:
        self._tree()
        while not self._stop.wait(0.25):
            cpu = rss = 0.0
            for p in self._tree():
                try:
                    cpu += p.cpu_percent(None)
                    rss += p.memory_info().rss
                except psutil.Error:
                    pass
            self.samples.append((cpu, rss / 1_000_000))

    def __enter__(self):
        self.samples = []
        self._stop.clear()
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()
        return self

    def __exit__(self, *exc):
        self._stop.set()
        self._thread.join()

    def save_samples(self, path: Path) -> None:
        path.write_text(json.dumps(self.samples, separators=(",", ":")) + "\n")

    def summary(self) -> dict:
        busy = [c for c, _ in self.samples]
        return {
            "avg_cpu_percent": sum(busy) / len(busy) if busy else 0,
            "peak_rss_mb": max((r for _, r in self.samples), default=0),
            "samples": len(self.samples),
        }


# ---------------------------------------------------------------- gateways


LITELLM = plan.image(plan.LITELLM)
LITELLM_KEY = "sk-gwbench-0123456789abcdef0123456789abcdef"


def start_litellm_rust() -> dict:
    """The Rust gateway that ships in LiteLLM's release image, alone, as BerriAI runs it for its own benchmark."""
    docker_rm("gw")
    sh(
        f"docker run -d --name gw --network host --cpuset-cpus {GW_CPUS} "
        f"-e LITELLM_CONFIG=/app/config.yaml -e LITELLM_MASTER_KEY={LITELLM_KEY} "
        f"-e HOST=127.0.0.1 -e PORT=8101 -v {CFG}/litellm-rust.yaml:/app/config.yaml:ro "
        f"--entrypoint /app/.venv/bin/litellm-gateway {LITELLM}"
    )
    wait_http("http://127.0.0.1:8101/health/readiness", ok=lambda r: True)
    return {
        "url": "http://127.0.0.1:8101/v1/messages",
        "model": "anthropic/mock",
        "headers": [f"Authorization: Bearer {LITELLM_KEY}"],
        "containers": ["gw"],
    }


def start_litellm_python(workers: int = len(GW_CPUS.split(","))) -> dict:
    """LiteLLM's Python proxy with a worker for each of its CPUs, as its documentation says for a single machine."""
    docker_rm("gw")
    sh(
        f"docker run -d --name gw --network host --cpuset-cpus {GW_CPUS} "
        f"-e LITELLM_RUST_FIRST=0 -e NUM_WORKERS={workers} -e LITELLM_MASTER_KEY={LITELLM_KEY} -v {CFG}/litellm-python.yaml:/app/config.yaml:ro "
        f"{LITELLM} --config /app/config.yaml --port 8102 --host 127.0.0.1"
    )
    wait_http("http://127.0.0.1:8102/health/readiness", timeout=600, ok=lambda r: r.status_code == 200)
    return {
        "url": "http://127.0.0.1:8102/v1/messages",
        "model": "anthropic/mock",
        "headers": [f"Authorization: Bearer {LITELLM_KEY}"],
        "containers": ["gw"],
    }


# What Bifrost's Docker guide says to add for most production deployments, with its memory limit for 8 GB.
BIFROST_TUNED = "-e GOGC=200 -e GOMEMLIMIT=7200MiB --ulimit nofile=65536:65536 "


def start_bifrost(options: str = BIFROST_TUNED) -> dict:
    docker_rm("gw")
    sh(
        f"docker run -d --name gw --network host --cpuset-cpus {GW_CPUS} "
        f"{options}-e APP_PORT=8103 -e APP_HOST=127.0.0.1 --tmpfs /app/data:mode=1777 "
        f"-v {CFG}/bifrost.json:/cfg/config.json:ro --entrypoint sh {plan.image(plan.BIFROST)} "
        f"-c 'cp /cfg/config.json /app/data/config.json && exec /app/docker-entrypoint.sh /app/main'"
    )
    wait_http("http://127.0.0.1:8103/health", ok=lambda r: r.status_code == 200)
    return {
        "url": "http://127.0.0.1:8103/anthropic/v1/messages",
        "model": "mock/mock",
        "headers": [],
        "containers": ["gw"],
    }


# Agentgateway writes a line for every request by default; no other gateway here does.
AGENTGATEWAY_QUIET = "-e RUST_LOG=warn "


def start_agentgateway(options: str = AGENTGATEWAY_QUIET) -> dict:
    """Agentgateway with the configuration its maintainer proposed to ai-gateway-bench (pull request 2). Since then its base
    URL has become a prefix, so it ends in /v1."""
    docker_rm("gw")
    sh(
        f"docker run -d --name gw --network host --cpuset-cpus {GW_CPUS} {options}"
        f"-v {CFG}/agentgateway.yaml:/config.yaml:ro {plan.image(plan.AGENTGATEWAY)} -f /config.yaml"
    )
    wait_http("http://127.0.0.1:15021/healthz/ready", ok=lambda r: r.status_code == 200)
    return {
        "url": "http://127.0.0.1:8104/v1/messages",
        "model": "mock",
        "headers": [],
        "containers": ["gw"],
    }


def start_gomodel() -> dict:
    """GoModel with the settings BerriAI gives it in its own benchmark. Its model is named here, since the mock lists none."""
    docker_rm("gw")
    sh(
        f"docker run -d --name gw --network host --cpuset-cpus {GW_CPUS} "
        f"-e PORT=8105 -e ANTHROPIC_API_KEY=dummy -e ANTHROPIC_BASE_URL={MOCK}/v1 "
        f"-e LOGGING_ENABLED=false -e USAGE_ENABLED=false -e METRICS_ENABLED=false "
        f"-e RETRY_MAX_RETRIES=0 -e CIRCUIT_BREAKER_ENABLED=false -e MODEL_LIST_URL=off -e ANTHROPIC_MODELS=mock "
        f"{plan.image(plan.GOMODEL)}"
    )
    wait_http("http://127.0.0.1:8105/health", ok=lambda r: r.status_code == 200)
    return {
        "url": "http://127.0.0.1:8105/v1/messages",
        "model": "mock",
        "headers": [],
        "containers": ["gw"],
    }


def start_portkey() -> dict:
    docker_rm("gw")
    sh(f"docker run -d --name gw --network host --cpuset-cpus {GW_CPUS} {plan.image(plan.PORTKEY)}")
    wait_http("http://127.0.0.1:8787/", ok=lambda r: r.status_code == 200)
    return {
        "url": "http://127.0.0.1:8787/v1/messages",
        "model": "mock",
        "headers": [
            "x-portkey-provider: anthropic",
            f"x-portkey-custom-host: {MOCK}/v1",
            "x-api-key: dummy",
        ],
        "containers": ["gw"],
    }


PG = "postgres:18.6-alpine@sha256:9ba53c7d41ea093baf5c1ba635ba5434c4f979880527d49bb7d9237d3193085b"
VALKEY = "valkey/valkey:9.1.3-alpine@sha256:bf09d58e96d6b4524a15396b65b242bbe18beebbcc15a04d8ee75ddac62fae0b"
CLICKHOUSE = "clickhouse/clickhouse-server:26.3.62.3-alpine@sha256:1d45e52080e6ed136a6377863046a0e53d69fb0418d799f12e23184ed6460c55"


def start_kaeso(logs: bool = False, version: str = KAESO_VERSIONS[-1]) -> dict:
    docker_rm("gw", "kpg", "kvk", "kch")
    pw = secrets.token_hex(16)
    deps = f"--network host --cpuset-cpus {DRIVER_CPUS}"
    sh(f"docker run -d --name kpg {deps} -e POSTGRES_USER=kaeso -e POSTGRES_PASSWORD={pw} -e POSTGRES_DB=kaeso {PG}")
    sh(f"docker run -d --name kvk {deps} {VALKEY} valkey-server --requirepass {pw} --maxmemory 512mb --maxmemory-policy noeviction")
    if logs:
        sh(
            f"docker run -d --name kch {deps} --ulimit nofile=262144:262144 -v {CFG}/ch-ports.xml:/etc/clickhouse-server/config.d/zz-ports.xml:ro -e CLICKHOUSE_USER=kaeso "
            f"-e CLICKHOUSE_PASSWORD={pw} -e CLICKHOUSE_DB=kaeso {CLICKHOUSE}"
        )
    deps_to_sample = ["kpg", "kvk", *(["kch"] if logs else [])]
    for _ in range(120):
        require_running(deps_to_sample)
        if subprocess.run(f"docker exec kpg pg_isready -h 127.0.0.1 -U kaeso -d kaeso", shell=True, capture_output=True).returncode == 0:
            break
        time.sleep(0.5)
    else:
        raise RuntimeError("PostgreSQL did not get ready")
    if logs:
        wait_http("http://127.0.0.1:8123/ping", ok=lambda r: r.status_code == 200)
    master = base64.b64encode(secrets.token_bytes(32)).decode()
    ch = f"http://kaeso:{pw}@127.0.0.1:8123" if logs else ""
    sh(
        f"docker run -d --name gw --network host --cpuset-cpus {GW_CPUS} "
        f"-e KAESO_PUBLIC_URL=http://127.0.0.1:8080 "
        f"-e KAESO_POSTGRES_URL=postgres://kaeso:{pw}@127.0.0.1:5432/kaeso "
        f"-e KAESO_VALKEY_URL=redis://:{pw}@127.0.0.1:6379 "
        f"-e KAESO_CLICKHOUSE_URL={ch} -e KAESO_MASTER_KEYS=k1:{master} "
        f"-e KAESO_MAIL_TRANSPORT=log -e KAESO_LOG_FORMAT=json "
        f"-e KAESO_PROVIDERS_ANTHROPIC_BASE_URL={MOCK} -e KAESO_PROVIDERS_OPENAI_BASE_URL={MOCK} "
        f"{plan.KAESO}:{version}"
    )
    wait_http("http://127.0.0.1:8080/readyz", ok=lambda r: r.status_code == 200)
    import re
    operator = "kaeso-instance" if tuple(map(int, version.split("."))) >= (0, 8, 0) else "kaeso"
    link = sh(f"docker exec gw {operator} setup-link 2>&1")
    match = re.search(r"token=([A-Za-z0-9_.~-]+)", link)
    if not match:
        raise RuntimeError("The gateway did not return a setup token")
    token = match.group(1)
    base = "http://127.0.0.1:8080/platform/v1"
    origin = {"Origin": "http://127.0.0.1:8080"}
    with httpx.Client(timeout=30, headers=origin) as c:
        c.post(f"{base}/auth/setup", json={
            "token": token, "email": "owner@example.com", "name": "Bench",
            "org_name": "Bench", "password": pw,
        }).raise_for_status()
        org = c.get(f"{base}/auth/session").json()["memberships"][0]["org_id"]
        made = c.post(f"{base}/orgs/{org}/projects", json={"name": "Bench"})
        made.raise_for_status()
        project = made.json()["id"]
        c.post(f"{base}/orgs/{org}/credentials", json={"provider": "anthropic", "name": "mock", "secret": "sk-mock-anthropic"}).raise_for_status()
        c.post(f"{base}/orgs/{org}/projects/{project}/models", json={"provider": "anthropic", "model_id": "claude-haiku-4-5"}).raise_for_status()
        key = c.post(f"{base}/orgs/{org}/projects/{project}/keys", json={"name": "bench"})
        key.raise_for_status()
        api_key = key.json()["secret"]
    return {
        "url": "http://127.0.0.1:8080/v1/messages",
        "model": "claude-haiku-4-5",
        "headers": [f"Authorization: Bearer {api_key}"],
        "containers": ["gw"],
        "cleanup": deps_to_sample,
    }


def started(name: str, log_dir: Path) -> dict:
    """Starts a gateway; one that doesn't come up is started once more, and the log of the failed start is kept."""
    for attempt in (1, 2):
        try:
            target = GATEWAYS[name]()
            require_running([*target["containers"], *target.get("cleanup", [])])
            return target
        except Exception as e:  # noqa: BLE001
            log_dir.mkdir(parents=True, exist_ok=True)
            for container in ("gw", "kpg", "kvk", "kch"):
                sh(f"docker logs --tail 300 {container} > {log_dir}/start-failed-{attempt}-{container}.log 2>&1", check=False)
            docker_rm("gw", "kpg", "kvk", "kch")
            print(f"   {name} didn't start (attempt {attempt}): {str(e)[:200]}", flush=True)
            if attempt == 2:
                raise
            time.sleep(3)


GATEWAYS = {
    **{f"kaeso-{v}": (lambda v=v: start_kaeso(version=v)) for v in KAESO_VERSIONS},
    **{f"kaeso-logs-{v}": (lambda v=v: start_kaeso(logs=True, version=v)) for v in KAESO_VERSIONS},
    "litellm-rust": start_litellm_rust,
    "litellm-python": start_litellm_python,
    "bifrost": start_bifrost,
    "agentgateway": start_agentgateway,
    "gomodel": start_gomodel,
    "portkey": start_portkey,
}

DIRECT = {"url": f"{MOCK}/v1/messages", "model": "anthropic/mock", "headers": []}


# ---------------------------------------------------------------- measurements


def probe(target: dict, label: str, concurrency: int, count: int, out: Path) -> dict:
    args = [PROBE, "--label", label, "--url", target["url"], "--count", str(count),
            "--concurrency", str(concurrency), "--model", target["model"], "--output", str(out)]
    for h in target["headers"]:
        args += ["--header", h]
    subprocess.run(pinned(args), check=True, capture_output=True)
    return json.loads(out.read_text())


def stream(target: dict, label: str, out: Path) -> dict:
    args = [PY, "tools/run_http_bench.py", "--label", label, "--url", target["url"], "--endpoint", "anthropic",
            "--model", target["model"], "--output", str(out), "--count", "200", "--stream",
            "--concurrency", "16", "--expected-chunks", "45"]
    for h in target["headers"]:
        args += ["--header", h]
    subprocess.run(pinned(args), check=True, capture_output=True, cwd=BENCH)
    return json.loads(out.read_text())


def session(target: dict, profile: str, streaming: bool, out: Path) -> dict:
    args = [PY, "agents/session_runner.py", "--profile", profile, "--url", target["url"],
            "--model", target["model"], "--output", str(out)]
    if not streaming:
        args.append("--non-stream")
    for h in target["headers"]:
        args += ["--header", h]
    subprocess.run(pinned(args), check=True, capture_output=True, cwd=BENCH)
    return json.loads(out.read_text())


def suite(name: str, target: dict, d: Path, sampler: Sampler | None) -> dict:
    d.mkdir(parents=True, exist_ok=True)
    res: dict = {"sweep": {}, "stream": None, "sessions": {}}
    probe(target, f"{name}-warmup", 4, 400, d / "warmup.json")
    if sampler:
        res["idle_rss_mb"] = sampler.rss_mb()
    for conc, count in SWEEP:
        if sampler:
            with sampler:
                r = probe(target, f"{name}-c{conc}", conc, count, d / f"c{conc}.json")
            r["resources"] = sampler.summary()
            sampler.save_samples(d / f"c{conc}-resources.json")
        else:
            r = probe(target, f"{name}-c{conc}", conc, count, d / f"c{conc}.json")
        r["error_count"] = len(r.pop("errors"))
        res["sweep"][conc] = r
    try:
        if sampler:
            with sampler:
                s = stream(target, f"{name}-stream", d / "stream.json")
            s["resources"] = sampler.summary()
            sampler.save_samples(d / "stream-resources.json")
        else:
            s = stream(target, f"{name}-stream", d / "stream.json")
        s["error_count"] = len(s.get("errors", []))
        s["error_sample"] = s.pop("errors", [])[:3]
        res["stream"] = s
    except subprocess.CalledProcessError as e:
        res["stream"] = {"failed": e.stderr.decode()[-500:] if e.stderr else str(e)}
    for profile in ("claude_code", "codex"):
        for streaming in (False, True):
            key = f"{profile}_{'stream' if streaming else 'nonstream'}"
            try:
                r = session(target, profile, streaming, d / f"session_{key}.json")
                res["sessions"][key] = {
                    "total_wall_time_ms": r["total_wall_time_ms"],
                    "error_count": len(r["errors"]),
                    "invalid_tool_turns": len(r["invalid_tool_turns"]),
                    "error_sample": r["errors"][:2],
                }
            except subprocess.CalledProcessError as e:
                res["sessions"][key] = {"failed": (e.stderr.decode() if e.stderr else str(e))[-500:]}
    if sampler:
        res["end_rss_mb"] = sampler.rss_mb()
    return res


def main() -> None:
    names = sys.argv[1:] or list(GATEWAYS)
    OUT.mkdir(exist_ok=True)
    sh("pkill -x mock-upstream", check=False)
    mock = subprocess.Popen(pinned([str(BENCH / "target/release/mock-upstream")]),
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    wait_http(f"{MOCK}/health")
    results_path = OUT / "results.json"
    results = json.loads(results_path.read_text()) if results_path.exists() else {}
    try:
        for rnd in range(1, ROUNDS + 1):
            order = names[:]
            random.Random(rnd).shuffle(order)
            for name in order:
                key = f"r{rnd}:{name}"
                if key in results:
                    continue
                print(f"[{time.strftime('%H:%M:%S')}] round {rnd} {name}: direct", flush=True)
                direct = suite("direct", DIRECT, OUT / f"r{rnd}" / name / "direct", None)
                print(f"[{time.strftime('%H:%M:%S')}] round {rnd} {name}: gateway", flush=True)
                target = started(name, OUT / f"r{rnd}" / name)
                try:
                    sampler = Sampler(target["containers"][0])
                    gw = suite(name, target, OUT / f"r{rnd}" / name, sampler)
                finally:
                    sh(f"docker logs --tail 200 gw > {OUT}/r{rnd}/{name}/gateway.log 2>&1", check=False)
                    docker_rm("gw", *target.get("cleanup", []))
                results[key] = {"gateway": gw, "direct": direct}
                checkpoint = results_path.with_suffix(".tmp")
                checkpoint.write_text(json.dumps(results, indent=1))
                checkpoint.replace(results_path)
                c16 = gw["sweep"][16]
                print(f"   c16 p50 {c16['latency_p50_ms']:.2f} p99 {c16['latency_p99_ms']:.2f} "
                      f"(direct {direct['sweep'][16]['latency_p50_ms']:.2f}/{direct['sweep'][16]['latency_p99_ms']:.2f}) "
                      f"errors {c16['error_count']}", flush=True)
    finally:
        mock.terminate()


if __name__ == "__main__":
    main()

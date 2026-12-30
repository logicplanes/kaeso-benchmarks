"""Starts one Kaeso release with fresh databases, and BerriAI/ai-gateway-bench's own mock provider and load probe.

From the harness behind https://kaeso.app/benchmarks. What is different: the gateway, the mock provider, the load probe and
the databases each have CPUs of their own (LAYOUT), and only Kaeso is left. Requests, provider and probe are unchanged.
"""

from __future__ import annotations

import base64
import json
import os
import re
import secrets
import subprocess
import threading
import time
from pathlib import Path

import httpx
import psutil

from paired_plan import VERSIONS

BENCH = Path("/root/ai-gateway-bench")
# Which CPUs each part has, as siblings.py wrote it for this machine. The gateway has two, as in every run before.
LAYOUT = {"databases": "0,1,2,3", "gateway": "4,5", "mock": "6,7,8,9", "probe": "10,11,12,13", "scripts": "14,15"}
LAYOUT_FILE = Path(os.environ.get("LAYOUT", "/root/layout.json"))
if LAYOUT_FILE.exists():
    LAYOUT = json.loads(LAYOUT_FILE.read_text())
MOCK = "http://127.0.0.1:9000"
PROBE = str(BENCH / "target/release/load-probe")
CFG = Path("/root/cfg")


def sh(cmd: str, check: bool = True) -> str:
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if check and result.returncode != 0:
        raise RuntimeError(f"{cmd}\n{result.stdout}\n{result.stderr}")
    return result.stdout.strip()


def pinned(args: list[str], part: str) -> list[str]:
    return ["taskset", "-c", LAYOUT[part], *args]


def mock(delay: bool) -> subprocess.Popen:
    """The mock provider: 22 ms an answer as it comes, or none at all."""
    sh("pkill -x mock-upstream", check=False)
    env = {} if delay else {"MOCK_TTFT_MS": "0", "MOCK_ITL_MS": "0"}
    process = subprocess.Popen(pinned([str(BENCH / "target/release/mock-upstream")], "mock"), env={**os.environ, **env},
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    wait_http(f"{MOCK}/health")
    return process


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


PG = "postgres:18.6-alpine@sha256:9ba53c7d41ea093baf5c1ba635ba5434c4f979880527d49bb7d9237d3193085b"
VALKEY = "valkey/valkey:9.1.3-alpine@sha256:bf09d58e96d6b4524a15396b65b242bbe18beebbcc15a04d8ee75ddac62fae0b"
CLICKHOUSE = "clickhouse/clickhouse-server:26.3.62.3-alpine@sha256:1d45e52080e6ed136a6377863046a0e53d69fb0418d799f12e23184ed6460c55"


def start_kaeso(logs: bool = False, version: str = VERSIONS[-1]) -> dict:
    docker_rm("gw", "kpg", "kvk", "kch")
    pw = secrets.token_hex(16)
    deps = f"--network host --cpuset-cpus {LAYOUT['databases']}"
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
        f"docker run -d --name gw --network host --cpuset-cpus {LAYOUT['gateway']} "
        f"-e KAESO_PUBLIC_URL=http://127.0.0.1:8080 "
        f"-e KAESO_POSTGRES_URL=postgres://kaeso:{pw}@127.0.0.1:5432/kaeso "
        f"-e KAESO_VALKEY_URL=redis://:{pw}@127.0.0.1:6379 "
        f"-e KAESO_CLICKHOUSE_URL={ch} -e KAESO_MASTER_KEYS=k1:{master} "
        f"-e KAESO_MAIL_TRANSPORT=log -e KAESO_LOG_FORMAT=json "
        f"-e KAESO_PROVIDERS_ANTHROPIC_BASE_URL={MOCK} -e KAESO_PROVIDERS_OPENAI_BASE_URL={MOCK} "
        f"ghcr.io/logicplanes/kaeso-gateway:{version}"
    )
    wait_http("http://127.0.0.1:8080/readyz", ok=lambda r: r.status_code == 200)
    link = sh("docker exec gw kaeso-instance setup-link 2>&1")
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
    **{f"kaeso-{v}": (lambda v=v: start_kaeso(version=v)) for v in VERSIONS},
    **{f"kaeso-logs-{v}": (lambda v=v: start_kaeso(logs=True, version=v)) for v in VERSIONS},
}

DIRECT = {"url": f"{MOCK}/v1/messages", "model": "anthropic/mock", "headers": []}


# ---------------------------------------------------------------- measurements


def probe(target: dict, label: str, concurrency: int, count: int, out: Path) -> dict:
    args = [PROBE, "--label", label, "--url", target["url"], "--count", str(count),
            "--concurrency", str(concurrency), "--model", target["model"], "--output", str(out)]
    for h in target["headers"]:
        args += ["--header", h]
    subprocess.run(pinned(args, "probe"), check=True, capture_output=True)
    return json.loads(out.read_text())

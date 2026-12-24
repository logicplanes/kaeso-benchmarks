"""Kaeso 0.8.0, 0.10.7 and 0.11.1, each with request logs off and on, in 20 paired rounds.

paired.py smoke               every configuration answers, without an error
paired.py room [rounds]       does the load have room: 0.11.1 with all of the load's CPUs and with half of them (8 rounds)
paired.py capacity [rounds]   64 clients against a provider that answers at once: requests a second, CPU and memory (20)
paired.py latency [rounds]    1, 4 and 16 clients against a provider that takes 22 ms: what the gateway adds (20)

Every measurement has a gateway and databases of its own, started for it, right after a direct run of the same shape. Each
round shuffles the order anew, from a fixed seed. A run that broke off goes on where it stopped.
"""
import json
import random
import sys
import time
from pathlib import Path
from statistics import mean

sys.path.insert(0, "/root")
import run  # noqa: E402
from paired_plan import COUNT, DIRECT_COUNT, FULL, LEAST_DIRECT, LOAD, MOST_USED, NAMES, NEWEST, SEEDS, SWEEP  # noqa: E402

OUT = Path("/root")


def ticks():
    """Per CPU: the time it worked, the time the host took from it, and all of it, in clock ticks."""
    out = {}
    for line in Path("/proc/stat").read_text().splitlines():
        name, *rest = line.split()
        if name.startswith("cpu") and name != "cpu":
            user, nice, system, idle, iowait, irq, softirq, steal = map(int, rest[:8])
            out[int(name[3:])] = (user + nice + system + irq + softirq, steal, user + nice + system + idle + iowait + irq + softirq + steal)
    return out


def used(before):
    """For each part: the share of its CPUs that was busy since `before`, its busiest CPU, and what the host took."""
    after, out = ticks(), {}
    for part, cpus in run.LAYOUT.items():
        own = [tuple(x - y for x, y in zip(after[c], before[c])) for c in map(int, cpus.split(","))]
        out[part] = {
            "busy": sum(b for b, _, _ in own) / sum(t for _, _, t in own),
            "busiest": max(b / t for b, _, t in own),
            "steal": sum(s for _, s, _ in own) / sum(t for _, _, t in own),
        }
    return out


def cpu_us(container):
    cid = run.sh(f"docker inspect -f '{{{{.Id}}}}' {container}")
    for line in Path(f"/sys/fs/cgroup/system.slice/docker-{cid}.scope/cpu.stat").read_text().splitlines():
        if line.startswith("usage_usec "):
            return int(line.split()[1])
    raise RuntimeError("no usage_usec")


def measured(target, label, clients, count, d):
    """One run of the load probe, with the CPU time of each container and of each part's CPUs around it."""
    containers = [*target.get("containers", []), *target.get("cleanup", [])]
    sampler = run.Sampler("gw") if target.get("containers") else None
    spent, before = {c: cpu_us(c) for c in containers}, ticks()
    if sampler:
        with sampler:
            r = run.probe(target, label, clients, count, d / f"{label}.json")
    else:
        r = run.probe(target, label, clients, count, d / f"{label}.json")
    r["used"] = used(before)
    r["cpu_us"] = {c: cpu_us(c) - spent[c] for c in containers}
    if sampler:
        r["peak_rss_mb"] = sampler.summary()["peak_rss_mb"]
    r["error_count"] = len(r.pop("errors"))
    return r


def capacity(target, name, d):
    d.mkdir(parents=True, exist_ok=True)
    count = COUNT if target.get("containers") else DIRECT_COUNT
    run.probe(target, "warmup", FULL, count // 10, d / "warmup.json")
    return measured(target, "full", FULL, count, d)


def latency(target, name, d):
    d.mkdir(parents=True, exist_ok=True)
    run.probe(target, "warmup", 4, 400, d / "warmup.json")
    return {str(clients): measured(target, f"c{clients}", clients, count, d) for clients, count in SWEEP}


def errors(side):
    return side["error_count"] if "error_count" in side else sum(x["error_count"] for x in side.values())


def pair(shape, name, d):
    direct = shape(run.DIRECT, "direct", d / "direct")
    target = run.started(name, d)
    try:
        return {"gateway": shape(target, name, d), "direct": direct}
    finally:
        run.sh(f"docker logs --tail 200 gw > {d}/gateway.log 2>&1", check=False)
        run.docker_rm("gw", *target.get("cleanup", []))


class Results:
    def __init__(self, lane):
        self.dir = OUT / lane
        self.dir.mkdir(parents=True, exist_ok=True)
        self.path = self.dir / "results.json"
        self.done = json.loads(self.path.read_text()) if self.path.exists() else {}

    def keep(self, key, value):
        self.done[key] = value
        part = self.path.with_suffix(".tmp")
        part.write_text(json.dumps(self.done, indent=1))
        part.replace(self.path)


def say(text):
    print(f"[{time.strftime('%H:%M:%S')}] {text}", flush=True)


def shown(v):
    g, u = v["gateway"], v["gateway"]["used"]
    return (f"{g['rps']:.0f} req/s, direct {v['direct']['rps']:.0f}, busy: "
            + ", ".join(f"{part} {100 * u[part]['busy']:.0f}%" for part in u) + f", errors {errors(g) + errors(v['direct'])}")


def rounds_of(lane, names, rounds):
    for r in range(1, rounds + 1):
        order = names[:]
        random.Random(SEEDS[lane] + r).shuffle(order)
        for name in order:
            yield r, name


def lane(which, rounds):
    results, shape = Results(which), {"capacity": capacity, "latency": latency}[which]
    mock = run.mock(delay=which == "latency")
    try:
        for r, name in rounds_of(which, NAMES, rounds):
            key = f"r{r}:{name}"
            if key not in results.done:
                v = pair(shape, name, results.dir / f"r{r}" / name)
                results.keep(key, v)
                say(f"{which} {key} " + (shown(v) if which == "capacity" else f"errors {errors(v['gateway']) + errors(v['direct'])}"))
    finally:
        mock.terminate()
    print(f"{which.upper()}_DONE", flush=True)


def room(rounds):
    """The same gateway with the load on all of its CPUs and on half of them."""
    results, whole = Results("room"), dict(run.LAYOUT)
    half = {part: ",".join(cpus.split(",")[: (cpus.count(",") + 1) // 2]) if part in LOAD else cpus for part, cpus in whole.items()}
    names = [f"{load}:kaeso-{logs}{NEWEST}" for load in ("all", "half") for logs in ("", "logs-")]
    try:
        for r, name in rounds_of("room", names, rounds):
            key = f"r{r}:{name}"
            if key in results.done:
                continue
            load, gateway = name.split(":")
            run.LAYOUT.update(whole if load == "all" else half)
            mock = run.mock(delay=False)
            try:
                v = pair(capacity, gateway, results.dir / f"r{r}" / name.replace(":", "-"))
            finally:
                mock.terminate()
                mock.wait()
            results.keep(key, v)
            say(f"room {key} {shown(v)}")
    finally:
        run.LAYOUT.update(whole)
    tight = no_room({k: v for k, v in results.done.items() if ":all:" in k})
    for line in tight:
        print(line, flush=True)
    print("ROOM_FAILED" if tight else "ROOM_OK", flush=True)
    return 1 if tight else 0


def no_room(done):
    out = []
    for key, v in done.items():
        for part in LOAD:
            u = v["gateway"]["used"][part]
            if u["busy"] > MOST_USED:
                out.append(f"{key}: {part} used {100 * u['busy']:.0f}% of its CPUs")
    for name in {key.split(":", 1)[1] for key in done}:
        times = mean(v["direct"]["rps"] / v["gateway"]["rps"] for key, v in done.items() if key.split(":", 1)[1] == name)
        if times < LEAST_DIRECT:
            out.append(f"{name}: the direct runs answered only {times:.1f} times as many")
    return out


def smoke():
    bad, mock = 0, run.mock(delay=True)
    try:
        for name in NAMES:
            d = OUT / "smoke" / name
            d.mkdir(parents=True, exist_ok=True)
            try:
                target = run.started(name, d)
                try:
                    r = measured(target, "smoke", 4, 200, d)
                finally:
                    run.docker_rm("gw", *target.get("cleanup", []))
                say(f"{name}: p50 {r['latency_p50_ms']:.2f} ms, errors {r['error_count']}")
                bad += r["error_count"] > 0
            except Exception as e:  # noqa: BLE001
                say(f"{name}: FAILED {str(e)[:600]}")
                bad += 1
    finally:
        mock.terminate()
    print("SMOKE_BAD" if bad else "SMOKE_OK", flush=True)
    return 1 if bad else 0


if __name__ == "__main__":
    what, rounds = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else None
    if what == "smoke":
        sys.exit(smoke())
    if what == "room":
        sys.exit(room(rounds or 8))
    lane(what, rounds or 20)

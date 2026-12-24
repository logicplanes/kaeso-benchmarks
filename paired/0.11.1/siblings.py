"""Finds which CPUs share a core, and gives each part of the benchmark whole cores: writes /root/layout.json.

A droplet hides this from lscpu ("Thread(s) per core: 1"), but two CPUs of one core slow each other down. If the gateway
shared a core with the load probe, a faster gateway would slow itself. So each pair of CPUs counts at the same time, and
a pair that gets clearly less done than alone is one core. Takes a few seconds, or some minutes where no CPU shares a core.
"""
import json
import multiprocessing
import os
import sys
import time
from pathlib import Path

SECONDS, TRIES, SHARED = 0.2, 3, 0.8
# How many cores each part gets, by the machine's cores. The gateway always has one core, two CPUs, as in every run before.
CORES = {8: {"databases": 2, "gateway": 1, "mock": 2, "probe": 2, "scripts": 1}, 4: {"databases": 1, "gateway": 1, "mock": 1, "probe": 1}}


def count(cpu, start, out):
    os.sched_setaffinity(0, {cpu})
    while time.time() < start:
        pass
    n, end = 0, start + SECONDS
    while time.time() < end:
        for _ in range(2000):
            n += 1
    out.put((cpu, n))


def together(*cpus):
    out, start = multiprocessing.Queue(), time.time() + 0.05
    workers = [multiprocessing.Process(target=count, args=(cpu, start, out)) for cpu in cpus]
    for w in workers:
        w.start()
    done = dict(out.get() for _ in workers)
    for w in workers:
        w.join()
    return done


def shares(a, b):
    """How much of its own speed `a` keeps while `b` works too, and the other way round; the mean of both."""
    kept = []
    while len(kept) < TRIES:
        alone, both = {**together(a), **together(b)}, together(a, b)
        kept.append((both[a] / alone[a] + both[b] / alone[b]) / 2)
        # Other work on the machine can make two cores look like one, but nothing makes one core look like two.
        if kept[-1] >= SHARED:
            break
    return max(kept)


def main():
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "/root/layout.json")
    cpus = sorted(os.sched_getaffinity(0))
    if len(cpus) < 8:
        sys.exit(f"{len(cpus)} CPUs: the benchmark needs 8")
    pairs, free = [], cpus[:]
    while free:
        a, kept, b = free.pop(0), {}, None
        # The usual places first: the neighbour, and the CPU half the machine further.
        for c in sorted(free, key=lambda c: c not in (a + 1, a + len(cpus) // 2)):
            kept[c] = shares(a, c)
            if kept[c] < SHARED:
                b = c
                break
        print(a, {c: round(k, 2) for c, k in kept.items()}, flush=True)
        if b is not None:
            free.remove(b)
            pairs.append((a, b))
        else:
            pairs.append((a, None))
    cores = [p for p in pairs if p[1] is not None]
    if len(cores) * 2 != len(cpus):
        if cores:
            sys.exit(f"only some CPUs seem to share a core ({cores}); the machine is too busy to tell, run it again")
        # No CPU slows another one: each is a core of its own, and neighbours will do.
        cores = [(cpus[i], cpus[i + 1]) for i in range(0, len(cpus) - 1, 2)]
    # CPU 0 takes most of the machine's own interrupts, so its core goes to the databases.
    layout, left = {}, cores[:]
    for part, n in CORES[8 if len(cores) >= 8 else 4].items():
        layout[part] = ",".join(str(cpu) for core in left[:n] for cpu in core)
        left = left[n:]
    layout.setdefault("scripts", layout["databases"])
    path.write_text(json.dumps(layout) + "\n")
    print("SHARED" if pairs[0][1] is not None else "NOT SHARED", json.dumps(layout), flush=True)


if __name__ == "__main__":
    main()

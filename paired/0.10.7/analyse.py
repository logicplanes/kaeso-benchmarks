"""Every comparison of the test, from the raw results. python3 analyse.py <raw dir> <output dir>; needs nothing but Python.

Each comparison pairs two configurations round by round. The figure is the mean of the paired differences with its 99% t
interval. "holds" means that the interval leaves out zero. All of it was written down before the test ran.
"""
import csv
import json
import random
import sys
from pathlib import Path
from statistics import mean, stdev

import paired_plan as plan

RAW, OUT = Path(sys.argv[1]), Path(sys.argv[2])
ROOM_CHECK = "https://github.com/logicplanes/kaeso-benchmarks/blob/main/paired/0.10.7/README.md#the-room-check"
# The t distribution's 99.5% point, by rounds less one.
T99 = {
    2: 9.9248432, 3: 5.8409093, 4: 4.6040949, 5: 4.032143, 6: 3.707428, 7: 3.4994833, 8: 3.3553873, 9: 3.2498355,
    10: 3.1692727, 11: 3.1058065, 12: 3.0545396, 13: 3.0122758, 14: 2.9768427, 15: 2.9467129, 16: 2.9207816, 17: 2.8982305,
    18: 2.8784405, 19: 2.8609346, 20: 2.8453397, 21: 2.8313596, 22: 2.8187561, 23: 2.8073357, 24: 2.7969395, 25: 2.7874358,
    26: 2.7787145, 27: 2.770683, 28: 2.7632625, 29: 2.7563859,
}
raw = {lane: json.loads((RAW / f"{lane}.json").read_text()) for lane in ("room", "capacity", "latency")}


def errors(side):
    return side["error_count"] if "error_count" in side else sum(x["error_count"] for x in side.values())


def rounds_of(lane, names):
    """The rounds that count: complete, in the order of their seeds, without an error. One with an error goes as a whole."""
    done, order, r = raw[lane], [], 0
    while any(k.startswith(f"r{r + 1}:") for k in done):
        r += 1
        shuffled = names[:]
        random.Random(plan.SEEDS[lane] + r).shuffle(shuffled)
        order += [f"r{r}:{n}" for n in shuffled]
    assert list(done) == order, f"{lane}: the rounds aren't complete, or not in their seeds' order"
    good = [i for i in range(1, r + 1) if not any(errors(s) for n in names for s in done[f"r{i}:{n}"].values())]
    print(f"{lane}: {r} rounds, {r - len(good)} left out for errors" + (f": {sorted(set(range(1, r + 1)) - set(good))}" if len(good) < r else ""))
    return good


def interval(x):
    middle, half = mean(x), T99_of(len(x)) * stdev(x) / len(x) ** 0.5
    return middle, middle - half, middle + half


def T99_of(n):
    if n - 1 not in T99:
        sys.exit(f"{n} rounds count: add the t distribution's 99.5% point for {n - 1} degrees of freedom to T99")
    return T99[n - 1]


def row(test, logs, earlier, later, measure, unit, a, b):
    middle, low, high = interval([y - x for x, y in zip(a, b)])
    base = mean(a)
    return {
        "test": test, "logs": logs, "earlier": earlier, "later": later, "measure": measure, "unit": unit, "rounds": len(a),
        "earlier_mean": base, "later_mean": mean(b), "difference": middle, "low99": low, "high99": high,
        "percent": 100 * middle / base, "percent_low99": 100 * low / base, "percent_high99": 100 * high / base, "holds": low > 0 or high < 0,
    }


def cell(lane, r, name):
    return raw[lane][f"r{r}:{name}"]


def added(r, n, clients, key):
    v = cell("latency", r, n)
    return v["gateway"][clients][key] - v["direct"][clients][key]


CAPACITY = {
    "requests a second, 64 clients": ("requests/s", lambda r, n: cell("capacity", r, n)["gateway"]["rps"]),
    "CPU a request, 64 clients": ("us", lambda r, n: cell("capacity", r, n)["gateway"]["cpu_us"]["gw"] / plan.COUNT),
    "peak memory, 64 clients": ("MB", lambda r, n: cell("capacity", r, n)["gateway"]["peak_rss_mb"]),
}
LATENCY = {
    **{f"added {p}, {c} client{'s' if c != '1' else ''}": ("ms", lambda r, n, c=c, p=p: added(r, n, c, f"latency_{p}_ms")) for c in ("1", "4", "16") for p in ("p50", "p99")},
    "CPU a request, 16 clients": ("us", lambda r, n: cell("latency", r, n)["gateway"]["16"]["cpu_us"]["gw"] / 4000),
}


def room():
    """What each part of the load used at full load, and whether the gateway slows down with half of the load's CPUs."""
    print("\nROOM: at full load, the mean and the most of any run")
    out = {}
    for name in plan.NAMES:
        runs = [cell("capacity", r, name) for r in good["capacity"]]
        parts = {part: [v["gateway"]["used"][part]["busy"] for v in runs] for part in ("gateway", *plan.LOAD)}
        times = [v["direct"]["rps"] / v["gateway"]["rps"] for v in runs]
        steal = max(p["steal"] for v in runs for p in v["gateway"]["used"].values())
        out[name] = {**{part: {"mean": mean(x), "most": max(x)} for part, x in parts.items()}, "direct_times": {"mean": mean(times), "least": min(times)}, "steal_most": steal}
        print(f"  {name:18s} " + ", ".join(f"{part} {100 * mean(x):.0f}% (most {100 * max(x):.0f}%)" for part, x in parts.items())
              + f", direct {mean(times):.1f}x (least {min(times):.1f}x), taken by the host {100 * steal:.1f}%")
    bad = [n for n, v in out.items() if v["gateway"]["mean"] < 0.9 or max(v[p]["most"] for p in plan.LOAD) > plan.MOST_USED or v["direct_times"]["mean"] < plan.LEAST_DIRECT]
    halves = []
    for logs, prefix in (("off", ""), ("on", "logs-")):
        name = f"kaeso-{prefix}{plan.NEWEST}"
        a, b = ([cell("room", r, f"{load}:{name}")["gateway"]["rps"] for r in good["room"]] for load in ("all", "half"))
        halves.append(row("room", logs, "all of the load's CPUs", "half of them", "requests a second, 64 clients", "requests/s", a, b))
        h = halves[-1]
        print(f"  {name} with half of the load's CPUs: {h['percent']:+.1f}% ({h['percent_low99']:+.1f} to {h['percent_high99']:+.1f})")
    enough = not bad and all(abs(h["percent"]) < plan.HALF_MOVES for h in halves)
    print("  The load had room enough." if enough else f"  NOT ENOUGH ROOM OR NOT THE GATEWAY'S LIMIT: {bad or 'half of the CPUs changed too much'}")
    return {"enough": enough, "configurations": out}, halves


names_room = [f"{load}:kaeso-{logs}{plan.NEWEST}" for load in ("all", "half") for logs in ("", "logs-")]
good = {"room": rounds_of("room", names_room), "capacity": rounds_of("capacity", plan.NAMES), "latency": rounds_of("latency", plan.NAMES)}
rows = []
for logs, prefix in (("off", ""), ("on", "logs-")):
    for earlier, later in plan.PAIRS:
        for lane, measures in (("capacity", CAPACITY), ("latency", LATENCY)):
            for name, (unit, value) in measures.items():
                a, b = ([value(r, f"kaeso-{prefix}{v}") for r in good[lane]] for v in (earlier, later))
                rows.append(row(lane, logs, earlier, later, name, unit, a, b))
load, halves = room()
rows += halves

host = (RAW / "host.txt").read_text().splitlines()
OUT.mkdir(parents=True, exist_ok=True)
head = {"date": host[0].split(": ", 1)[1][:10], "machine": host[1], "cpu": next(x.split(":", 1)[1].strip() for x in host if x.startswith("Model name")),
        "statistic": "mean of the paired differences with its 99% t interval; holds = the interval leaves out zero", "room": load}
(OUT / "results.json").write_text(json.dumps({**head, "comparisons": rows}, indent=1) + "\n")
with (OUT / "results.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, rows[0], lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
lines = [f"{head['machine']}, {head['cpu']}, {head['date']}", ""]
for logs in ("off", "on"):
    for earlier, later in plan.PAIRS:
        lines += [f"### {later} against {earlier}, request logs {logs}", ""]
        moved = next(h["percent"] for h in halves if h["logs"] == logs)
        if later == plan.NEWEST and abs(moved) >= plan.HALF_MOVES:
            lines += [f"With request logs {logs}, {later} missed one of the room checks set before the run: half of the load's CPUs changed its requests "
                      f"a second by {moved:+.1f}%, and the limit is {plan.HALF_MOVES}%. [What that means]({ROOM_CHECK}).", ""]
        lines += [f"| | {earlier} | {later} | Difference (99%) | |", "| --- | ---: | ---: | ---: | --- |"]
        for x in rows:
            if (x["logs"], x["earlier"], x["later"]) == (logs, earlier, later) and x["test"] != "room":
                digits = 2 if x["unit"] == "ms" else 0
                shown = (f"{x['difference']:+.2f} ms ({x['low99']:+.2f} to {x['high99']:+.2f})" if x["unit"] == "ms"
                         else f"{x['percent']:+.1f}% ({x['percent_low99']:+.1f} to {x['percent_high99']:+.1f})")
                lines.append(f"| {x['measure']} ({x['unit']}) | {x['earlier_mean']:,.{digits}f} | {x['later_mean']:,.{digits}f} | {shown} | {'holds' if x['holds'] else 'not shown'} |")
        lines.append("")
(OUT / "results.md").write_text("\n".join(lines))
print("\n" + "\n".join(lines))
print(len(rows), "comparisons,", sum(x["holds"] for x in rows), "hold")

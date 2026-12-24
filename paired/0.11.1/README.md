# Kaeso 0.11.1 against 0.10.7 and 0.8.0 over 20 paired rounds

**0.11.1 shows no difference from 0.10.7** in requests a second, CPU a request or added time. With request logs on, it used 19% less memory at its peak (−35.2 to −3.5). The gain over 0.8.0 came with 0.10.7, and 0.11.1 kept it: 65% more requests a second with request logs off, 50% more with them on.

The three published gateway images, each with request logs off and on, ran on one machine on 24 December 2026. Every measurement had a fresh gateway and fresh databases, right after a direct run of the same shape, and every round went through the six configurations in a new shuffled order. No request failed. The load is BerriAI's [ai-gateway-bench](https://github.com/BerriAI/ai-gateway-bench), as in the runs on [kaeso.app](https://kaeso.app/benchmarks).

In one round, 0.11.1 with request logs on ended right after its start and was started again before it was measured: "cannot listen on 0.0.0.0:9100: Address already in use" ([its log](results/evidence/start-failed-1-gw.log)). One of the test's own connections held the gateway's metrics port, which `setup.sh` hadn't reserved. That can't happen in a normal install, whose gateway has a network of its own.

## 0.11.1 against 0.10.7

Each value is the mean of 20 rounds. The brackets hold the 99% interval of the difference; where it includes zero, the run shows no difference.

| Request logs off | 0.10.7 | 0.11.1 | Difference |
| --- | ---: | ---: | ---: |
| Requests a second, 64 clients | 7,733 | 7,641 | −1.2% (−9.7 to +7.3), includes zero |
| CPU a request, 64 clients | 260 µs | 263 µs | +1.3% (−6.6 to +9.3), includes zero |
| Peak memory, 64 clients | 129 MB | 139 MB | +8.4% (−3.5 to +20.2), includes zero |
| Added time at the median, 1 client | 1.04 ms | 1.07 ms | +0.03 ms (−0.06 to +0.12), includes zero |

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

| Request logs on | 0.10.7 | 0.11.1 | Difference |
| --- | ---: | ---: | ---: |
| Requests a second, 64 clients | 6,356 | 6,268 | −1.4% (−8.6 to +5.9), includes zero |
| CPU a request, 64 clients | 314 µs | 320 µs | +1.7% (−4.9 to +8.4), includes zero |
| Peak memory, 64 clients | 280 MB | 226 MB | −19.4% (−35.2 to −3.5) |
| Added time at the median, 1 client | 1.04 ms | 1.03 ms | −0.01 ms (−0.09 to +0.07), includes zero |

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

"No difference shown" isn't "the same": a change of a few percent in requests a second or CPU would fit inside these intervals.

## 0.11.1 against 0.8.0

| Request logs off | 0.8.0 | 0.11.1 | Difference |
| --- | ---: | ---: | ---: |
| Requests a second, 64 clients | 4,619 | 7,641 | +65.4% (+54.0 to +76.9) |
| CPU a request, 64 clients | 433 µs | 263 µs | −39.3% (−44.0 to −34.6) |
| Peak memory, 64 clients | 142 MB | 139 MB | −2.0% (−11.2 to +7.3), includes zero |
| Added time at the median, 1 client | 1.52 ms | 1.07 ms | −0.45 ms (−0.58 to −0.33) |

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

| Request logs on | 0.8.0 | 0.11.1 | Difference |
| --- | ---: | ---: | ---: |
| Requests a second, 64 clients | 4,188 | 6,268 | +49.7% (+38.0 to +61.3) |
| CPU a request, 64 clients | 479 µs | 320 µs | −33.3% (−40.1 to −26.4) |
| Peak memory, 64 clients | 201 MB | 226 MB | +12.4% (−4.0 to +28.9), includes zero |
| Added time at the median, 1 client | 1.45 ms | 1.03 ms | −0.42 ms (−0.52 to −0.31) |

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

**Memory with request logs on:** 0.10.7 used 39% more at its peak than 0.8.0 (201 to 280 MB; +15.9 to +62.9). 0.11.1 doesn't show that any more. With request logs off it was the other way round: 0.10.7 used 9.5% less than 0.8.0, and 0.11.1 doesn't show that either.

All 60 comparisons are in [results.md](results/results.md), those of 0.10.7 against 0.8.0 too.

## The machine

A DigitalOcean Basic droplet with Premium AMD CPUs (`s-8vcpu-16gb-amd`): 8 **shared** vCPUs and 16 GB in New York (`nyc1`). Shared means that the host can take CPU time away: at most 3.5% from any part in any run at full load. Every comparison is paired within a round and the order is shuffled, so that favours no version.

`siblings.py` found no two of the eight CPUs sharing a core. The gateway, the mock provider and the load probe had two each, the databases and the scripts the other two. The [run of 0.10.7](../0.10.7/README.md) had the same layout on the same kind of machine, but another machine on another day, so its numbers don't compare with these either. Nor do those of the [releases' table](../../README.md), which come from another benchmark.

## The room check

`paired_plan.py` was written before the run and sets three conditions under which the load leaves the gateway enough room. **All three are met:**

1. No part of the load uses more than half of its CPUs: the most was 46% in the 20 rounds at full load, and 47% in the room check's own rounds with all of the load's CPUs.
2. The direct runs answer on average at least three times as many requests a second as the gateway: 3.4 times and more.
3. Half of the load's CPUs change 0.11.1's requests a second by less than 5%:

| 0.11.1 with half of the load's CPUs, 8 rounds | Change (99% interval) | Limit of 5% |
| --- | ---: | --- |
| Request logs off | −2.7% (−23.2 to +17.7) | within |
| Request logs on | +1.3% (−13.7 to +16.4) | within |

Eight rounds give wide intervals. The third condition is about the mean, as planned; it doesn't rule out a larger effect. The gateway used at least 98% of its CPUs on average in every configuration.

## The files

- `paired_plan.py`: what is measured, the comparisons, the seeds and the limits.
- `setup.sh`, `siblings.py`, `record-host.sh`, `run.py`, `paired.py`, `drive.sh`, `cfg/`: the scripts, from a fresh machine to the results.
- `analyse.py`: every comparison from the raw results. A difference "holds" when its 99% t interval leaves out zero.
- `results/results.md`, `results.csv`, `results.json`: all comparisons.
- `results/raw/`: every measurement, the machine and the images by digest. `results/evidence/`: what the scripts printed, and the log of the start that failed.
- `sha256sums.txt`: the checksum of every file here.

Four scripts differ from the ones that ran, and no number changes: `setup.sh` also reserves port 9100, `drive.sh` and `record-host.sh` take the machine's size from `SIZE` instead of naming this one, and `analyse.py` writes beside every table that the numbers compare only with each other.

## Run it again

The analysis needs nothing but Python:

```bash
python3 analyse.py results/raw /tmp/analysis
```

The run needs a fresh Ubuntu 24.04 machine with 8 or 16 CPUs that you can throw away, since `setup.sh` changes its settings. Copy this folder to `/root/kaeso-paired-bench` and run as root, with the machine's size as its provider names it:

```bash
SIZE=s-8vcpu-16gb-amd bash /root/kaeso-paired-bench/drive.sh
```

It takes about five hours and leaves everything in `/root/results.tar.gz`.

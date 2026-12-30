# Kaeso 0.12.2 against 0.10.7 and 0.8.0 over 20 paired rounds

**0.12.2 shows no difference from 0.10.7** in requests a second, CPU a request or added time. With request logs on, it used 24% less memory at its peak (−34.7 to −12.8). The gain over 0.8.0 came with 0.10.7, and 0.12.2 kept it: 68% more requests a second with request logs off, 51% more with them on.

The three published gateway images, each with request logs off and on, ran on one machine on 30 December 2026. Every measurement had a fresh gateway and fresh databases, right after a direct run of the same shape, and every round went through the six configurations in a new shuffled order. No request failed. The load is BerriAI's [ai-gateway-bench](https://github.com/BerriAI/ai-gateway-bench), as in the [comparison with other gateways](../../gateways/0.12.2/README.md) of the same day, on another machine.

## 0.12.2 against 0.10.7

Each value is the mean of 20 rounds. The brackets hold the 99% interval of the difference; where it includes zero, the run shows no difference.

| Request logs off | 0.10.7 | 0.12.2 | Difference |
| --- | ---: | ---: | ---: |
| Requests a second, 64 clients | 7,203 | 7,323 | +1.7% (−7.8 to +11.2), includes zero |
| CPU a request, 64 clients | 279 µs | 274 µs | −1.9% (−11.1 to +7.3), includes zero |
| Peak memory, 64 clients | 129 MB | 133 MB | +3.8% (−11.7 to +19.2), includes zero |
| Added time at the median, 1 client | 1.02 ms | 1.03 ms | +0.01 ms (−0.06 to +0.09), includes zero |

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

| Request logs on | 0.10.7 | 0.12.2 | Difference |
| --- | ---: | ---: | ---: |
| Requests a second, 64 clients | 6,044 | 5,900 | −2.4% (−9.9 to +5.1), includes zero |
| CPU a request, 64 clients | 331 µs | 339 µs | +2.4% (−5.2 to +10.0), includes zero |
| Peak memory, 64 clients | 285 MB | 217 MB | −23.7% (−34.7 to −12.8) |
| Added time at the median, 1 client | 1.00 ms | 0.95 ms | −0.05 ms (−0.11 to +0.02), includes zero |

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

"No difference shown" isn't "the same": a change of a few percent in requests a second or CPU would fit inside these intervals.

## 0.12.2 against 0.8.0

| Request logs off | 0.8.0 | 0.12.2 | Difference |
| --- | ---: | ---: | ---: |
| Requests a second, 64 clients | 4,357 | 7,323 | +68.1% (+57.5 to +78.6) |
| CPU a request, 64 clients | 458 µs | 274 µs | −40.2% (−44.0 to −36.3) |
| Peak memory, 64 clients | 147 MB | 133 MB | −9.4% (−21.0 to +2.1), includes zero |
| Added time at the median, 1 client | 1.42 ms | 1.03 ms | −0.39 ms (−0.48 to −0.30) |

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

| Request logs on | 0.8.0 | 0.12.2 | Difference |
| --- | ---: | ---: | ---: |
| Requests a second, 64 clients | 3,896 | 5,900 | +51.4% (+42.9 to +60.0) |
| CPU a request, 64 clients | 515 µs | 339 µs | −34.1% (−39.5 to −28.8) |
| Peak memory, 64 clients | 207 MB | 217 MB | +5.0% (−6.8 to +16.8), includes zero |
| Added time at the median, 1 client | 1.39 ms | 0.95 ms | −0.44 ms (−0.53 to −0.36) |

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

**Memory with request logs on:** 0.10.7 used 38% more at its peak than 0.8.0 (207 to 285 MB; +25.0 to +50.2). 0.12.2 doesn't show that any more. With request logs off it was the other way round: 0.10.7 used 12.7% less than 0.8.0, and 0.12.2 doesn't show that either.

All 60 comparisons are in [results.md](results/results.md), those of 0.10.7 against 0.8.0 too.

## The machine

A DigitalOcean Basic droplet with Premium AMD CPUs (`s-8vcpu-16gb-amd`): 8 **shared** vCPUs and 16 GB in New York (`nyc1`). Shared means that the host can take CPU time away: at most 4.9% from any part in any run at full load. Every comparison is paired within a round and the order is shuffled, so that favours no version.

The gateway, the mock provider and the load probe had two CPUs each, the databases and the scripts the other two. The [run of 0.11.1](../0.11.1/README.md) had the same layout on the same kind of machine, but another machine on another day, so its numbers don't compare with these either. Nor do those of the [releases' table](../../README.md), which come from another benchmark.

## The room check

`paired_plan.py` was written before the run and sets three conditions under which the load leaves the gateway enough room. **All three are met:**

1. No part of the load uses more than half of its CPUs: the most was 48% in the 20 rounds at full load, and 46% in the room check's own rounds with all of the load's CPUs.
2. The direct runs answer on average at least three times as many requests a second as the gateway: 3.3 times and more.
3. Half of the load's CPUs change 0.12.2's requests a second by less than 5%:

| 0.12.2 with half of the load's CPUs | Change (99% interval) | Limit of 5% |
| --- | ---: | --- |
| Request logs off | +4.0% (−9.0 to +17.0) | within |
| Request logs on | −4.2% (−12.6 to +4.1) | within |

Eight rounds give wide intervals. The third condition is about the mean, as planned; it doesn't rule out a larger effect. The gateway used at least 98% of its CPUs on average in every configuration.

## The files

- `paired_plan.py`: what is measured, the comparisons, the seeds and the limits.
- `setup.sh`, `siblings.py`, `record-host.sh`, `run.py`, `paired.py`, `drive.sh`, `cfg/`: the scripts, from a fresh machine to the results.
- `analyse.py`: every comparison from the raw results. A difference "holds" when its 99% t interval leaves out zero.
- `results/results.md`, `results.csv`, `results.json`: all comparisons.
- `results/raw/`: every measurement, the machine and the images by digest. `results/evidence/`: what the scripts printed.
- `sha256sums.txt`: the checksum of every file here.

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

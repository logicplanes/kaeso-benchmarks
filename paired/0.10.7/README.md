# Kaeso 0.10.7 against 0.10.6 and 0.8.0 over 20 paired rounds

The three published gateway images, each with request logs off and on, on one machine on 23 December 2026. Every measurement had a fresh gateway and fresh databases, right after a direct run of the same shape, and every round went through the six configurations in a new shuffled order. No request failed. One gateway didn't start at first, because its port was taken, and was started again before it was measured. The load is BerriAI's [ai-gateway-bench](https://github.com/BerriAI/ai-gateway-bench), as in the runs on [kaeso.app](https://kaeso.app/benchmarks).

## Results

0.10.7 against 0.10.6, the mean of 20 rounds. The brackets hold the 99% interval of the difference.

| Request logs off | 0.10.6 | 0.10.7 | Difference |
| --- | ---: | ---: | ---: |
| Requests a second, 64 clients | 5,004 | 7,957 | +59.0% (+48.3 to +69.7) |
| CPU a request, 64 clients | 401 µs | 252 µs | −37.2% (−43.0 to −31.3) |
| Peak memory, 64 clients | 154 MB | 132 MB | −14.1% (−25.4 to −2.9) |
| Added time at the median, 1 client | 1.34 ms | 0.92 ms | −0.42 ms (−0.49 to −0.35) |

| Request logs on | 0.10.6 | 0.10.7 | Difference |
| --- | ---: | ---: | ---: |
| Requests a second, 64 clients | 4,187 | 6,904 | +64.9% (+53.0 to +76.8) |
| CPU a request, 64 clients | 477 µs | 291 µs | −39.0% (−43.9 to −34.1) |
| Peak memory, 64 clients | 245 MB | 300 MB | +22.5% (+5.1 to +39.9) |
| Added time at the median, 1 client | 1.27 ms | 0.92 ms | −0.35 ms (−0.40 to −0.30) |

**With request logs on, 0.10.7 missed one of the room checks set before the run:** with half of the load's CPUs it served 6.7% fewer requests a second, and the limit was 5%. [The room check](#the-room-check) says what that means.

Memory went both ways: down with request logs off, up with them on.

0.10.6 against 0.8.0 shows no difference but one: 12% more peak memory with request logs off. The [paired test of 22 December](https://kaeso.app/benchmarks/releases#paired), on another machine, had found 0.10.6 slower than 0.8.0 at full load. Here it served 5.4% fewer requests a second with request logs on, but the interval just reaches zero (−10.8 to +0.0), and with them off there was no sign of it (−3.9 to +10.0).

All 60 comparisons are in [results.md](results/results.md).

## What it can be compared with

Only with itself. In the runs published before, the load probe, the mock provider and the databases shared two CPUs. Here the probe and the provider had two each to themselves, and the databases shared two with the scripts. So a step from an earlier run's number to one of these isn't a change in Kaeso. The [releases' table](../../README.md) comes from another benchmark and can't be compared either.

## The machine

A DigitalOcean Basic droplet with Premium AMD CPUs (`s-8vcpu-16gb-amd`): 8 **shared** vCPUs and 16 GB in New York (`nyc1`). Shared means that the host can take CPU time away: at most 3.2% from any part in any run at full load. Every comparison is paired within a round and the order is shuffled, so that favours no version.

`siblings.py` found no two of the eight CPUs sharing a core. The gateway, the mock provider and the load probe had two each, the databases and the scripts the other two.

The run itself recorded "c-8, 8 dedicated vCPUs", because a script guessed the size from the number of CPUs. That was wrong. `results/raw/host.txt` and `results/evidence/host.txt` are corrected; `results.tar.gz` is the run's own archive, unchanged.

## The room check

`paired_plan.py` was written before the run and sets three conditions under which the load leaves the gateway enough room:

1. No part of the load uses more than half of its CPUs. **Met:** the most was 46% in the 20 rounds at full load, and 47% in the room check's own rounds with all of the load's CPUs.
2. The direct runs answer on average at least three times as many requests a second as the gateway. **Met:** 3.3 times and more.
3. Half of the load's CPUs change 0.10.7's requests a second by less than 5%. **Met with request logs off, missed with them on:**

| 0.10.7 with half of the load's CPUs, 8 rounds | Change (99% interval) | Limit of 5% |
| --- | ---: | --- |
| Request logs off | −1.7% (−16.3 to +13.0) | within |
| Request logs on | −6.7% (−18.0 to +4.5) | over |

So the check as planned is not passed, and the limit stays as it was. Eight rounds are too few to settle it: both intervals include zero, and both reach past 5%. The run neither shows nor rules out that the load held 0.10.7 back a little with request logs on. The gateway used 99% of its CPUs on average in every configuration. If the load held anything back, it was the fastest version most, and the real gain would be larger, not smaller.

`results/evidence/room.txt` ends with `ROOM_OK` all the same: on the machine the script looks only at the first two conditions. `analyse.py` checks all three.

## The files

- `paired_plan.py`: what is measured, the comparisons, the seeds and the limits.
- `setup.sh`, `siblings.py`, `record-host.sh`, `run.py`, `paired.py`, `drive.sh`, `cfg/`: the scripts, from a fresh machine to the results.
- `analyse.py`: every comparison from the raw results. A difference "holds" when its 99% t interval leaves out zero.
- `results/results.md`, `results.csv`, `results.json`: all comparisons.
- `results/raw/`: every measurement, the machine and the images by digest. `results/evidence/`: what the scripts printed.
- `results/results.tar.gz`: the run's own archive, with every probe's output and each gateway's log.

Three scripts differ from the ones that ran, which are in the archive: `drive.sh` and `record-host.sh` no longer guess the machine's size, and `analyse.py` writes the missed room check beside the numbers it belongs to. No number changes.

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

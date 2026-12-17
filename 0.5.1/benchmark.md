## Kaeso 0.5.1 against 0.5.0

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.5.1 is worse than every run of 0.5.0.

| | |
| --- | --- |
| Builds | 0.5.1 at `73ba04a11cbf`, 0.5.0 at `593fb1366e72`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.5.0 | 0.5.1 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,190 | 4,319 | +3.1 % |  |
| Baseline | Overhead p50 | 87 µs | 86 µs | −1.1 % |  |
| Baseline | Overhead p99 | 1.03 ms | 973 µs | −5.5 % |  |
| 100 streams | Overhead p50 | 95 µs | 96 µs | +1.1 % |  |
| 100 streams | Added time to first byte p50 | 10.5 ms | 10.4 ms | −0.8 % |  |
| 100 streams | Added time to first byte p99 | 20.0 ms | 21.5 ms | +7.4 % |  |
| 100 streams | Memory per open stream | 74.8 KiB | 75.8 KiB | +1.4 % |  |
| 100 streams | Peak memory | 76.0 MiB | 76.5 MiB | +0.6 % |  |
| 1,000 streams | Overhead p50 | 100 µs | 100 µs | ±0.0 % |  |
| 1,000 streams | Added time to first byte p50 | 6.14 ms | 5.04 ms | −17.9 % |  |
| 1,000 streams | Added time to first byte p99 | 53.2 ms | 42.3 ms | −20.5 % |  |
| 1,000 streams | Memory per open stream | 84.7 KiB | 84.6 KiB | −0.2 % |  |
| 1,000 streams | Peak memory | 156.6 MiB | 155.7 MiB | −0.6 % |  |
| 5,000 streams | Overhead p50 | 104 µs | 104 µs | ±0.0 % |  |
| 5,000 streams | Added time to first byte p50 | 85.6 ms | 94.9 ms | +10.8 % |  |
| 5,000 streams | Added time to first byte p99 | 3550 ms | 4004 ms | +12.8 % |  |
| 5,000 streams | Memory per open stream | 90.3 KiB | 91.2 KiB | +1.0 % |  |
| 5,000 streams | Peak memory | 422.7 MiB | 405.6 MiB | −4.0 % |  |
| Cancellation | Disconnect to upstream closed p50 | 681 µs | 753 µs | +10.6 % |  |
| Cancellation | Disconnect to upstream closed p99 | 3.76 ms | 3.19 ms | −15.1 % |  |
| Slow clients | Growth per stream | 424.9 KiB | 435.2 KiB | +2.4 % |  |
| Slow clients | Overhead p50 | 100 µs | 100 µs | ±0.0 % |  |
| Mixed | Requests/s | 1,339 | 1,334 | −0.4 % |  |
| Mixed | Overhead p99 | 1.40 ms | 1.83 ms | +30.2 % |  |

No regression past 10 %.

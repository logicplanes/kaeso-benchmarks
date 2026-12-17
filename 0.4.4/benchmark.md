## Kaeso 0.4.4 against 0.4.3

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.4.4 is worse than every run of 0.4.3.

| | |
| --- | --- |
| Builds | 0.4.4 at `a6f5ded2d674`, 0.4.3 at `5083067f3b0c`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.4.3 | 0.4.4 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 3,637 | 3,582 | −1.5 % |  |
| Baseline | Overhead p50 | 98 µs | 97 µs | −1.0 % |  |
| Baseline | Overhead p99 | 1.29 ms | 1.29 ms | −0.6 % |  |
| 100 streams | Overhead p50 | 110 µs | 110 µs | ±0.0 % |  |
| 100 streams | Added time to first byte p50 | 11.0 ms | 11.2 ms | +1.9 % |  |
| 100 streams | Added time to first byte p99 | 26.9 ms | 24.5 ms | −9.0 % |  |
| 100 streams | Memory per open stream | 72.8 KiB | 73.0 KiB | +0.4 % |  |
| 100 streams | Peak memory | 62.1 MiB | 62.0 MiB | −0.1 % |  |
| 1,000 streams | Overhead p50 | 114 µs | 114 µs | ±0.0 % |  |
| 1,000 streams | Added time to first byte p50 | 6.96 ms | 9.81 ms | +40.9 % |  |
| 1,000 streams | Added time to first byte p99 | 60.2 ms | 60.3 ms | +0.2 % |  |
| 1,000 streams | Memory per open stream | 87.7 KiB | 87.9 KiB | +0.2 % |  |
| 1,000 streams | Peak memory | 145.6 MiB | 145.7 MiB | +0.0 % |  |
| 5,000 streams | Overhead p50 | 119 µs | 117 µs | −1.7 % |  |
| 5,000 streams | Added time to first byte p50 | 108 ms | 112 ms | +4.0 % |  |
| 5,000 streams | Added time to first byte p99 | 4606 ms | 3708 ms | −19.5 % |  |
| 5,000 streams | Memory per open stream | 92.3 KiB | 91.1 KiB | −1.3 % |  |
| 5,000 streams | Peak memory | 390.9 MiB | 400.4 MiB | +2.4 % |  |
| Cancellation | Disconnect to upstream closed p50 | 965 µs | 975 µs | +1.0 % |  |
| Cancellation | Disconnect to upstream closed p99 | 7.72 ms | 5.63 ms | −27.1 % |  |
| Slow clients | Growth per stream | 383.3 KiB | 385.4 KiB | +0.5 % |  |
| Slow clients | Overhead p50 | 111 µs | 110 µs | −0.9 % |  |
| Mixed | Requests/s | 1,020 | 1,050 | +3.0 % |  |
| Mixed | Overhead p99 | 1.59 ms | 1.62 ms | +1.4 % |  |

No regression past 10 %.

Runs with problems:

- 0.4.4, round 3: failed the check every stream completed in streams-5000

## Kaeso 0.5.4 against 0.5.3

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.5.4 is worse than every run of 0.5.3.

| | |
| --- | --- |
| Builds | 0.5.4 at `ebb252bca118`, 0.5.3 at `b141b13355b2`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.5.3 | 0.5.4 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 3,898 | 3,902 | +0.1 % |  |
| Baseline | Overhead p50 | 94 µs | 93 µs | −1.1 % |  |
| Baseline | Overhead p99 | 989 µs | 1.08 ms | +8.8 % |  |
| 100 streams | Overhead p50 | 104 µs | 106 µs | +1.9 % |  |
| 100 streams | Added time to first byte p50 | 9.30 ms | 11.4 ms | +22.8 % |  |
| 100 streams | Added time to first byte p99 | 22.5 ms | 27.5 ms | +22.3 % |  |
| 100 streams | Memory per open stream | 76.5 KiB | 77.9 KiB | +1.9 % |  |
| 100 streams | Peak memory | 74.5 MiB | 76.3 MiB | +2.4 % |  |
| 1,000 streams | Overhead p50 | 112 µs | 116 µs | +3.6 % |  |
| 1,000 streams | Added time to first byte p50 | 5.79 ms | 6.49 ms | +12.2 % | regression |
| 1,000 streams | Added time to first byte p99 | 53.5 ms | 58.5 ms | +9.3 % |  |
| 1,000 streams | Memory per open stream | 84.6 KiB | 84.9 KiB | +0.3 % |  |
| 1,000 streams | Peak memory | 156.1 MiB | 155.8 MiB | −0.2 % |  |
| 5,000 streams | Overhead p50 | 118 µs | 114 µs | −3.4 % |  |
| 5,000 streams | Added time to first byte p50 | 92.7 ms | 110 ms | +18.5 % |  |
| 5,000 streams | Added time to first byte p99 | 4235 ms | 3085 ms | −27.2 % |  |
| 5,000 streams | Memory per open stream | 91.3 KiB | 91.2 KiB | −0.1 % |  |
| 5,000 streams | Peak memory | 407.5 MiB | 407.7 MiB | +0.1 % |  |
| Cancellation | Disconnect to upstream closed p50 | 985 µs | 905 µs | −8.2 % |  |
| Cancellation | Disconnect to upstream closed p99 | 5.65 ms | 5.80 ms | +2.8 % |  |
| Slow clients | Growth per stream | 407.2 KiB | 408.2 KiB | +0.2 % |  |
| Slow clients | Overhead p50 | 115 µs | 112 µs | −2.6 % |  |
| Mixed | Requests/s | 1,108 | 1,112 | +0.4 % |  |
| Mixed | Overhead p99 | 1.71 ms | 1.85 ms | +8.2 % |  |

**1 regressions past 10 %:** 1,000 streams: Added time to first byte p50.

## Kaeso 0.4.6 against 0.4.5

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.4.6 is worse than every run of 0.4.5.

| | |
| --- | --- |
| Builds | 0.4.6 at `064b22f46f3c`, 0.4.5 at `81528d9e5553`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.4.5 | 0.4.6 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 3,735 | 3,713 | −0.6 % |  |
| Baseline | Overhead p50 | 98 µs | 93 µs | −5.1 % |  |
| Baseline | Overhead p99 | 1.22 ms | 1.27 ms | +3.9 % |  |
| 100 streams | Overhead p50 | 110 µs | 104 µs | −5.5 % |  |
| 100 streams | Added time to first byte p50 | 9.72 ms | 11.4 ms | +17.3 % | regression |
| 100 streams | Added time to first byte p99 | 25.3 ms | 26.0 ms | +2.7 % |  |
| 100 streams | Memory per open stream | 77.0 KiB | 73.0 KiB | −5.1 % |  |
| 100 streams | Peak memory | 62.3 MiB | 62.5 MiB | +0.3 % |  |
| 1,000 streams | Overhead p50 | 113 µs | 107 µs | −5.3 % |  |
| 1,000 streams | Added time to first byte p50 | 7.30 ms | 10.9 ms | +49.8 % |  |
| 1,000 streams | Added time to first byte p99 | 64.0 ms | 61.7 ms | −3.5 % |  |
| 1,000 streams | Memory per open stream | 88.1 KiB | 88.0 KiB | −0.1 % |  |
| 1,000 streams | Peak memory | 145.9 MiB | 145.5 MiB | −0.3 % |  |
| 5,000 streams | Overhead p50 | 118 µs | 114 µs | −3.4 % |  |
| 5,000 streams | Added time to first byte p50 | 106 ms | 108 ms | +1.7 % |  |
| 5,000 streams | Added time to first byte p99 | 4455 ms | 4335 ms | −2.7 % |  |
| 5,000 streams | Memory per open stream | 92.0 KiB | 92.0 KiB | +0.0 % |  |
| 5,000 streams | Peak memory | 397.3 MiB | 380.7 MiB | −4.2 % |  |
| Cancellation | Disconnect to upstream closed p50 | 862 µs | 965 µs | +11.9 % |  |
| Cancellation | Disconnect to upstream closed p99 | 5.18 ms | 6.35 ms | +22.7 % |  |
| Slow clients | Growth per stream | 392.6 KiB | 385.9 KiB | −1.7 % |  |
| Slow clients | Overhead p50 | 113 µs | 106 µs | −6.2 % |  |
| Mixed | Requests/s | 1,045 | 1,077 | +3.1 % |  |
| Mixed | Overhead p99 | 1.71 ms | 1.49 ms | −12.9 % |  |

**1 regressions past 10 %:** 100 streams: Added time to first byte p50.

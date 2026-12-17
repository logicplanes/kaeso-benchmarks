## Kaeso 0.5.6 against 0.5.5

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.5.6 is worse than every run of 0.5.5.

| | |
| --- | --- |
| Builds | 0.5.6 at `4e1f7cd0ca14`, 0.5.5 at `7863ecc7b83b`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.5.5 | 0.5.6 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 3,851 | 4,093 | +6.3 % |  |
| Baseline | Overhead p50 | 94 µs | 93 µs | −1.1 % |  |
| Baseline | Overhead p99 | 1.01 ms | 1.06 ms | +5.1 % |  |
| 100 streams | Overhead p50 | 102 µs | 102 µs | ±0.0 % |  |
| 100 streams | Added time to first byte p50 | 13.0 ms | 9.78 ms | −24.6 % |  |
| 100 streams | Added time to first byte p99 | 23.5 ms | 20.7 ms | −12.0 % |  |
| 100 streams | Memory per open stream | 74.3 KiB | 76.7 KiB | +3.2 % |  |
| 100 streams | Peak memory | 76.2 MiB | 76.7 MiB | +0.7 % |  |
| 1,000 streams | Overhead p50 | 111 µs | 107 µs | −3.6 % |  |
| 1,000 streams | Added time to first byte p50 | 10.0 ms | 21.2 ms | +110.7 % | regression |
| 1,000 streams | Added time to first byte p99 | 51.9 ms | 68.9 ms | +32.8 % |  |
| 1,000 streams | Memory per open stream | 85.1 KiB | 84.4 KiB | −0.8 % |  |
| 1,000 streams | Peak memory | 156.8 MiB | 157.7 MiB | +0.6 % |  |
| 5,000 streams | Overhead p50 | 113 µs | 111 µs | −1.8 % |  |
| 5,000 streams | Added time to first byte p50 | 102 ms | 75.9 ms | −25.6 % |  |
| 5,000 streams | Added time to first byte p99 | 4611 ms | 524 ms | −88.6 % |  |
| 5,000 streams | Memory per open stream | 90.8 KiB | 90.9 KiB | +0.1 % |  |
| 5,000 streams | Peak memory | 389.3 MiB | 505.9 MiB | +29.9 % | regression |
| Cancellation | Disconnect to upstream closed p50 | 843 µs | 771 µs | −8.6 % |  |
| Cancellation | Disconnect to upstream closed p99 | 3.74 ms | 4.04 ms | +8.1 % |  |
| Slow clients | Growth per stream | 391.3 KiB | 405.1 KiB | +3.5 % |  |
| Slow clients | Overhead p50 | 108 µs | 111 µs | +2.8 % |  |
| Mixed | Requests/s | 1,120 | 1,393 | +24.4 % |  |
| Mixed | Overhead p99 | 1.65 ms | 1.49 ms | −9.8 % |  |

**2 regressions past 10 %:** 1,000 streams: Added time to first byte p50; 5,000 streams: Peak memory.

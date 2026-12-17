## Kaeso 0.5.5 against 0.5.4

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.5.5 is worse than every run of 0.5.4.

| | |
| --- | --- |
| Builds | 0.5.5 at `7863ecc7b83b`, 0.5.4 at `ebb252bca118`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.5.4 | 0.5.5 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 3,870 | 3,845 | −0.6 % |  |
| Baseline | Overhead p50 | 93 µs | 93 µs | ±0.0 % |  |
| Baseline | Overhead p99 | 1.03 ms | 1.06 ms | +3.0 % |  |
| 100 streams | Overhead p50 | 106 µs | 102 µs | −3.8 % |  |
| 100 streams | Added time to first byte p50 | 10.8 ms | 10.6 ms | −2.2 % |  |
| 100 streams | Added time to first byte p99 | 22.8 ms | 25.6 ms | +12.1 % |  |
| 100 streams | Memory per open stream | 76.0 KiB | 76.6 KiB | +0.8 % |  |
| 100 streams | Peak memory | 76.2 MiB | 76.7 MiB | +0.7 % |  |
| 1,000 streams | Overhead p50 | 114 µs | 112 µs | −1.8 % |  |
| 1,000 streams | Added time to first byte p50 | 6.88 ms | 6.84 ms | −0.5 % |  |
| 1,000 streams | Added time to first byte p99 | 53.0 ms | 49.2 ms | −7.2 % |  |
| 1,000 streams | Memory per open stream | 85.0 KiB | 84.3 KiB | −0.9 % |  |
| 1,000 streams | Peak memory | 156.2 MiB | 155.6 MiB | −0.4 % |  |
| 5,000 streams | Overhead p50 | 117 µs | 116 µs | −0.9 % |  |
| 5,000 streams | Added time to first byte p50 | 94.4 ms | 98.0 ms | +3.8 % |  |
| 5,000 streams | Added time to first byte p99 | 4000 ms | 4081 ms | +2.0 % |  |
| 5,000 streams | Memory per open stream | 90.4 KiB | 91.0 KiB | +0.7 % |  |
| 5,000 streams | Peak memory | 413.4 MiB | 418.6 MiB | +1.3 % |  |
| Cancellation | Disconnect to upstream closed p50 | 1.04 ms | 887 µs | −14.5 % |  |
| Cancellation | Disconnect to upstream closed p99 | 5.83 ms | 4.51 ms | −22.6 % |  |
| Slow clients | Growth per stream | 426.8 KiB | 411.9 KiB | −3.5 % |  |
| Slow clients | Overhead p50 | 111 µs | 110 µs | −0.9 % |  |
| Mixed | Requests/s | 1,081 | 1,096 | +1.4 % |  |
| Mixed | Overhead p99 | 1.57 ms | 1.84 ms | +17.2 % |  |

No regression past 10 %.

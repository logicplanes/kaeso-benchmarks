## Kaeso 0.5.3 against 0.5.2

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.5.3 is worse than every run of 0.5.2.

| | |
| --- | --- |
| Builds | 0.5.3 at `b141b13355b2`, 0.5.2 at `bb402fed8e91`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.5.2 | 0.5.3 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,283 | 4,300 | +0.4 % |  |
| Baseline | Overhead p50 | 87 µs | 87 µs | ±0.0 % |  |
| Baseline | Overhead p99 | 919 µs | 978 µs | +6.4 % |  |
| 100 streams | Overhead p50 | 99 µs | 96 µs | −3.0 % |  |
| 100 streams | Added time to first byte p50 | 9.42 ms | 9.78 ms | +3.8 % |  |
| 100 streams | Added time to first byte p99 | 20.8 ms | 26.3 ms | +26.5 % |  |
| 100 streams | Memory per open stream | 74.6 KiB | 78.4 KiB | +5.1 % |  |
| 100 streams | Peak memory | 76.0 MiB | 76.9 MiB | +1.2 % |  |
| 1,000 streams | Overhead p50 | 101 µs | 99 µs | −2.0 % |  |
| 1,000 streams | Added time to first byte p50 | 4.99 ms | 10.8 ms | +115.7 % |  |
| 1,000 streams | Added time to first byte p99 | 44.7 ms | 61.6 ms | +37.8 % |  |
| 1,000 streams | Memory per open stream | 84.4 KiB | 84.4 KiB | −0.0 % |  |
| 1,000 streams | Peak memory | 156.9 MiB | 156.3 MiB | −0.4 % |  |
| 5,000 streams | Overhead p50 | 104 µs | 104 µs | ±0.0 % |  |
| 5,000 streams | Added time to first byte p50 | 80.8 ms | 78.8 ms | −2.4 % |  |
| 5,000 streams | Added time to first byte p99 | 3404 ms | 3328 ms | −2.2 % |  |
| 5,000 streams | Memory per open stream | 91.4 KiB | 90.3 KiB | −1.3 % |  |
| 5,000 streams | Peak memory | 436.1 MiB | 432.0 MiB | −0.9 % |  |
| Cancellation | Disconnect to upstream closed p50 | 747 µs | 749 µs | +0.3 % |  |
| Cancellation | Disconnect to upstream closed p99 | 4.57 ms | 4.28 ms | −6.2 % |  |
| Slow clients | Growth per stream | 429.1 KiB | 418.3 KiB | −2.5 % |  |
| Slow clients | Overhead p50 | 98 µs | 101 µs | +3.1 % |  |
| Mixed | Requests/s | 1,314 | 1,330 | +1.2 % |  |
| Mixed | Overhead p99 | 1.73 ms | 1.61 ms | −6.7 % |  |

No regression past 10 %.

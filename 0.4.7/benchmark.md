## Kaeso 0.4.7 against 0.4.6

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.4.7 is worse than every run of 0.4.6.

| | |
| --- | --- |
| Builds | 0.4.7 at `24262b1b7b92`, 0.4.6 at `064b22f46f3c`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.4.6 | 0.4.7 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,597 | 4,606 | +0.2 % |  |
| Baseline | Overhead p50 | 81 µs | 82 µs | +0.6 % |  |
| Baseline | Overhead p99 | 830 µs | 788 µs | −5.0 % |  |
| 100 streams | Overhead p50 | 92 µs | 94 µs | +2.2 % |  |
| 100 streams | Added time to first byte p50 | 10.4 ms | 9.04 ms | −12.8 % |  |
| 100 streams | Added time to first byte p99 | 27.0 ms | 18.7 ms | −30.8 % |  |
| 100 streams | Memory per open stream | 72.6 KiB | 74.7 KiB | +2.9 % |  |
| 100 streams | Peak memory | 62.5 MiB | 69.3 MiB | +10.8 % | regression |
| 1,000 streams | Overhead p50 | 94 µs | 94 µs | +0.5 % |  |
| 1,000 streams | Added time to first byte p50 | 6.32 ms | 9.21 ms | +45.7 % |  |
| 1,000 streams | Added time to first byte p99 | 47.6 ms | 59.7 ms | +25.4 % | regression |
| 1,000 streams | Memory per open stream | 87.8 KiB | 86.5 KiB | −1.4 % |  |
| 1,000 streams | Peak memory | 145.8 MiB | 151.8 MiB | +4.2 % |  |
| 5,000 streams | Overhead p50 | 96 µs | 97 µs | +1.0 % |  |
| 5,000 streams | Added time to first byte p50 | 77.7 ms | 67.9 ms | −12.6 % |  |
| 5,000 streams | Added time to first byte p99 | 3055 ms | 3188 ms | +4.3 % |  |
| 5,000 streams | Memory per open stream | 91.1 KiB | 90.7 KiB | −0.5 % |  |
| 5,000 streams | Peak memory | 438.4 MiB | 445.6 MiB | +1.6 % |  |
| Cancellation | Disconnect to upstream closed p50 | 718 µs | 706 µs | −1.7 % |  |
| Cancellation | Disconnect to upstream closed p99 | 3.86 ms | 3.70 ms | −4.0 % |  |
| Slow clients | Growth per stream | 389.0 KiB | 380.1 KiB | −2.3 % |  |
| Slow clients | Overhead p50 | 92 µs | 93 µs | +1.1 % |  |
| Mixed | Requests/s | 1,582 | 1,503 | −5.0 % |  |
| Mixed | Overhead p99 | 1.39 ms | 1.32 ms | −5.0 % |  |

**2 regressions past 10 %:** 100 streams: Peak memory; 1,000 streams: Added time to first byte p99.

Runs with problems:

- 0.4.7, round 1 (not counted): exited with 101 and wrote no report

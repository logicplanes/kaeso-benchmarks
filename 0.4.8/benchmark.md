## Kaeso 0.4.8 against 0.4.7

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.4.8 is worse than every run of 0.4.7.

| | |
| --- | --- |
| Builds | 0.4.8 at `83177bba9b07`, 0.4.7 at `24262b1b7b92`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.4.7 | 0.4.8 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,545 | 4,521 | −0.5 % |  |
| Baseline | Overhead p50 | 82 µs | 82 µs | ±0.0 % |  |
| Baseline | Overhead p99 | 838 µs | 843 µs | +0.6 % |  |
| 100 streams | Overhead p50 | 92 µs | 91 µs | −1.1 % |  |
| 100 streams | Added time to first byte p50 | 9.22 ms | 8.31 ms | −9.9 % |  |
| 100 streams | Added time to first byte p99 | 23.8 ms | 21.3 ms | −10.4 % |  |
| 100 streams | Memory per open stream | 76.2 KiB | 76.0 KiB | −0.3 % |  |
| 100 streams | Peak memory | 70.1 MiB | 70.8 MiB | +1.0 % |  |
| 1,000 streams | Overhead p50 | 93 µs | 94 µs | +1.1 % |  |
| 1,000 streams | Added time to first byte p50 | 5.85 ms | 9.69 ms | +65.8 % |  |
| 1,000 streams | Added time to first byte p99 | 42.9 ms | 47.4 ms | +10.7 % |  |
| 1,000 streams | Memory per open stream | 86.1 KiB | 85.6 KiB | −0.6 % |  |
| 1,000 streams | Peak memory | 151.3 MiB | 151.5 MiB | +0.2 % |  |
| 5,000 streams | Overhead p50 | 97 µs | 98 µs | +1.0 % |  |
| 5,000 streams | Added time to first byte p50 | 78.5 ms | 68.9 ms | −12.2 % |  |
| 5,000 streams | Added time to first byte p99 | 2732 ms | 4521 ms | +65.5 % |  |
| 5,000 streams | Memory per open stream | 90.7 KiB | 90.5 KiB | −0.2 % |  |
| 5,000 streams | Peak memory | 445.8 MiB | 422.9 MiB | −5.1 % |  |
| Cancellation | Disconnect to upstream closed p50 | 660 µs | 666 µs | +1.0 % |  |
| Cancellation | Disconnect to upstream closed p99 | 3.79 ms | 3.75 ms | −0.9 % |  |
| Slow clients | Growth per stream | 386.6 KiB | 391.0 KiB | +1.1 % |  |
| Slow clients | Overhead p50 | 95 µs | 92 µs | −3.2 % |  |
| Mixed | Requests/s | 1,412 | 1,462 | +3.6 % |  |
| Mixed | Overhead p99 | 1.33 ms | 1.34 ms | +0.8 % |  |

No regression past 10 %.

## Kaeso 0.5.0 against 0.4.8

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.5.0 is worse than every run of 0.4.8.

| | |
| --- | --- |
| Builds | 0.5.0 at `593fb1366e72`, 0.4.8 at `83177bba9b07`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.4.8 | 0.5.0 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,603 | 4,587 | −0.3 % |  |
| Baseline | Overhead p50 | 82 µs | 85 µs | +3.7 % |  |
| Baseline | Overhead p99 | 923 µs | 939 µs | +1.7 % |  |
| 100 streams | Overhead p50 | 91 µs | 94 µs | +3.3 % |  |
| 100 streams | Added time to first byte p50 | 8.55 ms | 8.48 ms | −0.7 % |  |
| 100 streams | Added time to first byte p99 | 22.2 ms | 22.8 ms | +2.5 % |  |
| 100 streams | Memory per open stream | 77.0 KiB | 78.0 KiB | +1.4 % |  |
| 100 streams | Peak memory | 71.0 MiB | 76.0 MiB | +7.1 % |  |
| 1,000 streams | Overhead p50 | 93 µs | 96 µs | +3.2 % |  |
| 1,000 streams | Added time to first byte p50 | 4.11 ms | 4.33 ms | +5.3 % |  |
| 1,000 streams | Added time to first byte p99 | 47.8 ms | 43.4 ms | −9.3 % |  |
| 1,000 streams | Memory per open stream | 85.9 KiB | 85.0 KiB | −1.0 % |  |
| 1,000 streams | Peak memory | 153.0 MiB | 156.0 MiB | +1.9 % |  |
| 5,000 streams | Overhead p50 | 96 µs | 100 µs | +4.2 % |  |
| 5,000 streams | Added time to first byte p50 | 73.1 ms | 69.3 ms | −5.3 % |  |
| 5,000 streams | Added time to first byte p99 | 2640 ms | 4117 ms | +56.0 % |  |
| 5,000 streams | Memory per open stream | 90.9 KiB | 90.5 KiB | −0.4 % |  |
| 5,000 streams | Peak memory | 459.3 MiB | 434.1 MiB | −5.5 % |  |
| Cancellation | Disconnect to upstream closed p50 | 649 µs | 654 µs | +0.8 % |  |
| Cancellation | Disconnect to upstream closed p99 | 3.04 ms | 4.10 ms | +34.7 % |  |
| Slow clients | Growth per stream | 391.6 KiB | 427.6 KiB | +9.2 % |  |
| Slow clients | Overhead p50 | 93 µs | 95 µs | +2.2 % |  |
| Mixed | Requests/s | 1,525 | 1,527 | +0.2 % |  |
| Mixed | Overhead p99 | 1.28 ms | 1.31 ms | +1.9 % |  |

No regression past 10 %.

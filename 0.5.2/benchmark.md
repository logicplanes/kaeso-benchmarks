## Kaeso 0.5.2 against 0.5.1

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.5.2 is worse than every run of 0.5.1.

| | |
| --- | --- |
| Builds | 0.5.2 at `bb402fed8e91`, 0.5.1 at `73ba04a11cbf`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.5.1 | 0.5.2 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,330 | 4,325 | −0.1 % |  |
| Baseline | Overhead p50 | 87 µs | 88 µs | +1.1 % |  |
| Baseline | Overhead p99 | 965 µs | 952 µs | −1.3 % |  |
| 100 streams | Overhead p50 | 96 µs | 98 µs | +2.1 % |  |
| 100 streams | Added time to first byte p50 | 9.42 ms | 9.40 ms | −0.2 % |  |
| 100 streams | Added time to first byte p99 | 16.2 ms | 23.0 ms | +41.6 % |  |
| 100 streams | Memory per open stream | 77.0 KiB | 77.5 KiB | +0.7 % |  |
| 100 streams | Peak memory | 76.8 MiB | 75.9 MiB | −1.2 % |  |
| 1,000 streams | Overhead p50 | 99 µs | 100 µs | +1.0 % |  |
| 1,000 streams | Added time to first byte p50 | 7.30 ms | 10.3 ms | +41.8 % |  |
| 1,000 streams | Added time to first byte p99 | 52.4 ms | 64.2 ms | +22.3 % |  |
| 1,000 streams | Memory per open stream | 84.0 KiB | 84.6 KiB | +0.7 % |  |
| 1,000 streams | Peak memory | 156.2 MiB | 155.4 MiB | −0.5 % |  |
| 5,000 streams | Overhead p50 | 103 µs | 105 µs | +1.9 % |  |
| 5,000 streams | Added time to first byte p50 | 80.4 ms | 82.5 ms | +2.7 % |  |
| 5,000 streams | Added time to first byte p99 | 3718 ms | 3548 ms | −4.6 % |  |
| 5,000 streams | Memory per open stream | 91.3 KiB | 90.1 KiB | −1.3 % |  |
| 5,000 streams | Peak memory | 424.2 MiB | 414.6 MiB | −2.3 % |  |
| Cancellation | Disconnect to upstream closed p50 | 697 µs | 788 µs | +13.1 % |  |
| Cancellation | Disconnect to upstream closed p99 | 3.26 ms | 3.64 ms | +11.6 % |  |
| Slow clients | Growth per stream | 390.0 KiB | 431.1 KiB | +10.5 % |  |
| Slow clients | Overhead p50 | 99 µs | 98 µs | −1.0 % |  |
| Mixed | Requests/s | 1,313 | 1,349 | +2.7 % |  |
| Mixed | Overhead p99 | 1.78 ms | 1.53 ms | −13.8 % |  |

No regression past 10 %.

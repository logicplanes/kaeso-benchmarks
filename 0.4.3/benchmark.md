## Kaeso 0.4.3 against 0.4.2

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.4.3 is worse than every run of 0.4.2.

| | |
| --- | --- |
| Builds | 0.4.3 at `5083067f3b0c`, 0.4.2 at `491cc24ce9ce`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.4.2 | 0.4.3 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 3,648 | 3,717 | +1.9 % |  |
| Baseline | Overhead p50 | 97 µs | 98 µs | +1.0 % |  |
| Baseline | Overhead p99 | 1.30 ms | 1.17 ms | −10.2 % |  |
| 100 streams | Overhead p50 | 108 µs | 109 µs | +0.9 % |  |
| 100 streams | Added time to first byte p50 | 11.0 ms | 10.7 ms | −2.7 % |  |
| 100 streams | Added time to first byte p99 | 29.2 ms | 25.1 ms | −13.9 % |  |
| 100 streams | Memory per open stream | 73.1 KiB | 76.8 KiB | +5.1 % |  |
| 100 streams | Peak memory | 60.1 MiB | 62.4 MiB | +3.8 % |  |
| 1,000 streams | Overhead p50 | 112 µs | 114 µs | +1.8 % |  |
| 1,000 streams | Added time to first byte p50 | 10.5 ms | 10.4 ms | −0.8 % |  |
| 1,000 streams | Added time to first byte p99 | 64.6 ms | 77.2 ms | +19.5 % | regression |
| 1,000 streams | Memory per open stream | 87.6 KiB | 87.7 KiB | +0.2 % |  |
| 1,000 streams | Peak memory | 143.7 MiB | 145.0 MiB | +0.9 % |  |
| 5,000 streams | Overhead p50 | 117 µs | 119 µs | +1.7 % |  |
| 5,000 streams | Added time to first byte p50 | 104 ms | 99.0 ms | −4.8 % |  |
| 5,000 streams | Added time to first byte p99 | 4725 ms | 4574 ms | −3.2 % |  |
| 5,000 streams | Memory per open stream | 91.2 KiB | 92.1 KiB | +1.0 % |  |
| 5,000 streams | Peak memory | 379.3 MiB | 387.1 MiB | +2.1 % |  |
| Cancellation | Disconnect to upstream closed p50 | 937 µs | 1.02 ms | +8.8 % |  |
| Cancellation | Disconnect to upstream closed p99 | 5.38 ms | 7.52 ms | +39.9 % |  |
| Slow clients | Growth per stream | 293.5 KiB | 391.5 KiB | +33.4 % | regression |
| Slow clients | Overhead p50 | 110 µs | 112 µs | +1.8 % |  |
| Mixed | Requests/s | 602 | 1,081 | +79.4 % |  |
| Mixed | Overhead p99 | 1.35 ms | 1.61 ms | +19.3 % | regression |

**3 regressions past 10 %:** 1,000 streams: Added time to first byte p99; Slow clients: Growth per stream; Mixed: Overhead p99.

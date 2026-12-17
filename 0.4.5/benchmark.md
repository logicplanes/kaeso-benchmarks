## Kaeso 0.4.5 against 0.4.4

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.4.5 is worse than every run of 0.4.4.

| | |
| --- | --- |
| Builds | 0.4.5 at `81528d9e5553`, 0.4.4 at `a6f5ded2d674`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.4.4 | 0.4.5 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 3,561 | 3,693 | +3.7 % |  |
| Baseline | Overhead p50 | 99 µs | 96 µs | −2.5 % |  |
| Baseline | Overhead p99 | 1.34 ms | 1.19 ms | −11.4 % |  |
| 100 streams | Overhead p50 | 108 µs | 112 µs | +3.7 % |  |
| 100 streams | Added time to first byte p50 | 10.9 ms | 10.6 ms | −2.1 % |  |
| 100 streams | Added time to first byte p99 | 24.2 ms | 32.3 ms | +33.8 % | regression |
| 100 streams | Memory per open stream | 74.3 KiB | 76.6 KiB | +3.1 % |  |
| 100 streams | Peak memory | 62.3 MiB | 62.7 MiB | +0.6 % |  |
| 1,000 streams | Overhead p50 | 115 µs | 113 µs | −1.7 % |  |
| 1,000 streams | Added time to first byte p50 | 20.0 ms | 14.4 ms | −27.8 % |  |
| 1,000 streams | Added time to first byte p99 | 77.5 ms | 68.8 ms | −11.3 % |  |
| 1,000 streams | Memory per open stream | 87.7 KiB | 87.9 KiB | +0.2 % |  |
| 1,000 streams | Peak memory | 145.5 MiB | 145.6 MiB | +0.1 % |  |
| 5,000 streams | Overhead p50 | 118 µs | 116 µs | −1.3 % |  |
| 5,000 streams | Added time to first byte p50 | 124 ms | 114 ms | −8.7 % |  |
| 5,000 streams | Added time to first byte p99 | 3744 ms | 4729 ms | +26.3 % | regression |
| 5,000 streams | Memory per open stream | 92.2 KiB | 92.1 KiB | −0.1 % |  |
| 5,000 streams | Peak memory | 381.5 MiB | 380.5 MiB | −0.3 % |  |
| Cancellation | Disconnect to upstream closed p50 | 956 µs | 947 µs | −0.9 % |  |
| Cancellation | Disconnect to upstream closed p99 | 8.16 ms | 9.51 ms | +16.5 % |  |
| Slow clients | Growth per stream | 384.7 KiB | 380.7 KiB | −1.0 % |  |
| Slow clients | Overhead p50 | 110 µs | 112 µs | +1.4 % |  |
| Mixed | Requests/s | 1,052 | 1,042 | −0.9 % |  |
| Mixed | Overhead p99 | 2.03 ms | 1.63 ms | −19.8 % |  |

**2 regressions past 10 %:** 100 streams: Added time to first byte p99; 5,000 streams: Added time to first byte p99.

Runs with problems:

- 0.4.5, round 1 (not counted): exited with 101 and wrote no report

## Kaeso 0.10.5 against 0.10.4

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.10.5 is worse than every run of 0.10.4.

| | |
| --- | --- |
| Builds | 0.10.5 at `5a89b1e03b66`, 0.10.4 at `e4cc87d6fdab`, release profile |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8358 CPU @ 2.60GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.10.4 | 0.10.5 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,659 | 4,632 | −0.6 % |  |
| Baseline | Overhead p50 | 129 µs | 124 µs | −3.9 % |  |
| Baseline | Overhead p99 | 1.86 ms | 1.71 ms | −8.1 % |  |
| Baseline | Added latency p50 | 11.2 ms | 11.1 ms | −0.9 % |  |
| Baseline | Gateway CPU per request | 570 µs | 572 µs | +0.4 % |  |
| 100 streams | Overhead p50 | 155 µs | 148 µs | −4.5 % |  |
| 100 streams | Added time to first byte p50 | 9.67 ms | 8.80 ms | −9.0 % |  |
| 100 streams | Added time to first byte p99 | 20.3 ms | 20.9 ms | +3.1 % |  |
| 100 streams | Memory per open stream | 109.4 KiB | 105.7 KiB | −3.4 % |  |
| 100 streams | Peak memory | 121.0 MiB | 121.6 MiB | +0.5 % |  |
| 1,000 streams | Overhead p50 | 150 µs | 143 µs | −4.7 % |  |
| 1,000 streams | Added time to first byte p50 | 13.3 ms | 15.4 ms | +15.9 % |  |
| 1,000 streams | Added time to first byte p99 | 30.4 ms | 32.8 ms | +7.9 % |  |
| 1,000 streams | Memory per open stream | 69.2 KiB | 68.4 KiB | −1.1 % |  |
| 1,000 streams | Peak memory | 187.2 MiB | 188.6 MiB | +0.8 % |  |
| 5,000 streams | Overhead p50 | 156 µs | 147 µs | −5.8 % |  |
| 5,000 streams | Added time to first byte p50 | 24.0 ms | 24.4 ms | +1.7 % |  |
| 5,000 streams | Added time to first byte p99 | 150 ms | 150 ms | −0.2 % |  |
| 5,000 streams | Memory per open stream | 74.3 KiB | 73.4 KiB | −1.2 % |  |
| 5,000 streams | Peak memory | 508.0 MiB | 501.9 MiB | −1.2 % |  |
| Cancellation | Disconnect to upstream closed p50 | 444 µs | 484 µs | +9.1 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.23 ms | 1.81 ms | +47.2 % | regression |
| Slow clients | Growth per stream | 102.4 KiB | 103.9 KiB | +1.5 % |  |
| Slow clients | Overhead p50 | 152 µs | 148 µs | −2.6 % |  |
| Mixed | Requests/s | 2,969 | 3,019 | +1.7 % |  |
| Mixed | Overhead p99 | 1.90 ms | 1.77 ms | −7.0 % |  |
| MCP portal | Calls/s | 7,890 | 7,882 | −0.1 % |  |
| MCP portal | Overhead p50 | 58 µs | 57 µs | −1.7 % |  |
| MCP portal | Gateway CPU per call | 271 µs | 271 µs | +0.3 % |  |
| Agent session | Overhead p50, back to back | 922 µs | 906 µs | −1.7 % |  |
| Agent session | Overhead p50, paced | 1.04 ms | 1.00 ms | −3.5 % |  |
| Agent session | Overhead p50, after a pause | 3.65 ms | 1.11 ms | −69.7 % |  |
| Agent session | Overhead p50, late turn | 26.8 ms | 27.1 ms | +1.0 % |  |
| Built-in rules | Scanned | 65.3 MiB/s | 65.5 MiB/s | +0.3 % |  |

**1 regressions past 10 %:** Cancellation: Disconnect to upstream closed p99.

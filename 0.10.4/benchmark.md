## Kaeso 0.10.4 against 0.10.3

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.10.4 is worse than every run of 0.10.3.

| | |
| --- | --- |
| Builds | 0.10.4 at `e4cc87d6fdab`, 0.10.3 at `f21d622eb191`, release profile |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.10.3 | 0.10.4 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,206 | 4,078 | −3.1 % |  |
| Baseline | Overhead p50 | 127 µs | 141 µs | +11.0 % | regression |
| Baseline | Overhead p99 | 2.09 ms | 1.92 ms | −8.3 % |  |
| Baseline | Added latency p50 | 11.9 ms | 12.5 ms | +5.1 % |  |
| Baseline | Gateway CPU per request | 614 µs | 640 µs | +4.3 % |  |
| 100 streams | Overhead p50 | 154 µs | 168 µs | +9.1 % |  |
| 100 streams | Added time to first byte p50 | 10.7 ms | 8.49 ms | −20.3 % |  |
| 100 streams | Added time to first byte p99 | 22.5 ms | 20.8 ms | −7.6 % |  |
| 100 streams | Memory per open stream | 90.4 KiB | 121.5 KiB | +34.3 % |  |
| 100 streams | Peak memory | 118.1 MiB | 121.1 MiB | +2.5 % |  |
| 1,000 streams | Overhead p50 | 153 µs | 162 µs | +5.9 % |  |
| 1,000 streams | Added time to first byte p50 | 14.1 ms | 14.9 ms | +5.1 % |  |
| 1,000 streams | Added time to first byte p99 | 33.5 ms | 35.7 ms | +6.5 % |  |
| 1,000 streams | Memory per open stream | 61.4 KiB | 69.8 KiB | +13.6 % |  |
| 1,000 streams | Peak memory | 184.4 MiB | 189.1 MiB | +2.5 % |  |
| 5,000 streams | Overhead p50 | 155 µs | 168 µs | +8.4 % |  |
| 5,000 streams | Added time to first byte p50 | 26.8 ms | 25.3 ms | −5.4 % |  |
| 5,000 streams | Added time to first byte p99 | 190 ms | 194 ms | +2.2 % |  |
| 5,000 streams | Memory per open stream | 71.3 KiB | 73.8 KiB | +3.5 % |  |
| 5,000 streams | Peak memory | 499.0 MiB | 499.2 MiB | +0.0 % |  |
| Cancellation | Disconnect to upstream closed p50 | 484 µs | 479 µs | −0.9 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.67 ms | 1.40 ms | −16.5 % |  |
| Slow clients | Growth per stream | 103.1 KiB | 102.6 KiB | −0.5 % |  |
| Slow clients | Overhead p50 | 153 µs | 164 µs | +7.2 % |  |
| Mixed | Requests/s | 2,771 | 2,557 | −7.7 % |  |
| Mixed | Overhead p99 | 2.02 ms | 2.29 ms | +13.5 % |  |
| MCP portal | Calls/s | 7,140 | 7,151 | +0.1 % |  |
| MCP portal | Overhead p50 | 63 µs | 64 µs | +1.6 % |  |
| MCP portal | Gateway CPU per call | 302 µs | 306 µs | +1.1 % |  |
| Agent session | Overhead p50, back to back | 969 µs | 1.01 ms | +4.4 % |  |
| Agent session | Overhead p50, paced | 1.09 ms | 1.14 ms | +4.0 % |  |
| Agent session | Overhead p50, after a pause | 1.16 ms | 3.89 ms | +234.7 % | regression |
| Agent session | Overhead p50, late turn | 29.9 ms | 30.0 ms | +0.4 % |  |
| Built-in rules | Scanned | 58.1 MiB/s | 58.8 MiB/s | +1.2 % |  |

**2 regressions past 10 %:** Baseline: Overhead p50; Agent session: Overhead p50, after a pause.

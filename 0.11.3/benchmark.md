## Kaeso 0.11.3 against 0.11.2

The published gateway images of both releases ran on one droplet in one run, 3 times each in turn (0.11.3, 0.11.2, 0.11.2, 0.11.3, 0.11.3, 0.11.2), each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.11.3 is worse than every run of 0.11.2.

| | |
| --- | --- |
| Builds | 0.11.3 at `464a244bfc42`, 0.11.2 at `bd65dd57e479`, dist profile |
| Images | 0.11.3 `ghcr.io/logicplanes/kaeso-gateway@sha256:f605269bc71d2f8c139d93269aa6d386d708aeb599bb80ddd9629594bf22d13c`, 0.11.2 `ghcr.io/logicplanes/kaeso-gateway@sha256:b7e16c374520f968d2c9dcb6835677d58ca4d115d94b5401e0d8c1582ea67de1` |
| Load | one `kaeso-bench` for both, at `464a244bfc42` |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.11.2 | 0.11.3 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 5,452 | 5,149 | −5.6 % |  |
| Baseline | Overhead p50 | 72 µs | 75 µs | +4.2 % |  |
| Baseline | Overhead p99 | 1.57 ms | 1.78 ms | +13.4 % |  |
| Baseline | Added latency p50 | 8.35 ms | 9.31 ms | +11.5 % |  |
| Baseline | Gateway CPU per request | 434 µs | 448 µs | +3.3 % |  |
| 100 streams | Overhead p50 | 101 µs | 108 µs | +6.9 % |  |
| 100 streams | Added time to first byte p50 | 6.54 ms | 7.89 ms | +20.6 % |  |
| 100 streams | Added time to first byte p99 | 15.0 ms | 14.1 ms | −6.1 % |  |
| 100 streams | Memory per open stream | 84.5 KiB | 87.0 KiB | +3.0 % |  |
| 100 streams | Peak memory | 90.9 MiB | 92.4 MiB | +1.7 % |  |
| 1,000 streams | Overhead p50 | 99 µs | 99 µs | ±0.0 % |  |
| 1,000 streams | Added time to first byte p50 | 6.13 ms | 4.61 ms | −24.8 % |  |
| 1,000 streams | Added time to first byte p99 | 16.0 ms | 22.1 ms | +37.6 % |  |
| 1,000 streams | Memory per open stream | 70.9 KiB | 71.5 KiB | +0.8 % |  |
| 1,000 streams | Peak memory | 165.6 MiB | 167.3 MiB | +1.0 % |  |
| 5,000 streams | Overhead p50 | 103 µs | 103 µs | ±0.0 % |  |
| 5,000 streams | Added time to first byte p50 | 11.5 ms | 13.5 ms | +17.6 % |  |
| 5,000 streams | Added time to first byte p99 | 222 ms | 204 ms | −8.3 % |  |
| 5,000 streams | Memory per open stream | 74.0 KiB | 72.8 KiB | −1.6 % |  |
| 5,000 streams | Peak memory | 483.4 MiB | 486.3 MiB | +0.6 % |  |
| Cancellation | Disconnect to upstream closed p50 | 541 µs | 508 µs | −6.1 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.89 ms | 2.21 ms | +17.1 % |  |
| Slow clients | Growth per stream | 104.7 KiB | 104.8 KiB | +0.1 % |  |
| Slow clients | Overhead p50 | 100 µs | 101 µs | +1.0 % |  |
| Mixed | Requests/s | 2,972 | 3,037 | +2.2 % |  |
| Mixed | Overhead p99 | 1.58 ms | 1.59 ms | +0.8 % |  |
| MCP portal | Calls/s | 7,723 | 7,623 | −1.3 % |  |
| MCP portal | Overhead p50 | 39 µs | 40 µs | +2.6 % |  |
| MCP portal | Gateway CPU per call | 217 µs | 223 µs | +2.9 % |  |
| Agent session | Overhead p50, back to back | 856 µs | 856 µs | ±0.0 % |  |
| Agent session | Overhead p50, paced | 920 µs | 895 µs | −2.7 % |  |
| Agent session | Overhead p50, after a pause | 1.14 ms | 1.09 ms | −4.3 % |  |
| Agent session | Overhead p50, late turn | 33.8 ms | 31.6 ms | −6.6 % |  |
| Built-in rules | Scanned | 48.5 MiB/s | 55.5 MiB/s | +14.4 % |  |

No regression past 10 %.

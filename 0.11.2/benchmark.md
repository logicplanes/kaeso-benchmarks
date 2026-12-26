## Kaeso 0.11.2 against 0.11.1

The published gateway images of both releases ran on one droplet in one run, 3 times each in turn (0.11.2, 0.11.1, 0.11.1, 0.11.2, 0.11.2, 0.11.1), each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.11.2 is worse than every run of 0.11.1.

| | |
| --- | --- |
| Builds | 0.11.2 at `bd65dd57e479`, 0.11.1 at `5398c1837505`, dist profile |
| Images | 0.11.2 `ghcr.io/logicplanes/kaeso-gateway@sha256:b7e16c374520f968d2c9dcb6835677d58ca4d115d94b5401e0d8c1582ea67de1`, 0.11.1 `ghcr.io/logicplanes/kaeso-gateway@sha256:03d092c2ec171e1f555e73da821937f465f40612684c0090e2770b4916040c58` |
| Load | one `kaeso-bench` for both, at `bd65dd57e479` |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.11.1 | 0.11.2 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 5,446 | 5,352 | −1.7 % |  |
| Baseline | Overhead p50 | 74 µs | 74 µs | ±0.0 % |  |
| Baseline | Overhead p99 | 1.57 ms | 1.68 ms | +7.0 % |  |
| Baseline | Added latency p50 | 8.58 ms | 8.66 ms | +0.9 % |  |
| Baseline | Gateway CPU per request | 434 µs | 440 µs | +1.4 % |  |
| 100 streams | Overhead p50 | 102 µs | 102 µs | ±0.0 % |  |
| 100 streams | Added time to first byte p50 | 6.80 ms | 6.16 ms | −9.4 % |  |
| 100 streams | Added time to first byte p99 | 17.1 ms | 15.0 ms | −12.3 % |  |
| 100 streams | Memory per open stream | 30.1 KiB | 36.9 KiB | +22.6 % |  |
| 100 streams | Peak memory | 93.5 MiB | 94.3 MiB | +0.9 % |  |
| 1,000 streams | Overhead p50 | 98 µs | 96 µs | −2.0 % |  |
| 1,000 streams | Added time to first byte p50 | 6.13 ms | 7.51 ms | +22.5 % |  |
| 1,000 streams | Added time to first byte p99 | 23.6 ms | 21.8 ms | −7.5 % |  |
| 1,000 streams | Memory per open stream | 69.6 KiB | 70.5 KiB | +1.3 % |  |
| 1,000 streams | Peak memory | 163.9 MiB | 165.4 MiB | +0.9 % |  |
| 5,000 streams | Overhead p50 | 103 µs | 103 µs | ±0.0 % |  |
| 5,000 streams | Added time to first byte p50 | 11.5 ms | 9.54 ms | −17.0 % |  |
| 5,000 streams | Added time to first byte p99 | 205 ms | 198 ms | −3.4 % |  |
| 5,000 streams | Memory per open stream | 72.3 KiB | 74.1 KiB | +2.5 % |  |
| 5,000 streams | Peak memory | 483.4 MiB | 476.8 MiB | −1.4 % |  |
| Cancellation | Disconnect to upstream closed p50 | 489 µs | 502 µs | +2.6 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.68 ms | 1.73 ms | +2.5 % |  |
| Slow clients | Growth per stream | 103.2 KiB | 102.6 KiB | −0.5 % |  |
| Slow clients | Overhead p50 | 98 µs | 99 µs | +1.0 % |  |
| Mixed | Requests/s | 3,117 | 2,952 | −5.3 % |  |
| Mixed | Overhead p99 | 1.44 ms | 1.60 ms | +11.8 % |  |
| MCP portal | Calls/s | 7,839 | 7,789 | −0.6 % |  |
| MCP portal | Overhead p50 | 39 µs | 40 µs | +2.6 % |  |
| MCP portal | Gateway CPU per call | 215 µs | 218 µs | +1.4 % |  |
| Agent session | Overhead p50, back to back | 844 µs | 858 µs | +1.7 % |  |
| Agent session | Overhead p50, paced | 897 µs | 920 µs | +2.6 % |  |
| Agent session | Overhead p50, after a pause | 1.15 ms | 1.13 ms | −2.0 % |  |
| Agent session | Overhead p50, late turn | 31.9 ms | 33.2 ms | +4.1 % |  |
| Built-in rules | Scanned | 49.5 MiB/s | 53.4 MiB/s | +7.9 % |  |

No regression past 10 %.

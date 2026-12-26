## Kaeso 0.11.4 against 0.11.3

The published gateway images of both releases ran on one droplet in one run, 3 times each in turn (0.11.4, 0.11.3, 0.11.3, 0.11.4, 0.11.4, 0.11.3), each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.11.4 is worse than every run of 0.11.3.

| | |
| --- | --- |
| Builds | 0.11.4 at `e9a6c67972b6`, 0.11.3 at `464a244bfc42`, dist profile |
| Images | 0.11.4 `ghcr.io/logicplanes/kaeso-gateway@sha256:22cbd271e17b4d939b328f01d21ff9258959635c080b3da379fbfe416fd27988`, 0.11.3 `ghcr.io/logicplanes/kaeso-gateway@sha256:f605269bc71d2f8c139d93269aa6d386d708aeb599bb80ddd9629594bf22d13c` |
| Load | one `kaeso-bench` for both, at `e9a6c67972b6` |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.11.3 | 0.11.4 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 5,317 | 5,307 | −0.2 % |  |
| Baseline | Overhead p50 | 72 µs | 73 µs | +1.4 % |  |
| Baseline | Overhead p99 | 1.77 ms | 1.62 ms | −8.3 % |  |
| Baseline | Added latency p50 | 8.85 ms | 8.92 ms | +0.8 % |  |
| Baseline | Gateway CPU per request | 435 µs | 437 µs | +0.5 % |  |
| 100 streams | Overhead p50 | 108 µs | 109 µs | +0.9 % |  |
| 100 streams | Added time to first byte p50 | 7.06 ms | 8.48 ms | +20.1 % |  |
| 100 streams | Added time to first byte p99 | 13.5 ms | 17.4 ms | +28.5 % |  |
| 100 streams | Memory per open stream | 78.9 KiB | 24.4 KiB | −69.1 % |  |
| 100 streams | Peak memory | 94.1 MiB | 94.1 MiB | −0.0 % |  |
| 1,000 streams | Overhead p50 | 97 µs | 98 µs | +1.0 % |  |
| 1,000 streams | Added time to first byte p50 | 5.17 ms | 5.66 ms | +9.4 % |  |
| 1,000 streams | Added time to first byte p99 | 26.1 ms | 23.0 ms | −12.1 % |  |
| 1,000 streams | Memory per open stream | 62.1 KiB | 69.7 KiB | +12.3 % |  |
| 1,000 streams | Peak memory | 165.9 MiB | 168.0 MiB | +1.3 % |  |
| 5,000 streams | Overhead p50 | 101 µs | 101 µs | ±0.0 % |  |
| 5,000 streams | Added time to first byte p50 | 15.5 ms | 8.96 ms | −42.1 % |  |
| 5,000 streams | Added time to first byte p99 | 206 ms | 139 ms | −32.5 % |  |
| 5,000 streams | Memory per open stream | 72.6 KiB | 72.7 KiB | +0.1 % |  |
| 5,000 streams | Peak memory | 483.6 MiB | 486.2 MiB | +0.5 % |  |
| Cancellation | Disconnect to upstream closed p50 | 507 µs | 505 µs | −0.5 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.94 ms | 2.30 ms | +18.2 % |  |
| Slow clients | Growth per stream | 105.8 KiB | 105.9 KiB | +0.1 % |  |
| Slow clients | Overhead p50 | 97 µs | 98 µs | +1.0 % |  |
| Mixed | Requests/s | 3,084 | 3,028 | −1.8 % |  |
| Mixed | Overhead p99 | 1.51 ms | 1.40 ms | −7.2 % |  |
| MCP portal | Calls/s | 7,658 | 7,861 | +2.6 % |  |
| MCP portal | Overhead p50 | 39 µs | 39 µs | ±0.0 % |  |
| MCP portal | Gateway CPU per call | 216 µs | 216 µs | +0.1 % |  |
| Agent session | Overhead p50, back to back | 786 µs | 772 µs | −1.8 % |  |
| Agent session | Overhead p50, paced | 878 µs | 882 µs | +0.5 % |  |
| Agent session | Overhead p50, after a pause | 1.16 ms | 1.11 ms | −3.9 % |  |
| Agent session | Overhead p50, late turn | 31.1 ms | 30.3 ms | −2.5 % |  |
| Built-in rules | Scanned | 60.2 MiB/s | 57.5 MiB/s | −4.5 % |  |

No regression past 10 %.

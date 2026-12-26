## Kaeso 0.11.7 against 0.11.6

The published gateway images of both releases ran on one droplet in one run, 3 times each in turn (0.11.7, 0.11.6, 0.11.6, 0.11.7, 0.11.7, 0.11.6), each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.11.7 is worse than every run of 0.11.6.

| | |
| --- | --- |
| Builds | 0.11.7 at `6be0760935a0`, 0.11.6 at `52676aebca98`, dist profile |
| Images | 0.11.7 `ghcr.io/logicplanes/kaeso-gateway@sha256:119ee40300fb0037284779500baef97b51df01574f077e88d4b1a5280e8a853b`, 0.11.6 `ghcr.io/logicplanes/kaeso-gateway@sha256:15bcf5bad59cfef71481de3cbc51f7810accb424f96da9644fcca0573e5eb43d` |
| Load | one `kaeso-bench` for both, at `6be0760935a0` |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.11.6 | 0.11.7 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 5,554 | 5,370 | −3.3 % |  |
| Baseline | Overhead p50 | 72 µs | 72 µs | ±0.0 % |  |
| Baseline | Overhead p99 | 1.51 ms | 1.71 ms | +12.6 % |  |
| Baseline | Added latency p50 | 8.57 ms | 8.81 ms | +2.8 % |  |
| Baseline | Gateway CPU per request | 422 µs | 428 µs | +1.5 % |  |
| 100 streams | Overhead p50 | 108 µs | 108 µs | ±0.0 % |  |
| 100 streams | Added time to first byte p50 | 8.01 ms | 6.98 ms | −12.9 % |  |
| 100 streams | Added time to first byte p99 | 13.8 ms | 13.8 ms | +0.1 % |  |
| 100 streams | Memory per open stream | 78.1 KiB | 82.7 KiB | +5.8 % |  |
| 100 streams | Peak memory | 94.4 MiB | 94.4 MiB | +0.0 % |  |
| 1,000 streams | Overhead p50 | 97 µs | 96 µs | −1.0 % |  |
| 1,000 streams | Added time to first byte p50 | 4.42 ms | 5.50 ms | +24.4 % |  |
| 1,000 streams | Added time to first byte p99 | 18.0 ms | 18.0 ms | −0.3 % |  |
| 1,000 streams | Memory per open stream | 71.5 KiB | 71.3 KiB | −0.3 % |  |
| 1,000 streams | Peak memory | 167.7 MiB | 167.1 MiB | −0.3 % |  |
| 5,000 streams | Overhead p50 | 100 µs | 99 µs | −1.0 % |  |
| 5,000 streams | Added time to first byte p50 | 12.3 ms | 14.3 ms | +16.4 % |  |
| 5,000 streams | Added time to first byte p99 | 196 ms | 194 ms | −1.1 % |  |
| 5,000 streams | Memory per open stream | 74.0 KiB | 72.8 KiB | −1.6 % |  |
| 5,000 streams | Peak memory | 481.5 MiB | 482.0 MiB | +0.1 % |  |
| Cancellation | Disconnect to upstream closed p50 | 475 µs | 487 µs | +2.5 % |  |
| Cancellation | Disconnect to upstream closed p99 | 2.23 ms | 1.68 ms | −24.4 % |  |
| Slow clients | Growth per stream | 104.8 KiB | 106.5 KiB | +1.6 % |  |
| Slow clients | Overhead p50 | 98 µs | 97 µs | −1.0 % |  |
| Mixed | Requests/s | 3,186 | 3,179 | −0.2 % |  |
| Mixed | Overhead p99 | 1.46 ms | 1.37 ms | −5.7 % |  |
| MCP portal | Calls/s | 7,982 | 7,895 | −1.1 % |  |
| MCP portal | Overhead p50 | 39 µs | 40 µs | +2.6 % |  |
| MCP portal | Gateway CPU per call | 214 µs | 216 µs | +1.0 % |  |
| Agent session | Overhead p50, back to back | 778 µs | 756 µs | −2.8 % |  |
| Agent session | Overhead p50, paced | 860 µs | 858 µs | −0.2 % |  |
| Agent session | Overhead p50, after a pause | 1.09 ms | 1.05 ms | −3.7 % |  |
| Agent session | Overhead p50, late turn | 29.6 ms | 29.5 ms | −0.5 % |  |
| Built-in rules | Scanned | 59.3 MiB/s | 63.9 MiB/s | +7.7 % |  |

No regression past 10 %.

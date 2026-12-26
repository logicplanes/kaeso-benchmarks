## Kaeso 0.11.8 against 0.11.7

The published gateway images of both releases ran on one droplet in one run, 3 times each in turn (0.11.8, 0.11.7, 0.11.7, 0.11.8, 0.11.8, 0.11.7), each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.11.8 is worse than every run of 0.11.7.

| | |
| --- | --- |
| Builds | 0.11.8 at `a832c3b09860`, 0.11.7 at `6be0760935a0`, dist profile |
| Images | 0.11.8 `ghcr.io/logicplanes/kaeso-gateway@sha256:8d27c55e5e150b1b182e7a373e8842f7d5e69073d0ef882159dca081edd37977`, 0.11.7 `ghcr.io/logicplanes/kaeso-gateway@sha256:119ee40300fb0037284779500baef97b51df01574f077e88d4b1a5280e8a853b` |
| Load | one `kaeso-bench` for both, at `a832c3b09860` |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8358 CPU @ 2.60GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.11.7 | 0.11.8 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 5,808 | 5,686 | −2.1 % |  |
| Baseline | Overhead p50 | 71 µs | 71 µs | ±0.0 % |  |
| Baseline | Overhead p99 | 1.47 ms | 1.66 ms | +12.7 % |  |
| Baseline | Added latency p50 | 8.35 ms | 8.65 ms | +3.6 % |  |
| Baseline | Gateway CPU per request | 408 µs | 415 µs | +1.5 % |  |
| 100 streams | Overhead p50 | 93 µs | 88 µs | −5.4 % |  |
| 100 streams | Added time to first byte p50 | 6.93 ms | 6.54 ms | −5.5 % |  |
| 100 streams | Added time to first byte p99 | 14.7 ms | 12.9 ms | −12.5 % |  |
| 100 streams | Memory per open stream | 82.5 KiB | 83.5 KiB | +1.2 % |  |
| 100 streams | Peak memory | 95.1 MiB | 91.6 MiB | −3.7 % |  |
| 1,000 streams | Overhead p50 | 96 µs | 100 µs | +4.2 % |  |
| 1,000 streams | Added time to first byte p50 | 5.72 ms | 7.26 ms | +26.8 % | regression |
| 1,000 streams | Added time to first byte p99 | 27.5 ms | 26.2 ms | −4.8 % |  |
| 1,000 streams | Memory per open stream | 70.9 KiB | 69.7 KiB | −1.7 % |  |
| 1,000 streams | Peak memory | 165.4 MiB | 166.8 MiB | +0.9 % |  |
| 5,000 streams | Overhead p50 | 100 µs | 96 µs | −4.0 % |  |
| 5,000 streams | Added time to first byte p50 | 12.6 ms | 10.1 ms | −19.4 % |  |
| 5,000 streams | Added time to first byte p99 | 183 ms | 165 ms | −9.7 % |  |
| 5,000 streams | Memory per open stream | 74.7 KiB | 72.6 KiB | −2.8 % |  |
| 5,000 streams | Peak memory | 483.0 MiB | 482.6 MiB | −0.1 % |  |
| Cancellation | Disconnect to upstream closed p50 | 561 µs | 522 µs | −6.9 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.90 ms | 1.59 ms | −16.3 % |  |
| Slow clients | Growth per stream | 103.4 KiB | 104.8 KiB | +1.4 % |  |
| Slow clients | Overhead p50 | 95 µs | 98 µs | +3.2 % |  |
| Mixed | Requests/s | 3,439 | 3,410 | −0.9 % |  |
| Mixed | Overhead p99 | 1.29 ms | 1.35 ms | +4.3 % |  |
| MCP portal | Calls/s | 8,870 | 9,161 | +3.3 % |  |
| MCP portal | Overhead p50 | 37 µs | 35 µs | −5.4 % |  |
| MCP portal | Gateway CPU per call | 197 µs | 191 µs | −2.7 % |  |
| Agent session | Overhead p50, back to back | 712 µs | 725 µs | +1.8 % |  |
| Agent session | Overhead p50, paced | 798 µs | 789 µs | −1.1 % |  |
| Agent session | Overhead p50, after a pause | 945 µs | 938 µs | −0.7 % |  |
| Agent session | Overhead p50, late turn | 26.1 ms | 25.4 ms | −2.5 % |  |
| Built-in rules | Scanned | 67.2 MiB/s | 66.0 MiB/s | −1.8 % |  |

**1 regressions past 10 %:** 1,000 streams: Added time to first byte p50.

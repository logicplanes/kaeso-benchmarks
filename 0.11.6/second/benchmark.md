## Kaeso 0.11.6 against 0.11.5

The published gateway images of both releases ran on one droplet in one run, 3 times each in turn (0.11.6, 0.11.5, 0.11.5, 0.11.6, 0.11.6, 0.11.5), each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.11.6 is worse than every run of 0.11.5.

| | |
| --- | --- |
| Builds | 0.11.6 at `52676aebca98`, 0.11.5 at `b5d9e9e5c1c4`, dist profile |
| Images | 0.11.6 `ghcr.io/logicplanes/kaeso-gateway@sha256:15bcf5bad59cfef71481de3cbc51f7810accb424f96da9644fcca0573e5eb43d`, 0.11.5 `ghcr.io/logicplanes/kaeso-gateway@sha256:2954d8d6be79b8eb179d3ac554b2326944e9a7be01f1d32bcd5b1b546dfc6301` |
| Load | one `kaeso-bench` for both, at `52676aebca98` |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.11.5 | 0.11.6 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 5,353 | 5,355 | +0.0 % |  |
| Baseline | Overhead p50 | 74 µs | 74 µs | ±0.0 % |  |
| Baseline | Overhead p99 | 1.67 ms | 1.67 ms | −0.4 % |  |
| Baseline | Added latency p50 | 8.60 ms | 8.67 ms | +0.9 % |  |
| Baseline | Gateway CPU per request | 442 µs | 438 µs | −0.8 % |  |
| 100 streams | Overhead p50 | 99 µs | 105 µs | +6.1 % |  |
| 100 streams | Added time to first byte p50 | 6.71 ms | 5.99 ms | −10.7 % |  |
| 100 streams | Added time to first byte p99 | 16.2 ms | 14.0 ms | −13.8 % |  |
| 100 streams | Memory per open stream | 83.8 KiB | 74.8 KiB | −10.8 % |  |
| 100 streams | Peak memory | 94.1 MiB | 92.3 MiB | −1.9 % |  |
| 1,000 streams | Overhead p50 | 98 µs | 100 µs | +2.0 % |  |
| 1,000 streams | Added time to first byte p50 | 6.09 ms | 4.97 ms | −18.4 % |  |
| 1,000 streams | Added time to first byte p99 | 23.0 ms | 19.2 ms | −16.5 % |  |
| 1,000 streams | Memory per open stream | 72.1 KiB | 64.6 KiB | −10.4 % |  |
| 1,000 streams | Peak memory | 165.5 MiB | 166.9 MiB | +0.8 % |  |
| 5,000 streams | Overhead p50 | 103 µs | 104 µs | +1.0 % |  |
| 5,000 streams | Added time to first byte p50 | 16.0 ms | 16.0 ms | +0.3 % |  |
| 5,000 streams | Added time to first byte p99 | 226 ms | 194 ms | −14.2 % |  |
| 5,000 streams | Memory per open stream | 74.2 KiB | 73.9 KiB | −0.3 % |  |
| 5,000 streams | Peak memory | 479.8 MiB | 487.9 MiB | +1.7 % |  |
| Cancellation | Disconnect to upstream closed p50 | 509 µs | 494 µs | −3.0 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.99 ms | 1.67 ms | −16.0 % |  |
| Slow clients | Growth per stream | 106.9 KiB | 103.0 KiB | −3.6 % |  |
| Slow clients | Overhead p50 | 99 µs | 99 µs | ±0.0 % |  |
| Mixed | Requests/s | 3,005 | 3,050 | +1.5 % |  |
| Mixed | Overhead p99 | 1.58 ms | 1.50 ms | −4.6 % |  |
| MCP portal | Calls/s | 7,754 | 7,697 | −0.7 % |  |
| MCP portal | Overhead p50 | 39 µs | 40 µs | +2.6 % |  |
| MCP portal | Gateway CPU per call | 217 µs | 218 µs | +0.5 % |  |
| Agent session | Overhead p50, back to back | 858 µs | 866 µs | +0.9 % |  |
| Agent session | Overhead p50, paced | 919 µs | 909 µs | −1.1 % |  |
| Agent session | Overhead p50, after a pause | 1.19 ms | 1.10 ms | −7.1 % |  |
| Agent session | Overhead p50, late turn | 32.7 ms | 31.9 ms | −2.4 % |  |
| Built-in rules | Scanned | 48.8 MiB/s | 46.4 MiB/s | −5.0 % |  |

No regression past 10 %.

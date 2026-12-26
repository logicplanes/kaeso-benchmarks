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
| Baseline | Requests/s | 4,880 | 4,844 | −0.7 % |  |
| Baseline | Overhead p50 | 80 µs | 81 µs | +1.3 % |  |
| Baseline | Overhead p99 | 1.73 ms | 2.02 ms | +16.8 % | regression |
| Baseline | Added latency p50 | 9.70 ms | 9.87 ms | +1.8 % |  |
| Baseline | Gateway CPU per request | 484 µs | 486 µs | +0.3 % |  |
| 100 streams | Overhead p50 | 114 µs | 106 µs | −7.0 % |  |
| 100 streams | Added time to first byte p50 | 9.30 ms | 9.28 ms | −0.3 % |  |
| 100 streams | Added time to first byte p99 | 20.1 ms | 17.5 ms | −13.1 % |  |
| 100 streams | Memory per open stream | 80.0 KiB | 25.6 KiB | −68.0 % |  |
| 100 streams | Peak memory | 94.8 MiB | 95.0 MiB | +0.3 % |  |
| 1,000 streams | Overhead p50 | 109 µs | 109 µs | ±0.0 % |  |
| 1,000 streams | Added time to first byte p50 | 7.61 ms | 7.69 ms | +1.0 % |  |
| 1,000 streams | Added time to first byte p99 | 25.9 ms | 34.7 ms | +34.1 % |  |
| 1,000 streams | Memory per open stream | 71.3 KiB | 71.3 KiB | −0.1 % |  |
| 1,000 streams | Peak memory | 163.7 MiB | 166.3 MiB | +1.5 % |  |
| 5,000 streams | Overhead p50 | 115 µs | 114 µs | −0.9 % |  |
| 5,000 streams | Added time to first byte p50 | 15.0 ms | 22.8 ms | +51.9 % | regression |
| 5,000 streams | Added time to first byte p99 | 209 ms | 245 ms | +17.5 % |  |
| 5,000 streams | Memory per open stream | 72.5 KiB | 73.8 KiB | +1.8 % |  |
| 5,000 streams | Peak memory | 484.7 MiB | 482.7 MiB | −0.4 % |  |
| Cancellation | Disconnect to upstream closed p50 | 575 µs | 562 µs | −2.3 % |  |
| Cancellation | Disconnect to upstream closed p99 | 2.73 ms | 2.28 ms | −16.5 % |  |
| Slow clients | Growth per stream | 102.0 KiB | 105.5 KiB | +3.4 % |  |
| Slow clients | Overhead p50 | 107 µs | 106 µs | −0.9 % |  |
| Mixed | Requests/s | 2,731 | 2,801 | +2.6 % |  |
| Mixed | Overhead p99 | 1.79 ms | 1.69 ms | −5.3 % |  |
| MCP portal | Calls/s | 7,323 | 7,373 | +0.7 % |  |
| MCP portal | Overhead p50 | 42 µs | 42 µs | ±0.0 % |  |
| MCP portal | Gateway CPU per call | 233 µs | 231 µs | −0.8 % |  |
| Agent session | Overhead p50, back to back | 870 µs | 861 µs | −1.0 % |  |
| Agent session | Overhead p50, paced | 939 µs | 928 µs | −1.2 % |  |
| Agent session | Overhead p50, after a pause | 1.13 ms | 1.22 ms | +7.9 % |  |
| Agent session | Overhead p50, late turn | 32.8 ms | 32.6 ms | −0.6 % |  |
| Built-in rules | Scanned | 46.6 MiB/s | 47.9 MiB/s | +2.9 % |  |

**2 regressions past 10 %:** Baseline: Overhead p99; 5,000 streams: Added time to first byte p50.

The two numbers flagged above were apart in all three rounds, but a [second pair](second/benchmark.md) on another droplet shows neither: the overhead's p99 is 1.67 ms in both releases, and the first byte at 5,000 streams 16.0 ms in both. [Ten rounds](../0.11.5/ten-rounds/README.md) of 0.11.2 to 0.11.7 on one droplet show neither as well. So neither is taken for a change in 0.11.6.

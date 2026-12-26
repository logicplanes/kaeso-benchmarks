## Kaeso 0.11.5 against 0.11.4

The published gateway images of both releases ran on one droplet in one run, 3 times each in turn (0.11.5, 0.11.4, 0.11.4, 0.11.5, 0.11.5, 0.11.4), each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.11.5 is worse than every run of 0.11.4.

| | |
| --- | --- |
| Builds | 0.11.5 at `b5d9e9e5c1c4`, 0.11.4 at `e9a6c67972b6`, dist profile |
| Images | 0.11.5 `ghcr.io/logicplanes/kaeso-gateway@sha256:2954d8d6be79b8eb179d3ac554b2326944e9a7be01f1d32bcd5b1b546dfc6301`, 0.11.4 `ghcr.io/logicplanes/kaeso-gateway@sha256:22cbd271e17b4d939b328f01d21ff9258959635c080b3da379fbfe416fd27988` |
| Load | one `kaeso-bench` for both, at `b5d9e9e5c1c4` |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.11.4 | 0.11.5 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 5,111 | 5,140 | +0.6 % |  |
| Baseline | Overhead p50 | 76 µs | 75 µs | −1.3 % |  |
| Baseline | Overhead p99 | 1.74 ms | 1.66 ms | −4.5 % |  |
| Baseline | Added latency p50 | 9.30 ms | 9.15 ms | −1.6 % |  |
| Baseline | Gateway CPU per request | 459 µs | 447 µs | −2.6 % |  |
| 100 streams | Overhead p50 | 109 µs | 109 µs | ±0.0 % |  |
| 100 streams | Added time to first byte p50 | 9.18 ms | 7.02 ms | −23.6 % |  |
| 100 streams | Added time to first byte p99 | 18.6 ms | 15.1 ms | −18.7 % |  |
| 100 streams | Memory per open stream | -0.9 KiB | 86.7 KiB | +9526.1 % |  |
| 100 streams | Peak memory | 91.3 MiB | 91.8 MiB | +0.5 % |  |
| 1,000 streams | Overhead p50 | 101 µs | 101 µs | ±0.0 % |  |
| 1,000 streams | Added time to first byte p50 | 6.71 ms | 8.70 ms | +29.6 % |  |
| 1,000 streams | Added time to first byte p99 | 27.8 ms | 30.6 ms | +10.0 % |  |
| 1,000 streams | Memory per open stream | 73.5 KiB | 70.8 KiB | −3.7 % |  |
| 1,000 streams | Peak memory | 169.2 MiB | 169.2 MiB | −0.0 % |  |
| 5,000 streams | Overhead p50 | 105 µs | 105 µs | ±0.0 % |  |
| 5,000 streams | Added time to first byte p50 | 10.1 ms | 18.7 ms | +84.5 % | regression |
| 5,000 streams | Added time to first byte p99 | 209 ms | 182 ms | −13.2 % |  |
| 5,000 streams | Memory per open stream | 74.4 KiB | 74.3 KiB | −0.1 % |  |
| 5,000 streams | Peak memory | 484.3 MiB | 477.3 MiB | −1.4 % |  |
| Cancellation | Disconnect to upstream closed p50 | 524 µs | 496 µs | −5.5 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.96 ms | 1.81 ms | −7.8 % |  |
| Slow clients | Growth per stream | 102.9 KiB | 102.4 KiB | −0.5 % |  |
| Slow clients | Overhead p50 | 101 µs | 101 µs | ±0.0 % |  |
| Mixed | Requests/s | 3,078 | 3,035 | −1.4 % |  |
| Mixed | Overhead p99 | 1.44 ms | 1.54 ms | +7.2 % |  |
| MCP portal | Calls/s | 7,607 | 7,802 | +2.6 % |  |
| MCP portal | Overhead p50 | 40 µs | 40 µs | ±0.0 % |  |
| MCP portal | Gateway CPU per call | 216 µs | 218 µs | +0.6 % |  |
| Agent session | Overhead p50, back to back | 822 µs | 812 µs | −1.2 % |  |
| Agent session | Overhead p50, paced | 914 µs | 917 µs | +0.3 % |  |
| Agent session | Overhead p50, after a pause | 1.23 ms | 1.10 ms | −10.4 % |  |
| Agent session | Overhead p50, late turn | 31.2 ms | 30.8 ms | −1.4 % |  |
| Built-in rules | Scanned | 53.6 MiB/s | 59.1 MiB/s | +10.3 % |  |

**1 regressions past 10 %:** 5,000 streams: Added time to first byte p50.

The number flagged above was measured again with every release from 0.11.2 to 0.11.7 on one droplet, [ten rounds](ten-rounds/README.md) in shuffled order. From 0.11.4 to 0.11.5 the first byte went from 12.3 to 15.2 ms there, with a 95 % interval from −6 % to +54 %. So a slower 0.11.5 isn't confirmed, and a small step isn't ruled out. By 0.11.7 it is 11.9 ms, against 13.4 ms in 0.11.2.

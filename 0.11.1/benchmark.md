## Kaeso 0.11.1 against 0.10.7

The published gateway images of both releases ran on one droplet in one run, 3 times each in turn (0.11.1, 0.10.7, 0.10.7, 0.11.1, 0.11.1, 0.10.7), each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.11.1 is worse than every run of 0.10.7.

| | |
| --- | --- |
| Builds | 0.11.1 at `5398c1837505`, 0.10.7 at `60cc9f2ebea3`, dist profile |
| Images | 0.11.1 `ghcr.io/logicplanes/kaeso-gateway@sha256:03d092c2ec171e1f555e73da821937f465f40612684c0090e2770b4916040c58`, 0.10.7 `ghcr.io/logicplanes/kaeso-gateway@sha256:59de5cb536c8f4cc4309bc0ed2f7da19e939aad283b263d5f1f8309ac5bcf739` |
| Load | one `kaeso-bench` for both, at `5398c1837505` |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.10.7 | 0.11.1 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 5,525 | 5,732 | +3.7 % |  |
| Baseline | Overhead p50 | 73 µs | 74 µs | +1.4 % |  |
| Baseline | Overhead p99 | 1.75 ms | 1.64 ms | −6.6 % |  |
| Baseline | Added latency p50 | 8.97 ms | 8.42 ms | −6.1 % |  |
| Baseline | Gateway CPU per request | 410 µs | 416 µs | +1.6 % |  |
| 100 streams | Overhead p50 | 97 µs | 95 µs | −2.1 % |  |
| 100 streams | Added time to first byte p50 | 6.41 ms | 6.09 ms | −5.1 % |  |
| 100 streams | Added time to first byte p99 | 15.0 ms | 11.7 ms | −21.5 % |  |
| 100 streams | Memory per open stream | 115.2 KiB | 33.4 KiB | −71.0 % |  |
| 100 streams | Peak memory | 90.0 MiB | 92.5 MiB | +2.8 % |  |
| 1,000 streams | Overhead p50 | 96 µs | 96 µs | ±0.0 % |  |
| 1,000 streams | Added time to first byte p50 | 5.67 ms | 8.16 ms | +43.9 % |  |
| 1,000 streams | Added time to first byte p99 | 22.6 ms | 37.5 ms | +65.9 % |  |
| 1,000 streams | Memory per open stream | 70.6 KiB | 71.8 KiB | +1.7 % |  |
| 1,000 streams | Peak memory | 162.6 MiB | 164.8 MiB | +1.3 % |  |
| 5,000 streams | Overhead p50 | 96 µs | 99 µs | +3.1 % |  |
| 5,000 streams | Added time to first byte p50 | 13.4 ms | 10.4 ms | −22.3 % |  |
| 5,000 streams | Added time to first byte p99 | 151 ms | 137 ms | −9.5 % |  |
| 5,000 streams | Memory per open stream | 74.6 KiB | 72.7 KiB | −2.6 % |  |
| 5,000 streams | Peak memory | 482.5 MiB | 480.2 MiB | −0.5 % |  |
| Cancellation | Disconnect to upstream closed p50 | 448 µs | 455 µs | +1.5 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.75 ms | 1.47 ms | −16.1 % |  |
| Slow clients | Growth per stream | 101.0 KiB | 102.3 KiB | +1.2 % |  |
| Slow clients | Overhead p50 | 94 µs | 97 µs | +3.2 % |  |
| Mixed | Requests/s | 3,383 | 3,531 | +4.4 % |  |
| Mixed | Overhead p99 | 1.38 ms | 1.28 ms | −7.6 % |  |
| MCP portal | Calls/s | 8,658 | 8,723 | +0.7 % |  |
| MCP portal | Overhead p50 | 39 µs | 39 µs | ±0.0 % |  |
| MCP portal | Gateway CPU per call | 204 µs | 205 µs | +0.4 % |  |
| Agent session | Overhead p50, back to back | 750 µs | 725 µs | −3.3 % |  |
| Agent session | Overhead p50, paced | 825 µs | 827 µs | +0.2 % |  |
| Agent session | Overhead p50, after a pause | 1.00 ms | 1.02 ms | +2.1 % |  |
| Agent session | Overhead p50, late turn | 28.4 ms | 29.0 ms | +2.2 % |  |
| Built-in rules | Scanned | 61.6 MiB/s | 63.3 MiB/s | +2.7 % |  |

No regression past 10 %.

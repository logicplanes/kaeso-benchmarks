## Kaeso 0.10.7 against 0.10.6

The published gateway images of both releases ran on one droplet in one run, 3 times each in turn (0.10.7, 0.10.6, 0.10.6, 0.10.7, 0.10.7, 0.10.6), each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.10.7 is worse than every run of 0.10.6.

| | |
| --- | --- |
| Builds | 0.10.7 at `60cc9f2ebea3`, 0.10.6 at `95af703d493a`, dist profile |
| Images | 0.10.7 `ghcr.io/logicplanes/kaeso-gateway@sha256:59de5cb536c8f4cc4309bc0ed2f7da19e939aad283b263d5f1f8309ac5bcf739`, 0.10.6 `ghcr.io/logicplanes/kaeso-gateway@sha256:a17278d01c8f20fc7f70fa9de0319b8b218c411e539540a5a93f50ac6a9e456c` |
| Load | one `kaeso-bench` for both, at `60cc9f2ebea3` |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.10.6 | 0.10.7 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,009 | 5,021 | +25.2 % |  |
| Baseline | Overhead p50 | 123 µs | 77 µs | −37.4 % |  |
| Baseline | Overhead p99 | 2.04 ms | 2.02 ms | −0.5 % |  |
| Baseline | Added latency p50 | 12.5 ms | 9.47 ms | −24.4 % |  |
| Baseline | Gateway CPU per request | 623 µs | 448 µs | −28.2 % |  |
| 100 streams | Overhead p50 | 149 µs | 102 µs | −31.5 % |  |
| 100 streams | Added time to first byte p50 | 8.75 ms | 7.28 ms | −16.8 % |  |
| 100 streams | Added time to first byte p99 | 23.3 ms | 15.1 ms | −35.2 % |  |
| 100 streams | Memory per open stream | 77.0 KiB | 70.1 KiB | −9.0 % |  |
| 100 streams | Peak memory | 104.9 MiB | 91.6 MiB | −12.7 % |  |
| 1,000 streams | Overhead p50 | 150 µs | 99 µs | −34.0 % |  |
| 1,000 streams | Added time to first byte p50 | 13.5 ms | 5.59 ms | −58.5 % |  |
| 1,000 streams | Added time to first byte p99 | 35.9 ms | 29.0 ms | −19.1 % |  |
| 1,000 streams | Memory per open stream | 60.7 KiB | 68.6 KiB | +13.0 % |  |
| 1,000 streams | Peak memory | 176.7 MiB | 165.5 MiB | −6.3 % |  |
| 5,000 streams | Overhead p50 | 158 µs | 106 µs | −32.9 % |  |
| 5,000 streams | Added time to first byte p50 | 31.4 ms | 13.6 ms | −56.8 % |  |
| 5,000 streams | Added time to first byte p99 | 251 ms | 213 ms | −15.1 % |  |
| 5,000 streams | Memory per open stream | 72.2 KiB | 73.0 KiB | +1.1 % |  |
| 5,000 streams | Peak memory | 489.7 MiB | 473.5 MiB | −3.3 % |  |
| Cancellation | Disconnect to upstream closed p50 | 549 µs | 516 µs | −6.0 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.80 ms | 1.74 ms | −3.5 % |  |
| Slow clients | Growth per stream | 99.8 KiB | 103.5 KiB | +3.7 % |  |
| Slow clients | Overhead p50 | 151 µs | 100 µs | −33.8 % |  |
| Mixed | Requests/s | 2,318 | 3,027 | +30.6 % |  |
| Mixed | Overhead p99 | 2.44 ms | 1.50 ms | −38.5 % |  |
| MCP portal | Calls/s | 6,637 | 7,621 | +14.8 % |  |
| MCP portal | Overhead p50 | 60 µs | 40 µs | −33.3 % |  |
| MCP portal | Gateway CPU per call | 301 µs | 225 µs | −25.5 % |  |
| Agent session | Overhead p50, back to back | 1.23 ms | 846 µs | −30.9 % |  |
| Agent session | Overhead p50, paced | 1.24 ms | 907 µs | −26.9 % |  |
| Agent session | Overhead p50, after a pause | 1.46 ms | 1.00 ms | −31.2 % |  |
| Agent session | Overhead p50, late turn | 34.9 ms | 32.5 ms | −6.8 % |  |
| Built-in rules | Scanned | 58.0 MiB/s | 51.3 MiB/s | −11.6 % |  |

No regression past 10 %.

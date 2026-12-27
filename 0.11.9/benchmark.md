## Kaeso 0.11.9 against 0.11.8

The published gateway images of both releases ran on one droplet in one run, 3 times each in turn (0.11.9, 0.11.8, 0.11.8, 0.11.9, 0.11.9, 0.11.8), each run on fresh databases. The table shows the median of each release's runs and, in brackets, the lowest and the highest. A change is a regression when it is more than 10 % worse, larger than either release's runs differ among themselves, and every run of 0.11.9 is worse than every run of 0.11.8.

| | |
| --- | --- |
| Builds | 0.11.9 at `712f45bb1960`, 0.11.8 at `a832c3b09860`, dist profile |
| Images | 0.11.9 `ghcr.io/logicplanes/kaeso-gateway@sha256:78c047bca5960f767e4bb5aba0b553f211029035c3ecb27c13fa441c599528f2`, 0.11.8 `ghcr.io/logicplanes/kaeso-gateway@sha256:8d27c55e5e150b1b182e7a373e8842f7d5e69073d0ef882159dca081edd37977` |
| Load | one `kaeso-bench` for both, at `712f45bb1960` |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.11.8 | 0.11.9 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 5,256 (5,092 to 5,369) | 5,484 (5,292 to 5,498) | +4.4 % |  |
| Baseline | Overhead p50 | 76 µs (75 µs to 78 µs) | 76 µs (75 µs to 79 µs) | ±0.0 % |  |
| Baseline | Overhead p99 | 1.67 ms (1.50 ms to 1.96 ms) | 1.62 ms (1.52 ms to 1.75 ms) | −2.6 % |  |
| Baseline | Added latency p50 | 9.18 ms (8.84 ms to 9.44 ms) | 8.81 ms (8.78 ms to 8.92 ms) | −4.1 % |  |
| Baseline | Gateway CPU per request | 449 µs (438 µs to 460 µs) | 436 µs (435 µs to 453 µs) | −2.9 % |  |
| 100 streams | Overhead p50 | 100 µs (98 µs to 104 µs) | 98 µs (98 µs to 107 µs) | −2.0 % |  |
| 100 streams | Added time to first byte p50, all open | 640 µs (601 µs to 662 µs) | 672 µs (568 µs to 678 µs) | +5.1 % |  |
| 100 streams | Memory per open stream | 85.4 KiB (70.7 KiB to 85.6 KiB) | 80.0 KiB (68.9 KiB to 94.3 KiB) | −6.3 % |  |
| 100 streams | Peak memory | 91.9 MiB (90.9 MiB to 92.8 MiB) | 92.3 MiB (91.8 MiB to 93.8 MiB) | +0.4 % |  |
| 1,000 streams | Overhead p50 | 102 µs (101 µs to 102 µs) | 104 µs (99 µs to 105 µs) | +2.0 % |  |
| 1,000 streams | Added time to first byte p50, all open | 695 µs (674 µs to 708 µs) | 649 µs (630 µs to 676 µs) | −6.6 % |  |
| 1,000 streams | Memory per open stream | 71.5 KiB (64.6 KiB to 71.6 KiB) | 71.2 KiB (64.1 KiB to 72.0 KiB) | −0.4 % |  |
| 1,000 streams | Peak memory | 164.8 MiB (162.5 MiB to 169.0 MiB) | 162.5 MiB (161.7 MiB to 163.4 MiB) | −1.4 % |  |
| 5,000 streams | Overhead p50 | 106 µs (104 µs to 107 µs) | 104 µs (104 µs to 107 µs) | −1.9 % |  |
| 5,000 streams | Added time to first byte p50, all open | 14.2 ms (9.73 ms to 15.0 ms) | 12.1 ms (9.33 ms to 17.2 ms) | −14.6 % |  |
| 5,000 streams | Memory per open stream | 73.6 KiB (73.3 KiB to 75.3 KiB) | 73.6 KiB (73.4 KiB to 74.9 KiB) | −0.0 % |  |
| 5,000 streams | Peak memory | 489.6 MiB (487.4 MiB to 490.8 MiB) | 491.7 MiB (488.0 MiB to 493.2 MiB) | +0.4 % |  |
| Cancellation | Disconnect to upstream closed p50 | 474 µs (465 µs to 516 µs) | 455 µs (440 µs to 497 µs) | −4.1 % |  |
| Cancellation | Disconnect to upstream closed p99 | 2.10 ms (1.74 ms to 2.13 ms) | 1.65 ms (1.34 ms to 2.34 ms) | −21.5 % |  |
| Slow clients | Growth per stream | 102.3 KiB (99.2 KiB to 102.8 KiB) | 104.2 KiB (101.5 KiB to 116.8 KiB) | +1.9 % |  |
| Slow clients | Overhead p50 | 101 µs (99 µs to 103 µs) | 101 µs (100 µs to 104 µs) | ±0.0 % |  |
| Mixed | Requests/s | 3,381 (3,243 to 3,410) | 3,266 (3,165 to 3,395) | −3.4 % |  |
| Mixed | Overhead p99 | 1.32 ms (1.24 ms to 1.49 ms) | 1.47 ms (1.32 ms to 1.51 ms) | +11.8 % |  |
| MCP portal | Calls/s | 8,348 (8,210 to 8,410) | 8,216 (7,921 to 8,552) | −1.6 % |  |
| MCP portal | Overhead p50 | 41 µs (41 µs to 42 µs) | 42 µs (40 µs to 43 µs) | +2.4 % |  |
| MCP portal | Gateway CPU per call | 216 µs (215 µs to 220 µs) | 220 µs (210 µs to 227 µs) | +2.2 % |  |
| Agent session | Overhead p50, back to back | 777 µs (776 µs to 799 µs) | 799 µs (759 µs to 822 µs) | +2.8 % |  |
| Agent session | Overhead p50, paced | 874 µs (872 µs to 876 µs) | 893 µs (869 µs to 898 µs) | +2.2 % |  |
| Agent session | Overhead p50, after a pause | 1.09 ms (1.02 ms to 1.14 ms) | 1.11 ms (983 µs to 1.15 ms) | +1.5 % |  |
| Agent session | Overhead p50, late turn | 30.2 ms (30.0 ms to 30.3 ms) | 30.9 ms (30.7 ms to 31.1 ms) | +2.2 % |  |
| Built-in rules | Scanned | 59.3 MiB/s (59.2 MiB/s to 61.1 MiB/s) | 60.4 MiB/s (59.0 MiB/s to 64.5 MiB/s) | +1.9 % |  |

No regression past 10 %.

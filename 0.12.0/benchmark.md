## Kaeso 0.12.0 against 0.11.9

The published gateway images of both releases ran on one droplet in one run, 3 times each in turn (0.12.0, 0.11.9, 0.11.9, 0.12.0, 0.12.0, 0.11.9), each run on fresh databases. The table shows the median of each release's runs and, in brackets, the lowest and the highest. A change is a regression when it is more than 10 % worse, larger than either release's runs differ among themselves, and every run of 0.12.0 is worse than every run of 0.11.9.

| | |
| --- | --- |
| Builds | 0.12.0 at `b945b37a2552`, 0.11.9 at `712f45bb1960`, dist profile |
| Images | 0.12.0 `ghcr.io/logicplanes/kaeso-gateway@sha256:9dc5ef7280d9e3f99f0df7a8e10789ea03730894d7e3284cb6dab5f356ae055b`, 0.11.9 `ghcr.io/logicplanes/kaeso-gateway@sha256:78c047bca5960f767e4bb5aba0b553f211029035c3ecb27c13fa441c599528f2` |
| Load | one `kaeso-bench` for both, at `b945b37a2552` |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.11.9 | 0.12.0 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 5,047 (4,925 to 5,102) | 4,975 (4,921 to 5,247) | −1.4 % |  |
| Baseline | Overhead p50 | 78 µs (76 µs to 78 µs) | 78 µs (76 µs to 78 µs) | ±0.0 % |  |
| Baseline | Overhead p99 | 1.67 ms (1.56 ms to 1.76 ms) | 1.87 ms (1.68 ms to 2.12 ms) | +11.9 % |  |
| Baseline | Added latency p50 | 9.35 ms (9.22 ms to 9.83 ms) | 9.29 ms (8.86 ms to 9.51 ms) | −0.7 % |  |
| Baseline | Gateway CPU per request | 467 µs (456 µs to 472 µs) | 469 µs (445 µs to 470 µs) | +0.4 % |  |
| 100 streams | Overhead p50 | 101 µs (100 µs to 107 µs) | 110 µs (104 µs to 111 µs) | +8.9 % |  |
| 100 streams | Added time to first byte p50, all open | 685 µs (654 µs to 691 µs) | 659 µs (647 µs to 671 µs) | −3.8 % |  |
| 100 streams | Memory per open stream | 62.3 KiB (14.3 KiB to 89.4 KiB) | 76.6 KiB (-6.0 KiB to 80.8 KiB) | +23.0 % |  |
| 100 streams | Peak memory | 92.2 MiB (91.1 MiB to 95.0 MiB) | 95.6 MiB (93.0 MiB to 96.2 MiB) | +3.7 % |  |
| 1,000 streams | Overhead p50 | 104 µs (103 µs to 110 µs) | 103 µs (102 µs to 104 µs) | −1.0 % |  |
| 1,000 streams | Added time to first byte p50, all open | 739 µs (723 µs to 751 µs) | 715 µs (707 µs to 731 µs) | −3.3 % |  |
| 1,000 streams | Memory per open stream | 65.4 KiB (65.2 KiB to 72.9 KiB) | 65.1 KiB (64.5 KiB to 72.4 KiB) | −0.4 % |  |
| 1,000 streams | Peak memory | 170.0 MiB (166.9 MiB to 171.1 MiB) | 169.7 MiB (168.1 MiB to 169.7 MiB) | −0.2 % |  |
| 5,000 streams | Overhead p50 | 110 µs (107 µs to 111 µs) | 108 µs (107 µs to 110 µs) | −1.8 % |  |
| 5,000 streams | Added time to first byte p50, all open | 52.5 ms (44.7 ms to 57.0 ms) | 87.8 ms (57.8 ms to 88.9 ms) | +67.1 % | regression |
| 5,000 streams | Memory per open stream | 75.1 KiB (74.6 KiB to 75.1 KiB) | 73.7 KiB (73.4 KiB to 74.9 KiB) | −1.8 % |  |
| 5,000 streams | Peak memory | 487.8 MiB (484.5 MiB to 488.9 MiB) | 488.1 MiB (480.5 MiB to 492.8 MiB) | +0.1 % |  |
| Cancellation | Disconnect to upstream closed p50 | 547 µs (540 µs to 555 µs) | 533 µs (529 µs to 564 µs) | −2.4 % |  |
| Cancellation | Disconnect to upstream closed p99 | 2.83 ms (1.74 ms to 3.46 ms) | 1.74 ms (1.71 ms to 2.07 ms) | −38.6 % |  |
| Slow clients | Growth per stream | 101.9 KiB (99.4 KiB to 105.1 KiB) | 101.4 KiB (100.1 KiB to 104.3 KiB) | −0.5 % |  |
| Slow clients | Overhead p50 | 105 µs (100 µs to 107 µs) | 101 µs (101 µs to 102 µs) | −3.8 % |  |
| Mixed | Requests/s | 2,946 (2,917 to 2,955) | 2,931 (2,899 to 3,025) | −0.5 % |  |
| Mixed | Overhead p99 | 1.55 ms (1.41 ms to 1.67 ms) | 1.52 ms (1.52 ms to 1.53 ms) | −1.8 % |  |
| MCP portal | Calls/s | 7,568 (7,540 to 7,705) | 7,557 (7,542 to 7,583) | −0.1 % |  |
| MCP portal | Overhead p50 | 40 µs (40 µs to 41 µs) | 41 µs (40 µs to 41 µs) | +2.5 % |  |
| MCP portal | Gateway CPU per call | 224 µs (220 µs to 226 µs) | 224 µs (224 µs to 229 µs) | +0.2 % |  |
| Agent session | Overhead p50, back to back | 875 µs (866 µs to 886 µs) | 872 µs (870 µs to 880 µs) | −0.3 % |  |
| Agent session | Overhead p50, paced | 927 µs (925 µs to 932 µs) | 940 µs (933 µs to 951 µs) | +1.4 % |  |
| Agent session | Overhead p50, after a pause | 1.15 ms (1.15 ms to 1.28 ms) | 1.06 ms (988 µs to 1.19 ms) | −7.4 % |  |
| Agent session | Overhead p50, late turn | 32.6 ms (32.3 ms to 33.2 ms) | 32.2 ms (31.9 ms to 32.8 ms) | −1.2 % |  |
| Built-in rules | Scanned | 47.2 MiB/s (46.9 MiB/s to 47.9 MiB/s) | 49.2 MiB/s (47.0 MiB/s to 49.8 MiB/s) | +4.3 % |  |

**1 regressions past 10 %:** 5,000 streams: Added time to first byte p50, all open.

This regression isn't confirmed. The same two images ran against each other for 22 more rounds at 5,000 streams, on a second machine in another region with the same processor model: the median was 26.8 ms with 0.11.9 and 25.5 ms with 0.12.0, and the difference within a round averaged −0.5 ms, with a 95 % interval from −4.8 to +3.9 ms. The first ten of these rounds leaned towards a slower 0.12.0 (+3.7 ms), the twelve added after them towards a faster one (−3.9 ms). Fifteen rounds at 2,500 streams (0.94 and 0.96 ms) and ten at 5,000 on a third machine, where the gateway had processors of its own (1.30 and 1.28 ms), showed no difference either. At 5,000 streams the second machine was 99 % busy: the number then mostly says how long work waits for a processor, and it varied almost threefold between runs of the same release.

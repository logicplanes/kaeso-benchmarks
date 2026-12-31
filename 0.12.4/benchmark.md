## Kaeso 0.12.4 against 0.12.3

The published gateway images of both releases ran on one droplet in one run, 3 times each in turn (0.12.4, 0.12.3, 0.12.3, 0.12.4, 0.12.4, 0.12.3), each run on fresh databases. The table shows the median of each release's runs and, in brackets, the lowest and the highest. A change is a regression when it is more than 10 % worse, larger than either release's runs differ among themselves, and every run of 0.12.4 is worse than every run of 0.12.3. The time to first byte isn't judged where the machine was at least 95 % busy with both releases: it then says how long work waits for a processor.

| | |
| --- | --- |
| Builds | 0.12.4 at `1654bfefe2f6`, 0.12.3 at `5ebe1487033a`, dist profile |
| Images | 0.12.4 `ghcr.io/logicplanes/kaeso-gateway@sha256:86ffa69e036c39a3b0a22d577d4f79dc8a4ad57b6c4b5d86497c78f1946bfb3c`, 0.12.3 `ghcr.io/logicplanes/kaeso-gateway@sha256:51ba9424331d526ae4d17d0a3ebfc7f2b85e0c609084cee2412546ce2767e61d` |
| Load | one `kaeso-bench` for both, at `1654bfefe2f6` |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.12.3 | 0.12.4 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 5,337 (5,282 to 5,496) | 5,261 (5,226 to 5,364) | −1.4 % |  |
| Baseline | Overhead p50 | 77 µs (75 µs to 78 µs) | 77 µs (77 µs to 78 µs) | ±0.0 % |  |
| Baseline | Overhead p99 | 1.75 ms (1.57 ms to 2.08 ms) | 1.91 ms (1.58 ms to 2.06 ms) | +9.6 % |  |
| Baseline | Added latency p50 | 8.66 ms (8.42 ms to 8.72 ms) | 8.70 ms (8.69 ms to 8.88 ms) | +0.5 % |  |
| Baseline | Gateway CPU per request | 430 µs (416 µs to 434 µs) | 432 µs (430 µs to 434 µs) | +0.5 % |  |
| 100 streams | Overhead p50 | 107 µs (107 µs to 112 µs) | 113 µs (102 µs to 117 µs) | +5.6 % |  |
| 100 streams | Added time to first byte p50, all open | 662 µs (648 µs to 681 µs) | 649 µs (648 µs to 667 µs) | −2.0 % |  |
| 100 streams | Machine busy, all open | 13.7 % (13.7 % to 14.1 %) | 13.9 % (13.4 % to 14.0 %) | +0.9 % |  |
| 100 streams | Gateway CPU per stream | 14.4 ms (14.3 ms to 14.7 ms) | 14.8 ms (13.7 ms to 14.8 ms) | +2.8 % |  |
| 100 streams | Memory per open stream | -4.5 KiB (-7.3 KiB to 119.6 KiB) | 35.7 KiB (-19.7 KiB to 84.2 KiB) | +889.4 % |  |
| 100 streams | Peak memory | 95.8 MiB (95.6 MiB to 98.6 MiB) | 97.3 MiB (95.8 MiB to 99.1 MiB) | +1.5 % |  |
| 1,000 streams | Overhead p50 | 104 µs (100 µs to 106 µs) | 104 µs (101 µs to 106 µs) | ±0.0 % |  |
| 1,000 streams | Added time to first byte p50, all open | 702 µs (672 µs to 752 µs) | 712 µs (693 µs to 720 µs) | +1.4 % |  |
| 1,000 streams | Machine busy, all open | 33.6 % (33.5 % to 33.8 %) | 34.8 % (33.1 % to 35.0 %) | +3.6 % |  |
| 1,000 streams | Gateway CPU per stream | 6.34 ms (6.26 ms to 6.45 ms) | 6.39 ms (6.25 ms to 6.59 ms) | +0.8 % |  |
| 1,000 streams | Memory per open stream | 73.1 KiB (72.1 KiB to 74.0 KiB) | 72.9 KiB (64.4 KiB to 75.9 KiB) | −0.3 % |  |
| 1,000 streams | Peak memory | 169.0 MiB (168.1 MiB to 172.9 MiB) | 170.7 MiB (170.3 MiB to 170.9 MiB) | +1.0 % |  |
| 2,500 streams | Overhead p50 | 103 µs (100 µs to 106 µs) | 103 µs (100 µs to 104 µs) | ±0.0 % |  |
| 2,500 streams | Added time to first byte p50, all open | 1.09 ms (1.08 ms to 1.20 ms) | 1.19 ms (1.09 ms to 1.23 ms) | +9.1 % |  |
| 2,500 streams | Machine busy, all open | 65.0 % (63.3 % to 66.6 %) | 64.2 % (63.2 % to 66.4 %) | −1.3 % |  |
| 2,500 streams | Gateway CPU per stream | 5.66 ms (5.56 ms to 5.82 ms) | 5.69 ms (5.62 ms to 5.79 ms) | +0.5 % |  |
| 2,500 streams | Memory per open stream | 70.5 KiB (70.2 KiB to 73.5 KiB) | 70.7 KiB (70.6 KiB to 74.1 KiB) | +0.2 % |  |
| 2,500 streams | Peak memory | 297.5 MiB (292.5 MiB to 298.6 MiB) | 295.1 MiB (293.7 MiB to 295.1 MiB) | −0.8 % |  |
| 5,000 streams | Overhead p50 | 106 µs (103 µs to 108 µs) | 108 µs (105 µs to 109 µs) | +1.9 % |  |
| 5,000 streams | Added time to first byte p50, all open | 48.1 ms (45.6 ms to 61.2 ms) | 45.7 ms (42.8 ms to 53.2 ms) | −4.8 % | machine full, not judged |
| 5,000 streams | Machine busy, all open | 99.1 % (99.1 % to 99.4 %) | 98.9 % (98.8 % to 98.9 %) | −0.2 % |  |
| 5,000 streams | Gateway CPU per stream | 5.33 ms (5.31 ms to 5.35 ms) | 5.35 ms (5.34 ms to 5.39 ms) | +0.3 % |  |
| 5,000 streams | Memory per open stream | 73.5 KiB (73.4 KiB to 75.6 KiB) | 75.0 KiB (73.8 KiB to 75.4 KiB) | +2.1 % |  |
| 5,000 streams | Peak memory | 487.2 MiB (486.6 MiB to 487.4 MiB) | 487.2 MiB (483.9 MiB to 491.4 MiB) | +0.0 % |  |
| Cancellation | Disconnect to upstream closed p50 | 556 µs (551 µs to 604 µs) | 554 µs (525 µs to 564 µs) | −0.4 % |  |
| Cancellation | Disconnect to upstream closed p99 | 2.79 ms (2.48 ms to 2.90 ms) | 1.91 ms (1.71 ms to 1.96 ms) | −31.5 % |  |
| Slow clients | Growth per stream | 100.8 KiB (98.6 KiB to 101.5 KiB) | 102.2 KiB (100.3 KiB to 107.8 KiB) | +1.4 % |  |
| Slow clients | Overhead p50 | 100 µs (98 µs to 103 µs) | 102 µs (98 µs to 103 µs) | +2.0 % |  |
| Mixed | Requests/s | 3,034 (3,016 to 3,064) | 3,048 (2,791 to 3,062) | +0.5 % |  |
| Mixed | Overhead p99 | 1.51 ms (1.49 ms to 1.58 ms) | 1.65 ms (1.61 ms to 1.79 ms) | +9.2 % |  |
| MCP portal | Calls/s | 7,715 (7,650 to 7,838) | 7,677 (7,534 to 7,747) | −0.5 % |  |
| MCP portal | Overhead p50 | 41 µs (41 µs to 41 µs) | 41 µs (40 µs to 42 µs) | ±0.0 % |  |
| MCP portal | Gateway CPU per call | 217 µs (216 µs to 219 µs) | 219 µs (216 µs to 225 µs) | +1.1 % |  |
| Agent session | Overhead p50, back to back | 725 µs (717 µs to 733 µs) | 740 µs (733 µs to 746 µs) | +2.1 % |  |
| Agent session | Overhead p50, paced | 787 µs (786 µs to 788 µs) | 788 µs (782 µs to 793 µs) | +0.1 % |  |
| Agent session | Overhead p50, after a pause | 888 µs (878 µs to 936 µs) | 907 µs (874 µs to 998 µs) | +2.1 % |  |
| Agent session | Overhead p50, late turn | 21.4 ms (20.9 ms to 22.4 ms) | 21.7 ms (21.0 ms to 21.7 ms) | +1.5 % |  |
| Built-in rules | Scanned | 49.9 MiB/s (48.7 MiB/s to 52.7 MiB/s) | 52.3 MiB/s (51.1 MiB/s to 52.5 MiB/s) | +4.8 % |  |

No regression past 10 %.

Not judged, because both releases filled the machine: 5,000 streams: Added time to first byte p50, all open (−4.8 %).

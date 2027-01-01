## Kaeso 0.12.6 against 0.12.5

The published gateway images of both releases ran on one droplet in one run, 3 times each in turn (0.12.6, 0.12.5, 0.12.5, 0.12.6, 0.12.6, 0.12.5), each run on fresh databases. The table shows the median of each release's runs and, in brackets, the lowest and the highest. A change is a regression when it is more than 10 % worse, larger than either release's runs differ among themselves, and every run of 0.12.6 is worse than every run of 0.12.5. The time to first byte isn't judged where the machine was at least 95 % busy with both releases: it then says how long work waits for a processor.

| | |
| --- | --- |
| Builds | 0.12.6 at `f1158f4c81aa`, 0.12.5 at `ffa0faa83cc7`, dist profile |
| Images | 0.12.6 `ghcr.io/logicplanes/kaeso-gateway@sha256:ad5da56e4f350b13d0820852ae12f6e4d3e9c00af749322104ffac51f12d3592`, 0.12.5 `ghcr.io/logicplanes/kaeso-gateway@sha256:1f1d063bcde63ba90681e28beb286c706827877d78934ce0542193481f7de57b` |
| Load | one `kaeso-bench` for both, at `f1158f4c81aa` |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.12.5 | 0.12.6 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 5,535 (5,490 to 5,602) | 5,683 (5,271 to 5,802) | +2.7 % |  |
| Baseline | Overhead p50 | 73 µs (73 µs to 74 µs) | 72 µs (71 µs to 73 µs) | −1.4 % |  |
| Baseline | Overhead p99 | 1.74 ms (1.71 ms to 1.96 ms) | 1.78 ms (1.75 ms to 2.06 ms) | +2.1 % |  |
| Baseline | Added latency p50 | 8.48 ms (8.37 ms to 8.52 ms) | 8.15 ms (8.07 ms to 8.33 ms) | −3.8 % |  |
| Baseline | Gateway CPU per request | 410 µs (408 µs to 411 µs) | 396 µs (396 µs to 409 µs) | −3.4 % |  |
| 100 streams | Overhead p50 | 106 µs (92 µs to 111 µs) | 101 µs (97 µs to 107 µs) | −4.7 % |  |
| 100 streams | Added time to first byte p50, all open | 617 µs (605 µs to 627 µs) | 591 µs (556 µs to 612 µs) | −4.2 % |  |
| 100 streams | Machine busy, all open | 13.1 % (12.3 % to 15.3 %) | 12.5 % (12.1 % to 13.0 %) | −4.4 % |  |
| 100 streams | Gateway CPU per stream | 13.8 ms (13.0 ms to 13.9 ms) | 13.1 ms (12.5 ms to 13.4 ms) | −5.1 % |  |
| 100 streams | Memory per open stream | 78.9 KiB (-4.5 KiB to 96.2 KiB) | 75.1 KiB (70.9 KiB to 85.8 KiB) | −4.9 % |  |
| 100 streams | Peak memory | 94.9 MiB (93.0 MiB to 95.5 MiB) | 98.4 MiB (93.6 MiB to 98.8 MiB) | +3.7 % |  |
| 1,000 streams | Overhead p50 | 98 µs (97 µs to 100 µs) | 98 µs (96 µs to 98 µs) | ±0.0 % |  |
| 1,000 streams | Added time to first byte p50, all open | 664 µs (652 µs to 665 µs) | 645 µs (588 µs to 653 µs) | −2.9 % |  |
| 1,000 streams | Machine busy, all open | 32.4 % (31.9 % to 32.5 %) | 33.2 % (33.0 % to 33.3 %) | +2.5 % |  |
| 1,000 streams | Gateway CPU per stream | 6.12 ms (6.12 ms to 6.13 ms) | 6.14 ms (6.08 ms to 6.19 ms) | +0.3 % |  |
| 1,000 streams | Memory per open stream | 73.4 KiB (70.9 KiB to 73.9 KiB) | 72.3 KiB (62.9 KiB to 73.1 KiB) | −1.5 % |  |
| 1,000 streams | Peak memory | 169.6 MiB (169.6 MiB to 175.4 MiB) | 171.7 MiB (170.2 MiB to 174.5 MiB) | +1.2 % |  |
| 2,500 streams | Overhead p50 | 99 µs (97 µs to 101 µs) | 99 µs (97 µs to 101 µs) | ±0.0 % |  |
| 2,500 streams | Added time to first byte p50, all open | 1.08 ms (1.06 ms to 1.08 ms) | 1.02 ms (880 µs to 1.03 ms) | −5.2 % |  |
| 2,500 streams | Machine busy, all open | 63.4 % (63.2 % to 63.5 %) | 62.9 % (61.2 % to 63.0 %) | −0.7 % |  |
| 2,500 streams | Gateway CPU per stream | 5.56 ms (5.56 ms to 5.62 ms) | 5.52 ms (5.36 ms to 5.56 ms) | −0.6 % |  |
| 2,500 streams | Memory per open stream | 71.0 KiB (70.7 KiB to 74.5 KiB) | 70.4 KiB (70.2 KiB to 73.8 KiB) | −0.8 % |  |
| 2,500 streams | Peak memory | 297.1 MiB (296.4 MiB to 297.6 MiB) | 296.7 MiB (295.9 MiB to 298.1 MiB) | −0.1 % |  |
| 5,000 streams | Overhead p50 | 101 µs (101 µs to 104 µs) | 103 µs (102 µs to 106 µs) | +2.0 % |  |
| 5,000 streams | Added time to first byte p50, all open | 50.5 ms (44.7 ms to 55.9 ms) | 53.7 ms (38.7 ms to 54.3 ms) | +6.4 % | machine full, not judged |
| 5,000 streams | Machine busy, all open | 99.4 % (99.1 % to 99.4 %) | 98.9 % (98.5 % to 99.1 %) | −0.5 % |  |
| 5,000 streams | Gateway CPU per stream | 5.30 ms (5.28 ms to 5.32 ms) | 5.27 ms (5.20 ms to 5.32 ms) | −0.5 % |  |
| 5,000 streams | Memory per open stream | 73.8 KiB (73.7 KiB to 74.1 KiB) | 74.2 KiB (73.6 KiB to 75.7 KiB) | +0.6 % |  |
| 5,000 streams | Peak memory | 492.1 MiB (487.6 MiB to 492.8 MiB) | 492.7 MiB (489.1 MiB to 498.5 MiB) | +0.1 % |  |
| Cancellation | Disconnect to upstream closed p50 | 506 µs (501 µs to 525 µs) | 513 µs (500 µs to 513 µs) | +1.4 % |  |
| Cancellation | Disconnect to upstream closed p99 | 2.49 ms (2.41 ms to 2.50 ms) | 1.86 ms (1.60 ms to 2.02 ms) | −25.2 % |  |
| Slow clients | Growth per stream | 102.6 KiB (101.0 KiB to 102.9 KiB) | 102.3 KiB (102.1 KiB to 102.7 KiB) | −0.3 % |  |
| Slow clients | Overhead p50 | 97 µs (95 µs to 98 µs) | 97 µs (95 µs to 97 µs) | ±0.0 % |  |
| Mixed | Requests/s | 3,181 (3,121 to 3,218) | 3,146 (3,108 to 3,295) | −1.1 % |  |
| Mixed | Overhead p99 | 1.54 ms (1.48 ms to 1.67 ms) | 1.50 ms (1.32 ms to 1.50 ms) | −3.2 % |  |
| MCP portal | Calls/s | 8,115 (8,096 to 8,183) | 8,079 (7,914 to 8,117) | −0.4 % |  |
| MCP portal | Overhead p50 | 39 µs (38 µs to 39 µs) | 39 µs (39 µs to 39 µs) | ±0.0 % |  |
| MCP portal | Gateway CPU per call | 206 µs (206 µs to 207 µs) | 209 µs (207 µs to 213 µs) | +1.5 % |  |
| Agent session | Overhead p50, back to back | 661 µs (654 µs to 665 µs) | 648 µs (639 µs to 652 µs) | −2.0 % |  |
| Agent session | Overhead p50, paced | 731 µs (729 µs to 746 µs) | 747 µs (735 µs to 749 µs) | +2.2 % |  |
| Agent session | Overhead p50, after a pause | 866 µs (854 µs to 875 µs) | 882 µs (840 µs to 913 µs) | +1.8 % |  |
| Agent session | Overhead p50, late turn | 18.3 ms (17.6 ms to 20.2 ms) | 18.4 ms (18.3 ms to 18.6 ms) | +0.7 % |  |
| Built-in rules | Scanned | 56.1 MiB/s (54.9 MiB/s to 57.5 MiB/s) | 59.1 MiB/s (57.4 MiB/s to 59.2 MiB/s) | +5.4 % |  |

No regression past 10 %.

Not judged, because both releases filled the machine: 5,000 streams: Added time to first byte p50, all open (+6.4 %).

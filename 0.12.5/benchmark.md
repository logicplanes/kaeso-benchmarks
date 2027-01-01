## Kaeso 0.12.5 against 0.12.4

The published gateway images of both releases ran on one droplet in one run, 3 times each in turn (0.12.5, 0.12.4, 0.12.4, 0.12.5, 0.12.5, 0.12.4), each run on fresh databases. The table shows the median of each release's runs and, in brackets, the lowest and the highest. A change is a regression when it is more than 10 % worse, larger than either release's runs differ among themselves, and every run of 0.12.5 is worse than every run of 0.12.4. The time to first byte isn't judged where the machine was at least 95 % busy with both releases: it then says how long work waits for a processor.

| | |
| --- | --- |
| Builds | 0.12.5 at `ffa0faa83cc7`, 0.12.4 at `1654bfefe2f6`, dist profile |
| Images | 0.12.5 `ghcr.io/logicplanes/kaeso-gateway@sha256:1f1d063bcde63ba90681e28beb286c706827877d78934ce0542193481f7de57b`, 0.12.4 `ghcr.io/logicplanes/kaeso-gateway@sha256:86ffa69e036c39a3b0a22d577d4f79dc8a4ad57b6c4b5d86497c78f1946bfb3c` |
| Load | one `kaeso-bench` for both, at `ffa0faa83cc7` |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.12.4 | 0.12.5 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 6,232 (6,035 to 6,236) | 6,218 (6,153 to 6,280) | −0.2 % |  |
| Baseline | Overhead p50 | 70 µs (69 µs to 70 µs) | 71 µs (70 µs to 72 µs) | +1.4 % |  |
| Baseline | Overhead p99 | 1.49 ms (1.48 ms to 1.49 ms) | 1.51 ms (1.48 ms to 1.54 ms) | +1.4 % |  |
| Baseline | Added latency p50 | 7.71 ms (7.71 ms to 8.03 ms) | 7.71 ms (7.53 ms to 7.79 ms) | −0.1 % |  |
| Baseline | Gateway CPU per request | 378 µs (372 µs to 382 µs) | 379 µs (371 µs to 380 µs) | +0.3 % |  |
| 100 streams | Overhead p50 | 103 µs (100 µs to 105 µs) | 98 µs (92 µs to 99 µs) | −4.9 % |  |
| 100 streams | Added time to first byte p50, all open | 595 µs (583 µs to 618 µs) | 599 µs (589 µs to 602 µs) | +0.7 % |  |
| 100 streams | Machine busy, all open | 10.9 % (10.5 % to 11.0 %) | 11.0 % (10.5 % to 11.1 %) | +0.6 % |  |
| 100 streams | Gateway CPU per stream | 12.2 ms (11.8 ms to 12.7 ms) | 11.8 ms (11.7 ms to 12.5 ms) | −3.3 % |  |
| 100 streams | Memory per open stream | 24.2 KiB (7.6 KiB to 82.0 KiB) | 15.7 KiB (11.0 KiB to 82.1 KiB) | −35.1 % |  |
| 100 streams | Peak memory | 96.8 MiB (96.1 MiB to 97.8 MiB) | 97.8 MiB (96.7 MiB to 99.2 MiB) | +1.1 % |  |
| 1,000 streams | Overhead p50 | 93 µs (90 µs to 95 µs) | 94 µs (93 µs to 97 µs) | +1.1 % |  |
| 1,000 streams | Added time to first byte p50, all open | 631 µs (616 µs to 650 µs) | 644 µs (633 µs to 658 µs) | +2.0 % |  |
| 1,000 streams | Machine busy, all open | 27.4 % (27.0 % to 27.5 %) | 27.7 % (26.8 % to 28.2 %) | +1.2 % |  |
| 1,000 streams | Gateway CPU per stream | 5.35 ms (5.18 ms to 5.41 ms) | 5.34 ms (5.21 ms to 5.48 ms) | −0.2 % |  |
| 1,000 streams | Memory per open stream | 63.9 KiB (63.1 KiB to 71.3 KiB) | 63.8 KiB (63.6 KiB to 64.1 KiB) | −0.2 % |  |
| 1,000 streams | Peak memory | 167.5 MiB (165.5 MiB to 176.1 MiB) | 171.9 MiB (167.1 MiB to 172.9 MiB) | +2.7 % |  |
| 2,500 streams | Overhead p50 | 94 µs (89 µs to 94 µs) | 96 µs (93 µs to 96 µs) | +2.1 % |  |
| 2,500 streams | Added time to first byte p50, all open | 869 µs (839 µs to 883 µs) | 861 µs (829 µs to 924 µs) | −1.0 % |  |
| 2,500 streams | Machine busy, all open | 53.3 % (51.9 % to 53.5 %) | 53.5 % (51.2 % to 54.3 %) | +0.5 % |  |
| 2,500 streams | Gateway CPU per stream | 4.78 ms (4.70 ms to 4.88 ms) | 4.76 ms (4.65 ms to 4.88 ms) | −0.3 % |  |
| 2,500 streams | Memory per open stream | 73.9 KiB (70.9 KiB to 74.3 KiB) | 70.5 KiB (70.4 KiB to 70.9 KiB) | −4.7 % |  |
| 2,500 streams | Peak memory | 295.3 MiB (288.5 MiB to 296.8 MiB) | 298.1 MiB (288.6 MiB to 298.5 MiB) | +1.0 % |  |
| 5,000 streams | Overhead p50 | 94 µs (93 µs to 95 µs) | 98 µs (95 µs to 100 µs) | +4.3 % |  |
| 5,000 streams | Added time to first byte p50, all open | 6.88 ms (4.72 ms to 7.10 ms) | 6.50 ms (4.54 ms to 7.47 ms) | −5.5 % | machine full, not judged |
| 5,000 streams | Machine busy, all open | 96.3 % (94.1 % to 96.8 %) | 96.5 % (94.2 % to 96.7 %) | +0.2 % |  |
| 5,000 streams | Gateway CPU per stream | 4.85 ms (4.72 ms to 4.89 ms) | 4.89 ms (4.71 ms to 4.91 ms) | +0.8 % |  |
| 5,000 streams | Memory per open stream | 74.4 KiB (74.1 KiB to 75.6 KiB) | 75.6 KiB (74.3 KiB to 75.7 KiB) | +1.6 % |  |
| 5,000 streams | Peak memory | 484.4 MiB (482.2 MiB to 495.8 MiB) | 494.4 MiB (486.2 MiB to 494.9 MiB) | +2.1 % |  |
| Cancellation | Disconnect to upstream closed p50 | 455 µs (434 µs to 467 µs) | 483 µs (439 µs to 489 µs) | +6.0 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.29 ms (1.05 ms to 1.38 ms) | 1.78 ms (1.05 ms to 2.03 ms) | +37.3 % |  |
| Slow clients | Growth per stream | 100.8 KiB (99.6 KiB to 100.9 KiB) | 100.8 KiB (100.7 KiB to 100.9 KiB) | +0.0 % |  |
| Slow clients | Overhead p50 | 89 µs (87 µs to 93 µs) | 96 µs (94 µs to 97 µs) | +7.9 % |  |
| Mixed | Requests/s | 3,823 (3,685 to 3,934) | 3,770 (3,653 to 3,838) | −1.4 % |  |
| Mixed | Overhead p99 | 1.22 ms (1.18 ms to 1.22 ms) | 1.28 ms (1.27 ms to 1.38 ms) | +5.4 % |  |
| MCP portal | Calls/s | 9,357 (9,170 to 9,411) | 9,429 (9,405 to 9,459) | +0.8 % |  |
| MCP portal | Overhead p50 | 38 µs (38 µs to 38 µs) | 38 µs (37 µs to 38 µs) | ±0.0 % |  |
| MCP portal | Gateway CPU per call | 191 µs (187 µs to 192 µs) | 188 µs (187 µs to 189 µs) | −1.8 % |  |
| Agent session | Overhead p50, back to back | 599 µs (583 µs to 600 µs) | 602 µs (591 µs to 608 µs) | +0.5 % |  |
| Agent session | Overhead p50, paced | 700 µs (696 µs to 704 µs) | 703 µs (698 µs to 710 µs) | +0.4 % |  |
| Agent session | Overhead p50, after a pause | 847 µs (838 µs to 905 µs) | 855 µs (808 µs to 959 µs) | +0.9 % |  |
| Agent session | Overhead p50, late turn | 17.1 ms (17.1 ms to 17.2 ms) | 17.1 ms (17.1 ms to 17.5 ms) | −0.0 % |  |
| Built-in rules | Scanned | 64.9 MiB/s (64.5 MiB/s to 67.3 MiB/s) | 67.4 MiB/s (65.6 MiB/s to 68.6 MiB/s) | +3.8 % |  |

No regression past 10 %.

Not judged, because both releases filled the machine: 5,000 streams: Added time to first byte p50, all open (−5.5 %).

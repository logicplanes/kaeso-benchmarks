## Kaeso 0.12.7 against 0.12.6

The published gateway images of both releases ran on one droplet in one run, 3 times each in turn (0.12.7, 0.12.6, 0.12.6, 0.12.7, 0.12.7, 0.12.6), each run on fresh databases. The table shows the median of each release's runs and, in brackets, the lowest and the highest. A change is a regression when it is more than 10 % worse, larger than either release's runs differ among themselves, and every run of 0.12.7 is worse than every run of 0.12.6. The time to first byte isn't judged where the machine was at least 95 % busy with both releases: it then says how long work waits for a processor.

| | |
| --- | --- |
| Builds | 0.12.7 at `2f4354636c4e`, 0.12.6 at `f1158f4c81aa`, dist profile |
| Images | 0.12.7 `ghcr.io/logicplanes/kaeso-gateway@sha256:ee630b59389b7bd38480e8a1eed5c9388001a86f9be6ee2aa3badaea329b2512`, 0.12.6 `ghcr.io/logicplanes/kaeso-gateway@sha256:ad5da56e4f350b13d0820852ae12f6e4d3e9c00af749322104ffac51f12d3592` |
| Load | one `kaeso-bench` for both, at `2f4354636c4e` |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.12.6 | 0.12.7 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 5,905 (5,807 to 5,961) | 5,916 (5,561 to 5,925) | +0.2 % |  |
| Baseline | Overhead p50 | 70 µs (70 µs to 71 µs) | 71 µs (71 µs to 73 µs) | +1.4 % |  |
| Baseline | Overhead p99 | 1.69 ms (1.61 ms to 1.89 ms) | 1.61 ms (1.43 ms to 1.82 ms) | −4.6 % |  |
| Baseline | Added latency p50 | 7.91 ms (7.67 ms to 8.01 ms) | 7.81 ms (7.65 ms to 7.84 ms) | −1.3 % |  |
| Baseline | Gateway CPU per request | 389 µs (385 µs to 390 µs) | 393 µs (388 µs to 405 µs) | +0.9 % |  |
| 100 streams | Overhead p50 | 101 µs (101 µs to 109 µs) | 110 µs (98 µs to 113 µs) | +8.9 % |  |
| 100 streams | Added time to first byte p50, all open | 530 µs (504 µs to 553 µs) | 526 µs (512 µs to 609 µs) | −0.9 % |  |
| 100 streams | Machine busy, all open | 13.5 % (12.6 % to 14.4 %) | 12.0 % (11.9 % to 12.6 %) | −11.4 % |  |
| 100 streams | Gateway CPU per stream | 12.5 ms (12.3 ms to 12.9 ms) | 12.7 ms (12.2 ms to 13.5 ms) | +1.6 % |  |
| 100 streams | Memory per open stream | 77.9 KiB (46.4 KiB to 124.4 KiB) | 94.9 KiB (73.3 KiB to 103.7 KiB) | +21.8 % |  |
| 100 streams | Peak memory | 100.5 MiB (97.8 MiB to 100.6 MiB) | 97.6 MiB (96.7 MiB to 98.5 MiB) | −2.8 % |  |
| 1,000 streams | Overhead p50 | 95 µs (95 µs to 96 µs) | 95 µs (95 µs to 99 µs) | ±0.0 % |  |
| 1,000 streams | Added time to first byte p50, all open | 577 µs (556 µs to 600 µs) | 585 µs (559 µs to 646 µs) | +1.2 % |  |
| 1,000 streams | Machine busy, all open | 31.6 % (31.3 % to 32.0 %) | 32.3 % (31.6 % to 32.6 %) | +2.1 % |  |
| 1,000 streams | Gateway CPU per stream | 5.91 ms (5.85 ms to 5.95 ms) | 5.87 ms (5.85 ms to 6.12 ms) | −0.7 % |  |
| 1,000 streams | Memory per open stream | 63.0 KiB (62.7 KiB to 72.3 KiB) | 72.7 KiB (63.4 KiB to 73.1 KiB) | +15.4 % |  |
| 1,000 streams | Peak memory | 172.0 MiB (171.1 MiB to 173.8 MiB) | 170.5 MiB (170.4 MiB to 172.1 MiB) | −0.9 % |  |
| 2,500 streams | Overhead p50 | 97 µs (97 µs to 97 µs) | 97 µs (96 µs to 100 µs) | ±0.0 % |  |
| 2,500 streams | Added time to first byte p50, all open | 880 µs (853 µs to 909 µs) | 954 µs (899 µs to 1.07 ms) | +8.4 % |  |
| 2,500 streams | Machine busy, all open | 60.5 % (59.9 % to 60.8 %) | 60.5 % (60.3 % to 62.7 %) | −0.1 % |  |
| 2,500 streams | Gateway CPU per stream | 5.36 ms (5.36 ms to 5.38 ms) | 5.37 ms (5.32 ms to 5.50 ms) | +0.1 % |  |
| 2,500 streams | Memory per open stream | 70.8 KiB (70.4 KiB to 71.1 KiB) | 73.8 KiB (70.3 KiB to 74.8 KiB) | +4.2 % |  |
| 2,500 streams | Peak memory | 297.1 MiB (295.4 MiB to 297.8 MiB) | 295.3 MiB (291.7 MiB to 295.4 MiB) | −0.6 % |  |
| 5,000 streams | Overhead p50 | 100 µs (98 µs to 102 µs) | 101 µs (100 µs to 105 µs) | +1.0 % |  |
| 5,000 streams | Added time to first byte p50, all open | 36.4 ms (30.8 ms to 43.0 ms) | 27.0 ms (21.3 ms to 32.2 ms) | −25.8 % | machine full, not judged |
| 5,000 streams | Machine busy, all open | 99.2 % (99.2 % to 99.4 %) | 99.3 % (98.9 % to 99.3 %) | +0.1 % |  |
| 5,000 streams | Gateway CPU per stream | 5.24 ms (5.22 ms to 5.24 ms) | 5.25 ms (5.20 ms to 5.29 ms) | +0.2 % |  |
| 5,000 streams | Memory per open stream | 73.7 KiB (73.5 KiB to 75.6 KiB) | 73.6 KiB (73.6 KiB to 74.0 KiB) | −0.1 % |  |
| 5,000 streams | Peak memory | 491.2 MiB (481.1 MiB to 491.3 MiB) | 492.7 MiB (492.2 MiB to 494.2 MiB) | +0.3 % |  |
| Cancellation | Disconnect to upstream closed p50 | 489 µs (488 µs to 531 µs) | 474 µs (465 µs to 528 µs) | −3.1 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.70 ms (1.70 ms to 1.81 ms) | 1.41 ms (1.20 ms to 1.74 ms) | −17.3 % |  |
| Slow clients | Growth per stream | 99.4 KiB (98.7 KiB to 101.0 KiB) | 99.5 KiB (99.0 KiB to 100.5 KiB) | +0.1 % |  |
| Slow clients | Overhead p50 | 97 µs (94 µs to 97 µs) | 98 µs (98 µs to 98 µs) | +1.0 % |  |
| Mixed | Requests/s | 3,386 (3,298 to 3,406) | 3,223 (3,203 to 3,391) | −4.8 % |  |
| Mixed | Overhead p99 | 1.36 ms (1.31 ms to 1.40 ms) | 1.49 ms (1.36 ms to 1.58 ms) | +9.4 % |  |
| MCP portal | Calls/s | 8,224 (8,201 to 8,225) | 8,199 (8,082 to 8,238) | −0.3 % |  |
| MCP portal | Overhead p50 | 38 µs (38 µs to 38 µs) | 39 µs (38 µs to 39 µs) | +2.6 % |  |
| MCP portal | Gateway CPU per call | 203 µs (201 µs to 203 µs) | 206 µs (204 µs to 207 µs) | +1.4 % |  |
| Agent session | Overhead p50, back to back | 626 µs (614 µs to 644 µs) | 645 µs (605 µs to 659 µs) | +3.0 % |  |
| Agent session | Overhead p50, paced | 738 µs (731 µs to 738 µs) | 726 µs (722 µs to 754 µs) | −1.6 % |  |
| Agent session | Overhead p50, after a pause | 838 µs (774 µs to 863 µs) | 807 µs (806 µs to 825 µs) | −3.7 % |  |
| Agent session | Overhead p50, late turn | 18.7 ms (17.4 ms to 19.2 ms) | 18.4 ms (18.1 ms to 19.0 ms) | −1.7 % |  |
| Built-in rules | Scanned | 58.4 MiB/s (54.9 MiB/s to 60.5 MiB/s) | 63.4 MiB/s (58.6 MiB/s to 64.2 MiB/s) | +8.7 % |  |

No regression past 10 %.

Not judged, because both releases filled the machine: 5,000 streams: Added time to first byte p50, all open (−25.8 %).

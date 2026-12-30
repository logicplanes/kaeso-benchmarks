## Kaeso 0.12.1 against 0.12.0

The published gateway images of both releases ran on one droplet in one run, 3 times each in turn (0.12.1, 0.12.0, 0.12.0, 0.12.1, 0.12.1, 0.12.0), each run on fresh databases. The table shows the median of each release's runs and, in brackets, the lowest and the highest. A change is a regression when it is more than 10 % worse, larger than either release's runs differ among themselves, and every run of 0.12.1 is worse than every run of 0.12.0. The time to first byte isn't judged where the machine was at least 95 % busy with both releases: it then says how long work waits for a processor.

| | |
| --- | --- |
| Builds | 0.12.1 at `ee555b9dfe58`, 0.12.0 at `b945b37a2552`, dist profile |
| Images | 0.12.1 `ghcr.io/logicplanes/kaeso-gateway@sha256:dc1f34bd834fa5aa0b93bcf2f4c8d7c80e5680c07f1a54440b0621decedaf3d1`, 0.12.0 `ghcr.io/logicplanes/kaeso-gateway@sha256:9dc5ef7280d9e3f99f0df7a8e10789ea03730894d7e3284cb6dab5f356ae055b` |
| Load | one `kaeso-bench` for both, at `ee555b9dfe58` |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.12.0 | 0.12.1 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 5,158 (5,156 to 5,194) | 5,392 (5,317 to 5,734) | +4.5 % |  |
| Baseline | Overhead p50 | 79 µs (78 µs to 80 µs) | 78 µs (74 µs to 79 µs) | −1.3 % |  |
| Baseline | Overhead p99 | 1.81 ms (1.65 ms to 1.84 ms) | 1.77 ms (1.64 ms to 1.80 ms) | −2.1 % |  |
| Baseline | Added latency p50 | 9.29 ms (9.11 ms to 9.29 ms) | 8.77 ms (8.52 ms to 8.97 ms) | −5.6 % |  |
| Baseline | Gateway CPU per request | 470 µs (463 µs to 475 µs) | 446 µs (414 µs to 448 µs) | −5.0 % |  |
| 100 streams | Overhead p50 | 103 µs (95 µs to 106 µs) | 99 µs (97 µs to 104 µs) | −3.9 % |  |
| 100 streams | Added time to first byte p50, all open | 680 µs (675 µs to 698 µs) | 674 µs (607 µs to 691 µs) | −0.9 % |  |
| 100 streams | Machine busy, all open | 12.6 % (12.4 % to 13.0 %) | 13.0 % (10.9 % to 14.6 %) | +3.4 % |  |
| 100 streams | Gateway CPU per stream | 14.5 ms (14.4 ms to 14.5 ms) | 13.7 ms (12.5 ms to 14.6 ms) | −5.5 % |  |
| 100 streams | Memory per open stream | 104.0 KiB (39.6 KiB to 122.8 KiB) | 24.6 KiB (-4.5 KiB to 80.1 KiB) | −76.3 % |  |
| 100 streams | Peak memory | 94.6 MiB (93.6 MiB to 95.6 MiB) | 95.0 MiB (93.0 MiB to 96.9 MiB) | +0.4 % |  |
| 1,000 streams | Overhead p50 | 105 µs (105 µs to 107 µs) | 101 µs (96 µs to 102 µs) | −3.8 % |  |
| 1,000 streams | Added time to first byte p50, all open | 731 µs (726 µs to 735 µs) | 722 µs (693 µs to 731 µs) | −1.2 % |  |
| 1,000 streams | Machine busy, all open | 31.8 % (31.6 % to 32.4 %) | 31.7 % (30.9 % to 31.7 %) | −0.3 % |  |
| 1,000 streams | Gateway CPU per stream | 6.05 ms (6.01 ms to 6.08 ms) | 5.96 ms (5.57 ms to 6.08 ms) | −1.5 % |  |
| 1,000 streams | Memory per open stream | 64.8 KiB (64.8 KiB to 73.3 KiB) | 70.6 KiB (67.0 KiB to 72.2 KiB) | +8.9 % |  |
| 1,000 streams | Peak memory | 171.2 MiB (170.5 MiB to 172.0 MiB) | 170.6 MiB (169.2 MiB to 175.6 MiB) | −0.3 % |  |
| 2,500 streams | Overhead p50 | 107 µs (107 µs to 108 µs) | 104 µs (96 µs to 105 µs) | −2.8 % |  |
| 2,500 streams | Added time to first byte p50, all open | 1.06 ms (1.04 ms to 1.13 ms) | 949 µs (941 µs to 1.03 ms) | −10.3 % |  |
| 2,500 streams | Machine busy, all open | 59.4 % (59.0 % to 59.8 %) | 59.1 % (55.4 % to 59.5 %) | −0.4 % |  |
| 2,500 streams | Gateway CPU per stream | 5.46 ms (5.42 ms to 5.48 ms) | 5.40 ms (5.01 ms to 5.40 ms) | −1.0 % |  |
| 2,500 streams | Memory per open stream | 71.3 KiB (70.8 KiB to 73.8 KiB) | 71.0 KiB (71.0 KiB to 71.1 KiB) | −0.4 % |  |
| 2,500 streams | Peak memory | 295.3 MiB (294.4 MiB to 299.3 MiB) | 301.8 MiB (299.3 MiB to 303.3 MiB) | +2.2 % |  |
| 5,000 streams | Overhead p50 | 111 µs (111 µs to 112 µs) | 109 µs (100 µs to 109 µs) | −1.8 % |  |
| 5,000 streams | Added time to first byte p50, all open | 34.7 ms (30.8 ms to 35.1 ms) | 23.3 ms (8.85 ms to 23.4 ms) | −32.9 % | machine full, not judged |
| 5,000 streams | Machine busy, all open | 99.2 % (98.9 % to 99.4 %) | 98.7 % (98.4 % to 98.8 %) | −0.5 % |  |
| 5,000 streams | Gateway CPU per stream | 5.36 ms (5.33 ms to 5.40 ms) | 5.31 ms (5.14 ms to 5.33 ms) | −0.9 % |  |
| 5,000 streams | Memory per open stream | 73.7 KiB (73.6 KiB to 75.4 KiB) | 75.0 KiB (73.8 KiB to 76.2 KiB) | +1.8 % |  |
| 5,000 streams | Peak memory | 492.4 MiB (489.9 MiB to 495.6 MiB) | 495.2 MiB (495.0 MiB to 503.3 MiB) | +0.6 % |  |
| Cancellation | Disconnect to upstream closed p50 | 551 µs (525 µs to 556 µs) | 514 µs (507 µs to 586 µs) | −6.8 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.66 ms (1.46 ms to 2.02 ms) | 2.17 ms (1.96 ms to 2.67 ms) | +30.5 % |  |
| Slow clients | Growth per stream | 101.7 KiB (100.4 KiB to 103.6 KiB) | 101.0 KiB (100.7 KiB to 103.3 KiB) | −0.7 % |  |
| Slow clients | Overhead p50 | 108 µs (105 µs to 108 µs) | 105 µs (95 µs to 105 µs) | −2.8 % |  |
| Mixed | Requests/s | 3,075 (2,962 to 3,105) | 3,187 (3,140 to 3,247) | +3.6 % |  |
| Mixed | Overhead p99 | 1.59 ms (1.41 ms to 1.69 ms) | 1.47 ms (1.47 ms to 1.58 ms) | −7.6 % |  |
| MCP portal | Calls/s | 7,734 (7,691 to 7,864) | 8,026 (7,964 to 8,317) | +3.8 % |  |
| MCP portal | Overhead p50 | 42 µs (41 µs to 42 µs) | 42 µs (40 µs to 42 µs) | ±0.0 % |  |
| MCP portal | Gateway CPU per call | 225 µs (222 µs to 226 µs) | 223 µs (215 µs to 224 µs) | −0.9 % |  |
| Agent session | Overhead p50, back to back | 789 µs (788 µs to 794 µs) | 660 µs (638 µs to 660 µs) | −16.3 % |  |
| Agent session | Overhead p50, paced | 872 µs (863 µs to 874 µs) | 747 µs (737 µs to 749 µs) | −14.3 % |  |
| Agent session | Overhead p50, after a pause | 1.04 ms (934 µs to 1.04 ms) | 895 µs (775 µs to 982 µs) | −13.6 % |  |
| Agent session | Overhead p50, late turn | 30.7 ms (30.3 ms to 31.1 ms) | 19.8 ms (19.5 ms to 20.4 ms) | −35.6 % |  |
| Built-in rules | Scanned | 58.8 MiB/s (55.7 MiB/s to 60.2 MiB/s) | 55.8 MiB/s (55.5 MiB/s to 56.2 MiB/s) | −5.2 % |  |

No regression past 10 %.

Not judged, because both releases filled the machine: 5,000 streams: Added time to first byte p50, all open (−32.9 %).

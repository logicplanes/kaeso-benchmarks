## Kaeso 0.12.3 against 0.12.2

The published gateway images of both releases ran on one droplet in one run, 3 times each in turn (0.12.3, 0.12.2, 0.12.2, 0.12.3, 0.12.3, 0.12.2), each run on fresh databases. The table shows the median of each release's runs and, in brackets, the lowest and the highest. A change is a regression when it is more than 10 % worse, larger than either release's runs differ among themselves, and every run of 0.12.3 is worse than every run of 0.12.2. The time to first byte isn't judged where the machine was at least 95 % busy with both releases: it then says how long work waits for a processor.

| | |
| --- | --- |
| Builds | 0.12.3 at `5ebe1487033a`, 0.12.2 at `89402c331399`, dist profile |
| Images | 0.12.3 `ghcr.io/logicplanes/kaeso-gateway@sha256:51ba9424331d526ae4d17d0a3ebfc7f2b85e0c609084cee2412546ce2767e61d`, 0.12.2 `ghcr.io/logicplanes/kaeso-gateway@sha256:54504ec67259df725f51440547fa09bab63948c8249f9ba7171cffb46c78c20f` |
| Load | one `kaeso-bench` for both, at `5ebe1487033a` |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.12.2 | 0.12.3 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 5,613 (5,545 to 5,722) | 5,896 (5,783 to 5,965) | +5.0 % |  |
| Baseline | Overhead p50 | 74 µs (73 µs to 75 µs) | 72 µs (72 µs to 76 µs) | −2.7 % |  |
| Baseline | Overhead p99 | 1.53 ms (1.44 ms to 2.08 ms) | 1.53 ms (1.51 ms to 1.66 ms) | −0.3 % |  |
| Baseline | Added latency p50 | 8.61 ms (8.42 ms to 8.90 ms) | 8.18 ms (8.11 ms to 8.36 ms) | −5.1 % |  |
| Baseline | Gateway CPU per request | 420 µs (412 µs to 428 µs) | 394 µs (389 µs to 409 µs) | −6.3 % |  |
| 100 streams | Overhead p50 | 99 µs (95 µs to 101 µs) | 99 µs (98 µs to 106 µs) | ±0.0 % |  |
| 100 streams | Added time to first byte p50, all open | 659 µs (647 µs to 661 µs) | 638 µs (633 µs to 661 µs) | −3.2 % |  |
| 100 streams | Machine busy, all open | 11.9 % (11.5 % to 14.2 %) | 13.3 % (11.7 % to 13.4 %) | +12.4 % |  |
| 100 streams | Gateway CPU per stream | 13.3 ms (13.3 ms to 14.1 ms) | 13.0 ms (12.7 ms to 13.3 ms) | −2.3 % |  |
| 100 streams | Memory per open stream | 79.9 KiB (34.9 KiB to 122.7 KiB) | 85.0 KiB (-20.5 KiB to 90.4 KiB) | +6.4 % |  |
| 100 streams | Peak memory | 96.5 MiB (95.6 MiB to 99.2 MiB) | 96.2 MiB (93.4 MiB to 99.1 MiB) | −0.3 % |  |
| 1,000 streams | Overhead p50 | 96 µs (95 µs to 98 µs) | 97 µs (96 µs to 98 µs) | +1.0 % |  |
| 1,000 streams | Added time to first byte p50, all open | 686 µs (672 µs to 698 µs) | 662 µs (648 µs to 665 µs) | −3.5 % |  |
| 1,000 streams | Machine busy, all open | 29.8 % (29.6 % to 30.6 %) | 28.9 % (28.3 % to 29.2 %) | −3.0 % |  |
| 1,000 streams | Gateway CPU per stream | 5.72 ms (5.66 ms to 5.73 ms) | 5.58 ms (5.55 ms to 5.63 ms) | −2.4 % |  |
| 1,000 streams | Memory per open stream | 64.0 KiB (63.9 KiB to 70.8 KiB) | 73.7 KiB (72.2 KiB to 75.8 KiB) | +15.3 % | regression |
| 1,000 streams | Peak memory | 166.2 MiB (165.7 MiB to 174.4 MiB) | 172.4 MiB (164.6 MiB to 175.2 MiB) | +3.7 % |  |
| 2,500 streams | Overhead p50 | 100 µs (99 µs to 100 µs) | 98 µs (94 µs to 99 µs) | −2.0 % |  |
| 2,500 streams | Added time to first byte p50, all open | 947 µs (924 µs to 1.04 ms) | 928 µs (886 µs to 937 µs) | −2.0 % |  |
| 2,500 streams | Machine busy, all open | 57.6 % (56.2 % to 57.7 %) | 55.2 % (54.8 % to 56.2 %) | −4.2 % |  |
| 2,500 streams | Gateway CPU per stream | 5.22 ms (5.07 ms to 5.24 ms) | 5.02 ms (4.96 ms to 5.09 ms) | −3.8 % |  |
| 2,500 streams | Memory per open stream | 74.3 KiB (71.1 KiB to 74.5 KiB) | 70.9 KiB (70.6 KiB to 74.2 KiB) | −4.6 % |  |
| 2,500 streams | Peak memory | 302.3 MiB (300.3 MiB to 303.0 MiB) | 299.3 MiB (297.9 MiB to 299.9 MiB) | −1.0 % |  |
| 5,000 streams | Overhead p50 | 103 µs (100 µs to 104 µs) | 101 µs (99 µs to 101 µs) | −1.9 % |  |
| 5,000 streams | Added time to first byte p50, all open | 14.0 ms (11.4 ms to 20.8 ms) | 13.0 ms (11.1 ms to 14.2 ms) | −7.4 % | machine full, not judged |
| 5,000 streams | Machine busy, all open | 99.2 % (98.7 % to 99.3 %) | 98.8 % (98.3 % to 99.0 %) | −0.5 % |  |
| 5,000 streams | Gateway CPU per stream | 5.23 ms (5.19 ms to 5.25 ms) | 5.14 ms (4.97 ms to 5.22 ms) | −1.8 % |  |
| 5,000 streams | Memory per open stream | 74.2 KiB (74.1 KiB to 75.5 KiB) | 75.6 KiB (73.8 KiB to 76.1 KiB) | +1.9 % |  |
| 5,000 streams | Peak memory | 500.4 MiB (498.8 MiB to 502.4 MiB) | 496.9 MiB (494.5 MiB to 506.0 MiB) | −0.7 % |  |
| Cancellation | Disconnect to upstream closed p50 | 509 µs (484 µs to 514 µs) | 489 µs (478 µs to 495 µs) | −3.9 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.79 ms (1.42 ms to 1.95 ms) | 1.86 ms (1.70 ms to 2.48 ms) | +3.8 % |  |
| Slow clients | Growth per stream | 102.1 KiB (101.9 KiB to 103.6 KiB) | 102.3 KiB (100.3 KiB to 103.0 KiB) | +0.2 % |  |
| Slow clients | Overhead p50 | 97 µs (95 µs to 98 µs) | 97 µs (95 µs to 99 µs) | ±0.0 % |  |
| Mixed | Requests/s | 3,439 (3,196 to 3,462) | 3,500 (3,357 to 3,577) | +1.8 % |  |
| Mixed | Overhead p99 | 1.38 ms (1.15 ms to 1.39 ms) | 1.45 ms (1.32 ms to 1.46 ms) | +4.5 % |  |
| MCP portal | Calls/s | 8,476 (8,403 to 8,550) | 8,873 (8,549 to 8,887) | +4.7 % |  |
| MCP portal | Overhead p50 | 40 µs (40 µs to 40 µs) | 39 µs (39 µs to 40 µs) | −2.5 % |  |
| MCP portal | Gateway CPU per call | 210 µs (209 µs to 212 µs) | 198 µs (198 µs to 201 µs) | −5.4 % |  |
| Agent session | Overhead p50, back to back | 632 µs (624 µs to 642 µs) | 614 µs (614 µs to 636 µs) | −2.8 % |  |
| Agent session | Overhead p50, paced | 720 µs (708 µs to 729 µs) | 725 µs (709 µs to 751 µs) | +0.7 % |  |
| Agent session | Overhead p50, after a pause | 880 µs (871 µs to 936 µs) | 816 µs (784 µs to 819 µs) | −7.3 % |  |
| Agent session | Overhead p50, late turn | 18.5 ms (18.4 ms to 19.1 ms) | 18.2 ms (18.0 ms to 19.8 ms) | −1.5 % |  |
| Built-in rules | Scanned | 60.8 MiB/s (57.7 MiB/s to 63.5 MiB/s) | 59.0 MiB/s (53.8 MiB/s to 59.6 MiB/s) | −2.9 % |  |

**1 regressions past 10 %:** 1,000 streams: Memory per open stream.

Not judged, because both releases filled the machine: 5,000 streams: Added time to first byte p50, all open (−7.4 %).

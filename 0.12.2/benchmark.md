## Kaeso 0.12.2 against 0.12.1

The published gateway images of both releases ran on one droplet in one run, 3 times each in turn (0.12.2, 0.12.1, 0.12.1, 0.12.2, 0.12.2, 0.12.1), each run on fresh databases. The table shows the median of each release's runs and, in brackets, the lowest and the highest. A change is a regression when it is more than 10 % worse, larger than either release's runs differ among themselves, and every run of 0.12.2 is worse than every run of 0.12.1. The time to first byte isn't judged where the machine was at least 95 % busy with both releases: it then says how long work waits for a processor.

| | |
| --- | --- |
| Builds | 0.12.2 at `89402c331399`, 0.12.1 at `ee555b9dfe58`, dist profile |
| Images | 0.12.2 `ghcr.io/logicplanes/kaeso-gateway@sha256:54504ec67259df725f51440547fa09bab63948c8249f9ba7171cffb46c78c20f`, 0.12.1 `ghcr.io/logicplanes/kaeso-gateway@sha256:dc1f34bd834fa5aa0b93bcf2f4c8d7c80e5680c07f1a54440b0621decedaf3d1` |
| Load | one `kaeso-bench` for both, at `89402c331399` |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.12.1 | 0.12.2 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 5,581 (5,569 to 5,720) | 5,719 (5,690 to 5,866) | +2.5 % |  |
| Baseline | Overhead p50 | 74 µs (74 µs to 75 µs) | 74 µs (73 µs to 74 µs) | ±0.0 % |  |
| Baseline | Overhead p99 | 1.71 ms (1.67 ms to 1.95 ms) | 1.49 ms (1.38 ms to 1.75 ms) | −12.8 % |  |
| Baseline | Added latency p50 | 8.79 ms (8.43 ms to 8.84 ms) | 8.47 ms (8.20 ms to 8.48 ms) | −3.6 % |  |
| Baseline | Gateway CPU per request | 422 µs (416 µs to 424 µs) | 416 µs (407 µs to 417 µs) | −1.7 % |  |
| 100 streams | Overhead p50 | 100 µs (98 µs to 109 µs) | 95 µs (87 µs to 99 µs) | −5.0 % |  |
| 100 streams | Added time to first byte p50, all open | 670 µs (663 µs to 693 µs) | 650 µs (650 µs to 665 µs) | −3.0 % |  |
| 100 streams | Machine busy, all open | 11.6 % (11.3 % to 11.8 %) | 11.3 % (10.8 % to 11.6 %) | −2.7 % |  |
| 100 streams | Gateway CPU per stream | 13.2 ms (13.1 ms to 13.8 ms) | 12.9 ms (12.3 ms to 13.4 ms) | −2.3 % |  |
| 100 streams | Memory per open stream | 18.2 KiB (8.1 KiB to 84.2 KiB) | 78.2 KiB (77.8 KiB to 80.8 KiB) | +329.7 % |  |
| 100 streams | Peak memory | 97.3 MiB (95.7 MiB to 97.6 MiB) | 95.7 MiB (95.2 MiB to 97.3 MiB) | −1.7 % |  |
| 1,000 streams | Overhead p50 | 95 µs (93 µs to 98 µs) | 97 µs (95 µs to 98 µs) | +2.1 % |  |
| 1,000 streams | Added time to first byte p50, all open | 709 µs (702 µs to 713 µs) | 696 µs (657 µs to 700 µs) | −1.8 % |  |
| 1,000 streams | Machine busy, all open | 30.9 % (29.0 % to 31.1 %) | 30.9 % (28.5 % to 31.1 %) | −0.1 % |  |
| 1,000 streams | Gateway CPU per stream | 5.64 ms (5.62 ms to 5.72 ms) | 5.65 ms (5.47 ms to 5.73 ms) | +0.2 % |  |
| 1,000 streams | Memory per open stream | 71.2 KiB (71.2 KiB to 71.5 KiB) | 64.7 KiB (62.0 KiB to 65.2 KiB) | −9.1 % |  |
| 1,000 streams | Peak memory | 166.6 MiB (165.5 MiB to 175.1 MiB) | 169.7 MiB (167.1 MiB to 170.6 MiB) | +1.9 % |  |
| 2,500 streams | Overhead p50 | 98 µs (95 µs to 98 µs) | 94 µs (93 µs to 97 µs) | −4.1 % |  |
| 2,500 streams | Added time to first byte p50, all open | 932 µs (918 µs to 936 µs) | 944 µs (882 µs to 966 µs) | +1.3 % |  |
| 2,500 streams | Machine busy, all open | 55.4 % (55.3 % to 56.0 %) | 55.6 % (55.5 % to 56.5 %) | +0.4 % |  |
| 2,500 streams | Gateway CPU per stream | 5.03 ms (5.03 ms to 5.04 ms) | 4.98 ms (4.94 ms to 5.10 ms) | −1.1 % |  |
| 2,500 streams | Memory per open stream | 71.0 KiB (70.7 KiB to 74.5 KiB) | 71.3 KiB (71.1 KiB to 72.4 KiB) | +0.3 % |  |
| 2,500 streams | Peak memory | 300.6 MiB (299.6 MiB to 306.1 MiB) | 293.5 MiB (289.4 MiB to 297.6 MiB) | −2.3 % |  |
| 5,000 streams | Overhead p50 | 99 µs (99 µs to 102 µs) | 99 µs (99 µs to 102 µs) | ±0.0 % |  |
| 5,000 streams | Added time to first byte p50, all open | 9.77 ms (9.15 ms to 11.5 ms) | 8.98 ms (8.31 ms to 19.8 ms) | −8.1 % | machine full, not judged |
| 5,000 streams | Machine busy, all open | 98.6 % (98.1 % to 98.8 %) | 98.1 % (97.9 % to 98.9 %) | −0.5 % |  |
| 5,000 streams | Gateway CPU per stream | 5.09 ms (5.06 ms to 5.14 ms) | 5.12 ms (4.82 ms to 5.13 ms) | +0.4 % |  |
| 5,000 streams | Memory per open stream | 75.3 KiB (75.3 KiB to 75.5 KiB) | 73.9 KiB (73.8 KiB to 74.8 KiB) | −1.9 % |  |
| 5,000 streams | Peak memory | 496.3 MiB (489.2 MiB to 497.6 MiB) | 499.9 MiB (493.0 MiB to 501.6 MiB) | +0.7 % |  |
| Cancellation | Disconnect to upstream closed p50 | 507 µs (485 µs to 515 µs) | 522 µs (516 µs to 525 µs) | +2.9 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.40 ms (1.28 ms to 2.08 ms) | 1.59 ms (1.42 ms to 1.78 ms) | +13.4 % |  |
| Slow clients | Growth per stream | 102.3 KiB (102.1 KiB to 102.5 KiB) | 102.7 KiB (101.9 KiB to 104.6 KiB) | +0.4 % |  |
| Slow clients | Overhead p50 | 98 µs (97 µs to 99 µs) | 98 µs (97 µs to 98 µs) | ±0.0 % |  |
| Mixed | Requests/s | 3,492 (3,487 to 3,542) | 3,506 (3,434 to 3,517) | +0.4 % |  |
| Mixed | Overhead p99 | 1.31 ms (1.30 ms to 1.31 ms) | 1.37 ms (1.33 ms to 1.40 ms) | +4.7 % |  |
| MCP portal | Calls/s | 8,628 (8,488 to 8,652) | 8,715 (8,696 to 8,745) | +1.0 % |  |
| MCP portal | Overhead p50 | 40 µs (39 µs to 40 µs) | 40 µs (39 µs to 40 µs) | ±0.0 % |  |
| MCP portal | Gateway CPU per call | 209 µs (205 µs to 210 µs) | 208 µs (206 µs to 209 µs) | −0.6 % |  |
| Agent session | Overhead p50, back to back | 637 µs (621 µs to 654 µs) | 634 µs (629 µs to 647 µs) | −0.5 % |  |
| Agent session | Overhead p50, paced | 733 µs (718 µs to 758 µs) | 735 µs (730 µs to 747 µs) | +0.3 % |  |
| Agent session | Overhead p50, after a pause | 852 µs (775 µs to 859 µs) | 840 µs (814 µs to 901 µs) | −1.4 % |  |
| Agent session | Overhead p50, late turn | 18.8 ms (18.2 ms to 20.5 ms) | 17.9 ms (17.0 ms to 18.5 ms) | −4.5 % |  |
| Built-in rules | Scanned | 64.0 MiB/s (58.1 MiB/s to 64.6 MiB/s) | 62.4 MiB/s (61.9 MiB/s to 64.1 MiB/s) | −2.5 % |  |

No regression past 10 %.

Not judged, because both releases filled the machine: 5,000 streams: Added time to first byte p50, all open (−8.1 %).

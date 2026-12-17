## Kaeso 0.7.6 against 0.7.5

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.7.6 is worse than every run of 0.7.5.

| | |
| --- | --- |
| Builds | 0.7.6 at `9752ee083b5f`, 0.7.5 at `3ffc5d76bb52`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.7.5 | 0.7.6 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 3,779 | 3,548 | −6.1 % |  |
| Baseline | Overhead p50 | 156 µs | 162 µs | +3.5 % |  |
| Baseline | Overhead p99 | 2.16 ms | 2.36 ms | +9.4 % |  |
| Baseline | Added latency p50 | 13.7 ms | 14.3 ms | +5.0 % |  |
| Baseline | Gateway CPU per request | 712 µs | 730 µs | +2.5 % |  |
| 100 streams | Overhead p50 | 201 µs | 213 µs | +6.0 % |  |
| 100 streams | Added time to first byte p50 | 13.2 ms | 11.1 ms | −16.3 % |  |
| 100 streams | Added time to first byte p99 | 27.4 ms | 27.6 ms | +0.4 % |  |
| 100 streams | Memory per open stream | 97.7 KiB | 102.3 KiB | +4.7 % |  |
| 100 streams | Peak memory | 115.4 MiB | 119.5 MiB | +3.5 % |  |
| 1,000 streams | Overhead p50 | 185 µs | 188 µs | +1.6 % |  |
| 1,000 streams | Added time to first byte p50 | 19.2 ms | 16.6 ms | −13.8 % |  |
| 1,000 streams | Added time to first byte p99 | 38.5 ms | 46.8 ms | +21.5 % |  |
| 1,000 streams | Memory per open stream | 85.1 KiB | 72.2 KiB | −15.1 % |  |
| 1,000 streams | Peak memory | 202.1 MiB | 203.4 MiB | +0.7 % |  |
| 5,000 streams | Overhead p50 | 195 µs | 198 µs | +1.3 % |  |
| 5,000 streams | Added time to first byte p50 | 33.4 ms | 38.5 ms | +15.3 % | regression |
| 5,000 streams | Added time to first byte p99 | 267 ms | 281 ms | +5.5 % |  |
| 5,000 streams | Memory per open stream | 85.5 KiB | 82.5 KiB | −3.5 % |  |
| 5,000 streams | Peak memory | 561.2 MiB | 563.8 MiB | +0.4 % |  |
| Cancellation | Disconnect to upstream closed p50 | 567 µs | 575 µs | +1.5 % |  |
| Cancellation | Disconnect to upstream closed p99 | 2.23 ms | 2.31 ms | +3.4 % |  |
| Slow clients | Growth per stream | 133.3 KiB | 136.7 KiB | +2.5 % |  |
| Slow clients | Overhead p50 | 181 µs | 189 µs | +4.4 % |  |
| Mixed | Requests/s | 998 | 793 | −20.6 % |  |
| Mixed | Overhead p99 | 2.10 ms | 2.11 ms | +0.6 % |  |
| MCP portal | Calls/s | 6,401 | 6,248 | −2.4 % |  |
| MCP portal | Overhead p50 | 63 µs | 66 µs | +4.8 % |  |
| MCP portal | Gateway CPU per call | 320 µs | 337 µs | +5.3 % |  |
| Agent session | Overhead p50, back to back | 1.00 ms | 1.03 ms | +2.3 % |  |
| Agent session | Overhead p50, paced | 1.11 ms | 1.13 ms | +1.4 % |  |
| Agent session | Overhead p50, after a pause | 3.37 ms | 3.97 ms | +17.8 % |  |
| Agent session | Overhead p50, late turn | 38.7 ms | 38.7 ms | −0.2 % |  |
| Built-in rules | Scanned | 49.8 MiB/s | 52.1 MiB/s | +4.6 % |  |

**1 regressions past 10 %:** 5,000 streams: Added time to first byte p50.

Runs with problems:

- 0.7.6, round 1 (not counted): exited with 101 and wrote no report
- 0.7.5, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.6, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.5, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.6, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.5, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

## Kaeso 0.7.7 against 0.7.6

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.7.7 is worse than every run of 0.7.6.

| | |
| --- | --- |
| Builds | 0.7.7 at `a468c57baeeb`, 0.7.6 at `9752ee083b5f`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.7.6 | 0.7.7 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 3,763 | 3,604 | −4.2 % |  |
| Baseline | Overhead p50 | 158 µs | 153 µs | −3.2 % |  |
| Baseline | Overhead p99 | 2.09 ms | 2.42 ms | +16.0 % |  |
| Baseline | Added latency p50 | 13.8 ms | 14.5 ms | +4.9 % |  |
| Baseline | Gateway CPU per request | 715 µs | 714 µs | −0.3 % |  |
| 100 streams | Overhead p50 | 207 µs | 196 µs | −5.3 % |  |
| 100 streams | Added time to first byte p50 | 12.3 ms | 9.26 ms | −24.5 % |  |
| 100 streams | Added time to first byte p99 | 23.3 ms | 24.3 ms | +4.4 % |  |
| 100 streams | Memory per open stream | 106.4 KiB | 114.3 KiB | +7.4 % |  |
| 100 streams | Peak memory | 116.3 MiB | 121.9 MiB | +4.9 % |  |
| 1,000 streams | Overhead p50 | 182 µs | 178 µs | −2.2 % |  |
| 1,000 streams | Added time to first byte p50 | 16.0 ms | 16.1 ms | +1.0 % |  |
| 1,000 streams | Added time to first byte p99 | 41.0 ms | 39.8 ms | −3.0 % |  |
| 1,000 streams | Memory per open stream | 80.9 KiB | 81.0 KiB | +0.1 % |  |
| 1,000 streams | Peak memory | 199.0 MiB | 197.9 MiB | −0.5 % |  |
| 5,000 streams | Overhead p50 | 196 µs | 190 µs | −3.1 % |  |
| 5,000 streams | Added time to first byte p50 | 33.9 ms | 41.2 ms | +21.4 % |  |
| 5,000 streams | Added time to first byte p99 | 301 ms | 298 ms | −1.2 % |  |
| 5,000 streams | Memory per open stream | 85.0 KiB | 84.8 KiB | −0.3 % |  |
| 5,000 streams | Peak memory | 565.5 MiB | 567.0 MiB | +0.3 % |  |
| Cancellation | Disconnect to upstream closed p50 | 553 µs | 569 µs | +2.8 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.87 ms | 2.23 ms | +19.1 % |  |
| Slow clients | Growth per stream | 130.7 KiB | 123.6 KiB | −5.4 % |  |
| Slow clients | Overhead p50 | 185 µs | 176 µs | −4.9 % |  |
| Mixed | Requests/s | 335 | 637 | +90.0 % |  |
| Mixed | Overhead p99 | 2.35 ms | 2.09 ms | −11.0 % |  |
| MCP portal | Calls/s | 6,376 | 6,321 | −0.9 % |  |
| MCP portal | Overhead p50 | 64 µs | 64 µs | ±0.0 % |  |
| MCP portal | Gateway CPU per call | 326 µs | 330 µs | +1.2 % |  |
| Agent session | Overhead p50, back to back | 984 µs | 970 µs | −1.4 % |  |
| Agent session | Overhead p50, paced | 1.11 ms | 1.10 ms | −0.5 % |  |
| Agent session | Overhead p50, after a pause | 3.69 ms | 3.28 ms | −11.1 % |  |
| Agent session | Overhead p50, late turn | 38.6 ms | 39.7 ms | +3.1 % |  |
| Built-in rules | Scanned | 50.9 MiB/s | 50.5 MiB/s | −0.8 % |  |

No regression past 10 %.

Runs with problems:

- 0.7.7, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.6, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.7, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.6, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.7, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.6, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

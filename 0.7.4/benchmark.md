## Kaeso 0.7.4 against 0.7.3

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.7.4 is worse than every run of 0.7.3.

| | |
| --- | --- |
| Builds | 0.7.4 at `9e47664c6a5c`, 0.7.3 at `75a7d60c4d76`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.7.3 | 0.7.4 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 3,920 | 3,934 | +0.4 % |  |
| Baseline | Overhead p50 | 139 µs | 144 µs | +3.6 % |  |
| Baseline | Overhead p99 | 2.18 ms | 1.94 ms | −10.7 % |  |
| Baseline | Added latency p50 | 12.9 ms | 13.3 ms | +2.9 % |  |
| Baseline | Gateway CPU per request | 658 µs | 674 µs | +2.4 % |  |
| 100 streams | Overhead p50 | 178 µs | 181 µs | +1.7 % |  |
| 100 streams | Added time to first byte p50 | 11.9 ms | 9.73 ms | −18.2 % |  |
| 100 streams | Added time to first byte p99 | 29.3 ms | 23.5 ms | −20.1 % |  |
| 100 streams | Memory per open stream | 82.0 KiB | 118.2 KiB | +44.1 % |  |
| 100 streams | Peak memory | 105.2 MiB | 108.4 MiB | +3.1 % |  |
| 1,000 streams | Overhead p50 | 161 µs | 163 µs | +1.2 % |  |
| 1,000 streams | Added time to first byte p50 | 16.1 ms | 18.1 ms | +12.6 % |  |
| 1,000 streams | Added time to first byte p99 | 39.9 ms | 38.9 ms | −2.4 % |  |
| 1,000 streams | Memory per open stream | 51.1 KiB | 77.3 KiB | +51.4 % | regression |
| 1,000 streams | Peak memory | 181.5 MiB | 182.2 MiB | +0.4 % |  |
| 5,000 streams | Overhead p50 | 173 µs | 175 µs | +1.2 % |  |
| 5,000 streams | Added time to first byte p50 | 35.6 ms | 35.5 ms | −0.3 % |  |
| 5,000 streams | Added time to first byte p99 | 297 ms | 300 ms | +0.8 % |  |
| 5,000 streams | Memory per open stream | 77.2 KiB | 82.5 KiB | +6.9 % |  |
| 5,000 streams | Peak memory | 537.3 MiB | 530.9 MiB | −1.2 % |  |
| Cancellation | Disconnect to upstream closed p50 | 546 µs | 569 µs | +4.2 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.96 ms | 2.15 ms | +9.8 % |  |
| Slow clients | Growth per stream | 117.4 KiB | 121.6 KiB | +3.5 % |  |
| Slow clients | Overhead p50 | 161 µs | 160 µs | −0.6 % |  |
| Mixed | Requests/s | 371 | 62.9 | −83.1 % |  |
| Mixed | Overhead p99 | 1.79 ms | 3.76 ms | +110.0 % |  |
| MCP portal | Calls/s | 6,703 | 6,508 | −2.9 % |  |
| MCP portal | Overhead p50 | 59 µs | 60 µs | +1.7 % |  |
| MCP portal | Gateway CPU per call | 312 µs | 321 µs | +3.0 % |  |
| Agent session | Overhead p50, back to back | 969 µs | 998 µs | +3.0 % |  |
| Agent session | Overhead p50, paced | 1.05 ms | 1.05 ms | −0.5 % |  |
| Agent session | Overhead p50, after a pause | 3.55 ms | 3.29 ms | −7.3 % |  |
| Agent session | Overhead p50, late turn | 37.6 ms | 38.0 ms | +0.9 % |  |
| Built-in rules | Scanned | 1.5 MiB/s | 1.5 MiB/s | −3.3 % |  |

**1 regressions past 10 %:** 1,000 streams: Memory per open stream.

Runs with problems:

- 0.7.4, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.3, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.4, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.3, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.4, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.3, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

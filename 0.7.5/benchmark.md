## Kaeso 0.7.5 against 0.7.4

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.7.5 is worse than every run of 0.7.4.

| | |
| --- | --- |
| Builds | 0.7.5 at `3ffc5d76bb52`, 0.7.4 at `9e47664c6a5c`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.7.4 | 0.7.5 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 3,993 | 3,606 | −9.7 % |  |
| Baseline | Overhead p50 | 139 µs | 165 µs | +18.7 % | regression |
| Baseline | Overhead p99 | 1.89 ms | 2.25 ms | +19.0 % | regression |
| Baseline | Added latency p50 | 12.7 ms | 14.6 ms | +14.8 % | regression |
| Baseline | Gateway CPU per request | 652 µs | 748 µs | +14.7 % | regression |
| 100 streams | Overhead p50 | 178 µs | 207 µs | +16.3 % | regression |
| 100 streams | Added time to first byte p50 | 13.7 ms | 12.0 ms | −12.7 % |  |
| 100 streams | Added time to first byte p99 | 26.0 ms | 25.9 ms | −0.5 % |  |
| 100 streams | Memory per open stream | 61.6 KiB | 95.3 KiB | +54.6 % | regression |
| 100 streams | Peak memory | 107.1 MiB | 117.0 MiB | +9.2 % |  |
| 1,000 streams | Overhead p50 | 156 µs | 191 µs | +22.4 % | regression |
| 1,000 streams | Added time to first byte p50 | 16.6 ms | 17.5 ms | +5.3 % |  |
| 1,000 streams | Added time to first byte p99 | 42.1 ms | 43.5 ms | +3.1 % |  |
| 1,000 streams | Memory per open stream | 78.6 KiB | 86.9 KiB | +10.5 % | regression |
| 1,000 streams | Peak memory | 183.7 MiB | 207.4 MiB | +12.9 % | regression |
| 5,000 streams | Overhead p50 | 168 µs | 199 µs | +18.5 % | regression |
| 5,000 streams | Added time to first byte p50 | 40.0 ms | 38.5 ms | −3.8 % |  |
| 5,000 streams | Added time to first byte p99 | 268 ms | 262 ms | −2.2 % |  |
| 5,000 streams | Memory per open stream | 82.6 KiB | 84.7 KiB | +2.6 % |  |
| 5,000 streams | Peak memory | 528.3 MiB | 570.2 MiB | +7.9 % |  |
| Cancellation | Disconnect to upstream closed p50 | 572 µs | 574 µs | +0.4 % |  |
| Cancellation | Disconnect to upstream closed p99 | 2.08 ms | 1.80 ms | −13.7 % |  |
| Slow clients | Growth per stream | 117.6 KiB | 127.3 KiB | +8.2 % |  |
| Slow clients | Overhead p50 | 160 µs | 186 µs | +16.2 % | regression |
| Mixed | Requests/s | 790 | 725 | −8.2 % |  |
| Mixed | Overhead p99 | 1.86 ms | 2.02 ms | +8.4 % |  |
| MCP portal | Calls/s | 6,656 | 6,349 | −4.6 % |  |
| MCP portal | Overhead p50 | 58 µs | 66 µs | +13.8 % | regression |
| MCP portal | Gateway CPU per call | 309 µs | 334 µs | +7.9 % |  |
| Agent session | Overhead p50, back to back | 944 µs | 1.01 ms | +7.1 % |  |
| Agent session | Overhead p50, paced | 1.03 ms | 1.12 ms | +8.5 % |  |
| Agent session | Overhead p50, after a pause | 6.20 ms | 3.77 ms | −39.1 % |  |
| Agent session | Overhead p50, late turn | 38.8 ms | 38.1 ms | −1.8 % |  |
| Built-in rules | Scanned | 1.5 MiB/s | 50.8 MiB/s | +3395.1 % |  |

**12 regressions past 10 %:** Baseline: Overhead p50; Baseline: Overhead p99; Baseline: Added latency p50; Baseline: Gateway CPU per request; 100 streams: Overhead p50; 100 streams: Memory per open stream; 1,000 streams: Overhead p50; 1,000 streams: Memory per open stream; 1,000 streams: Peak memory; 5,000 streams: Overhead p50; Slow clients: Overhead p50; MCP portal: Overhead p50.

Runs with problems:

- 0.7.5, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.4, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.5, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.4, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.5, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.4, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

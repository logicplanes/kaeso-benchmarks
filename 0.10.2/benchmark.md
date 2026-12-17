## Kaeso 0.10.2 against 0.10.1

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.10.2 is worse than every run of 0.10.1.

| | |
| --- | --- |
| Builds | 0.10.2 at `e80903aa078e`, 0.10.1 at `d72b1a1b0fc5`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8358 CPU @ 2.60GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.10.1 | 0.10.2 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,815 | 4,585 | −4.8 % |  |
| Baseline | Overhead p50 | 116 µs | 119 µs | +2.6 % |  |
| Baseline | Overhead p99 | 1.61 ms | 1.72 ms | +6.7 % |  |
| Baseline | Added latency p50 | 10.9 ms | 11.2 ms | +2.4 % |  |
| Baseline | Gateway CPU per request | 546 µs | 574 µs | +5.0 % |  |
| 100 streams | Overhead p50 | 138 µs | 143 µs | +3.6 % |  |
| 100 streams | Added time to first byte p50 | 10.4 ms | 11.2 ms | +8.3 % |  |
| 100 streams | Added time to first byte p99 | 20.6 ms | 22.3 ms | +8.3 % |  |
| 100 streams | Memory per open stream | 107.2 KiB | 106.9 KiB | −0.3 % |  |
| 100 streams | Peak memory | 115.0 MiB | 117.5 MiB | +2.2 % |  |
| 1,000 streams | Overhead p50 | 135 µs | 135 µs | ±0.0 % |  |
| 1,000 streams | Added time to first byte p50 | 13.3 ms | 14.4 ms | +8.6 % |  |
| 1,000 streams | Added time to first byte p99 | 33.2 ms | 32.5 ms | −1.9 % |  |
| 1,000 streams | Memory per open stream | 79.1 KiB | 80.4 KiB | +1.7 % |  |
| 1,000 streams | Peak memory | 191.5 MiB | 196.1 MiB | +2.4 % |  |
| 5,000 streams | Overhead p50 | 139 µs | 142 µs | +2.2 % |  |
| 5,000 streams | Added time to first byte p50 | 21.9 ms | 21.3 ms | −2.7 % |  |
| 5,000 streams | Added time to first byte p99 | 145 ms | 155 ms | +6.9 % |  |
| 5,000 streams | Memory per open stream | 82.1 KiB | 85.2 KiB | +3.8 % |  |
| 5,000 streams | Peak memory | 544.8 MiB | 553.8 MiB | +1.7 % |  |
| Cancellation | Disconnect to upstream closed p50 | 481 µs | 465 µs | −3.5 % |  |
| Cancellation | Disconnect to upstream closed p99 | 2.21 ms | 1.64 ms | −25.5 % |  |
| Slow clients | Growth per stream | 133.2 KiB | 133.2 KiB | +0.0 % |  |
| Slow clients | Overhead p50 | 138 µs | 139 µs | +0.7 % |  |
| Mixed | Requests/s | 88.2 | 79.2 | −10.2 % |  |
| Mixed | Overhead p99 | 3.15 ms | 3.15 ms | −0.1 % |  |
| MCP portal | Calls/s | 8,193 | 7,986 | −2.5 % |  |
| MCP portal | Overhead p50 | 55 µs | 56 µs | +1.8 % |  |
| MCP portal | Gateway CPU per call | 259 µs | 270 µs | +4.3 % |  |
| Agent session | Overhead p50, back to back | 903 µs | 910 µs | +0.8 % |  |
| Agent session | Overhead p50, paced | 1.02 ms | 1.01 ms | −0.3 % |  |
| Agent session | Overhead p50, after a pause | 3.99 ms | 5.05 ms | +26.7 % | regression |
| Agent session | Overhead p50, late turn | 30.5 ms | 32.1 ms | +5.5 % |  |
| Built-in rules | Scanned | 67.0 MiB/s | 66.1 MiB/s | −1.5 % |  |

**1 regressions past 10 %:** Agent session: Overhead p50, after a pause.

Runs with problems:

- 0.10.2, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.1, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.2, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.1, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.2, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.1, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

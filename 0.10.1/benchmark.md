## Kaeso 0.10.1 against 0.10.0

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.10.1 is worse than every run of 0.10.0.

| | |
| --- | --- |
| Builds | 0.10.1 at `d72b1a1b0fc5`, 0.10.0 at `8072cb7159ad`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8358 CPU @ 2.60GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.10.0 | 0.10.1 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,866 | 4,727 | −2.8 % |  |
| Baseline | Overhead p50 | 115 µs | 120 µs | +4.3 % |  |
| Baseline | Overhead p99 | 1.67 ms | 1.79 ms | +7.6 % |  |
| Baseline | Added latency p50 | 10.8 ms | 11.2 ms | +3.6 % |  |
| Baseline | Gateway CPU per request | 543 µs | 558 µs | +2.9 % |  |
| 100 streams | Overhead p50 | 140 µs | 135 µs | −3.6 % |  |
| 100 streams | Added time to first byte p50 | 9.09 ms | 8.90 ms | −2.2 % |  |
| 100 streams | Added time to first byte p99 | 15.0 ms | 20.5 ms | +36.2 % |  |
| 100 streams | Memory per open stream | 101.9 KiB | 102.3 KiB | +0.4 % |  |
| 100 streams | Peak memory | 117.7 MiB | 115.7 MiB | −1.7 % |  |
| 1,000 streams | Overhead p50 | 135 µs | 140 µs | +3.7 % |  |
| 1,000 streams | Added time to first byte p50 | 12.7 ms | 11.3 ms | −11.1 % |  |
| 1,000 streams | Added time to first byte p99 | 33.3 ms | 33.3 ms | +0.0 % |  |
| 1,000 streams | Memory per open stream | 80.0 KiB | 80.9 KiB | +1.0 % |  |
| 1,000 streams | Peak memory | 191.4 MiB | 193.7 MiB | +1.2 % |  |
| 5,000 streams | Overhead p50 | 139 µs | 143 µs | +2.9 % |  |
| 5,000 streams | Added time to first byte p50 | 25.0 ms | 23.7 ms | −5.1 % |  |
| 5,000 streams | Added time to first byte p99 | 153 ms | 177 ms | +15.6 % |  |
| 5,000 streams | Memory per open stream | 83.4 KiB | 83.4 KiB | −0.0 % |  |
| 5,000 streams | Peak memory | 540.1 MiB | 543.2 MiB | +0.6 % |  |
| Cancellation | Disconnect to upstream closed p50 | 457 µs | 507 µs | +11.0 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.35 ms | 1.96 ms | +45.7 % |  |
| Slow clients | Growth per stream | 135.1 KiB | 129.3 KiB | −4.3 % |  |
| Slow clients | Overhead p50 | 137 µs | 141 µs | +2.9 % |  |
| Mixed | Requests/s | 90.4 | 666 | +637.2 % |  |
| Mixed | Overhead p99 | 3.17 ms | 1.30 ms | −59.1 % |  |
| MCP portal | Calls/s | 8,166 | 8,025 | −1.7 % |  |
| MCP portal | Overhead p50 | 56 µs | 57 µs | +1.8 % |  |
| MCP portal | Gateway CPU per call | 261 µs | 267 µs | +2.1 % |  |
| Agent session | Overhead p50, back to back | 894 µs | 934 µs | +4.5 % |  |
| Agent session | Overhead p50, paced | 1.02 ms | 1.04 ms | +1.9 % |  |
| Agent session | Overhead p50, after a pause | 2.93 ms | 5.93 ms | +102.6 % | regression |
| Agent session | Overhead p50, late turn | 31.3 ms | 31.9 ms | +1.8 % |  |
| Built-in rules | Scanned | 63.1 MiB/s | 66.2 MiB/s | +4.9 % |  |

**1 regressions past 10 %:** Agent session: Overhead p50, after a pause.

Runs with problems:

- 0.10.1, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.0, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.1, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.0, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.1, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.0, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

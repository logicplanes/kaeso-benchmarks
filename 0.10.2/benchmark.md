## Kaeso 0.10.2 against 0.10.1

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.10.2 is worse than every run of 0.10.1.

| | |
| --- | --- |
| Builds | 0.10.2 at `e80903aa078e`, 0.10.1 at `d72b1a1b0fc5`, release profile |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8358 CPU @ 2.60GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.10.1 | 0.10.2 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,524 | 4,531 | +0.2 % |  |
| Baseline | Overhead p50 | 120 µs | 121 µs | +0.8 % |  |
| Baseline | Overhead p99 | 1.90 ms | 1.80 ms | −5.4 % |  |
| Baseline | Added latency p50 | 11.5 ms | 11.2 ms | −2.3 % |  |
| Baseline | Gateway CPU per request | 573 µs | 578 µs | +1.0 % |  |
| 100 streams | Overhead p50 | 145 µs | 147 µs | +1.4 % |  |
| 100 streams | Added time to first byte p50 | 10.00 ms | 9.70 ms | −3.0 % |  |
| 100 streams | Added time to first byte p99 | 19.3 ms | 17.9 ms | −7.2 % |  |
| 100 streams | Memory per open stream | 119.2 KiB | 48.4 KiB | −59.4 % |  |
| 100 streams | Peak memory | 116.8 MiB | 119.3 MiB | +2.1 % |  |
| 1,000 streams | Overhead p50 | 138 µs | 142 µs | +2.9 % |  |
| 1,000 streams | Added time to first byte p50 | 13.1 ms | 11.8 ms | −9.9 % |  |
| 1,000 streams | Added time to first byte p99 | 32.9 ms | 39.2 ms | +19.1 % |  |
| 1,000 streams | Memory per open stream | 71.1 KiB | 71.5 KiB | +0.6 % |  |
| 1,000 streams | Peak memory | 193.4 MiB | 194.4 MiB | +0.5 % |  |
| 5,000 streams | Overhead p50 | 145 µs | 146 µs | +0.7 % |  |
| 5,000 streams | Added time to first byte p50 | 24.4 ms | 22.3 ms | −8.6 % |  |
| 5,000 streams | Added time to first byte p99 | 166 ms | 160 ms | −3.4 % |  |
| 5,000 streams | Memory per open stream | 83.4 KiB | 84.9 KiB | +1.8 % |  |
| 5,000 streams | Peak memory | 547.5 MiB | 547.1 MiB | −0.1 % |  |
| Cancellation | Disconnect to upstream closed p50 | 455 µs | 441 µs | −3.1 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.48 ms | 1.37 ms | −8.0 % |  |
| Slow clients | Growth per stream | 133.1 KiB | 133.3 KiB | +0.2 % |  |
| Slow clients | Overhead p50 | 142 µs | 142 µs | ±0.0 % |  |
| Mixed | Requests/s | 88.1 | 739 | +738.8 % |  |
| Mixed | Overhead p99 | 3.14 ms | 1.43 ms | −54.5 % |  |
| MCP portal | Calls/s | 7,817 | 7,730 | −1.1 % |  |
| MCP portal | Overhead p50 | 58 µs | 58 µs | ±0.0 % |  |
| MCP portal | Gateway CPU per call | 274 µs | 279 µs | +1.7 % |  |
| Agent session | Overhead p50, back to back | 906 µs | 896 µs | −1.1 % |  |
| Agent session | Overhead p50, paced | 1.03 ms | 1.02 ms | −0.8 % |  |
| Agent session | Overhead p50, after a pause | 3.71 ms | 2.88 ms | −22.4 % |  |
| Agent session | Overhead p50, late turn | 31.8 ms | 30.5 ms | −4.1 % |  |
| Built-in rules | Scanned | 64.3 MiB/s | 64.3 MiB/s | −0.0 % |  |

No regression past 10 %.

Runs with problems:

- 0.10.2, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.1, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.1, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.2, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.2, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.1, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

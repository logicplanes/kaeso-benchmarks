## Kaeso 0.10.3 against 0.10.2

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.10.3 is worse than every run of 0.10.2.

| | |
| --- | --- |
| Builds | 0.10.3 at `f21d622eb191`, 0.10.2 at `e80903aa078e`, release profile |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.10.2 | 0.10.3 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,115 | 4,010 | −2.6 % |  |
| Baseline | Overhead p50 | 132 µs | 134 µs | +1.5 % |  |
| Baseline | Overhead p99 | 1.83 ms | 2.07 ms | +12.8 % |  |
| Baseline | Added latency p50 | 12.6 ms | 12.9 ms | +2.6 % |  |
| Baseline | Gateway CPU per request | 647 µs | 650 µs | +0.5 % |  |
| 100 streams | Overhead p50 | 161 µs | 158 µs | −1.9 % |  |
| 100 streams | Added time to first byte p50 | 9.34 ms | 9.35 ms | +0.1 % |  |
| 100 streams | Added time to first byte p99 | 19.7 ms | 22.4 ms | +13.8 % |  |
| 100 streams | Memory per open stream | 107.5 KiB | 12.9 KiB | −88.0 % |  |
| 100 streams | Peak memory | 119.8 MiB | 114.9 MiB | −4.1 % |  |
| 1,000 streams | Overhead p50 | 153 µs | 157 µs | +2.6 % |  |
| 1,000 streams | Added time to first byte p50 | 16.3 ms | 16.3 ms | +0.4 % |  |
| 1,000 streams | Added time to first byte p99 | 38.9 ms | 36.6 ms | −5.9 % |  |
| 1,000 streams | Memory per open stream | 73.3 KiB | 69.2 KiB | −5.7 % |  |
| 1,000 streams | Peak memory | 196.4 MiB | 184.1 MiB | −6.3 % |  |
| 5,000 streams | Overhead p50 | 160 µs | 165 µs | +3.1 % |  |
| 5,000 streams | Added time to first byte p50 | 27.2 ms | 30.4 ms | +11.7 % |  |
| 5,000 streams | Added time to first byte p99 | 215 ms | 213 ms | −0.8 % |  |
| 5,000 streams | Memory per open stream | 84.3 KiB | 71.7 KiB | −14.9 % |  |
| 5,000 streams | Peak memory | 553.5 MiB | 493.1 MiB | −10.9 % |  |
| Cancellation | Disconnect to upstream closed p50 | 486 µs | 495 µs | +1.8 % |  |
| Cancellation | Disconnect to upstream closed p99 | 2.04 ms | 2.21 ms | +8.6 % |  |
| Slow clients | Growth per stream | 131.9 KiB | 101.0 KiB | −23.4 % |  |
| Slow clients | Overhead p50 | 153 µs | 157 µs | +2.6 % |  |
| Mixed | Requests/s | 655 | 2,579 | +293.9 % |  |
| Mixed | Overhead p99 | 1.48 ms | 2.22 ms | +49.9 % |  |
| MCP portal | Calls/s | 6,962 | 6,880 | −1.2 % |  |
| MCP portal | Overhead p50 | 64 µs | 65 µs | +1.6 % |  |
| MCP portal | Gateway CPU per call | 314 µs | 314 µs | +0.3 % |  |
| Agent session | Overhead p50, back to back | 1.01 ms | 1.01 ms | −0.1 % |  |
| Agent session | Overhead p50, paced | 1.13 ms | 1.12 ms | −1.1 % |  |
| Agent session | Overhead p50, after a pause | 3.84 ms | 1.29 ms | −66.3 % |  |
| Agent session | Overhead p50, late turn | 34.0 ms | 32.3 ms | −5.2 % |  |
| Built-in rules | Scanned | 57.2 MiB/s | 61.3 MiB/s | +7.1 % |  |

No regression past 10 %.

Runs with problems:

- 0.10.2, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.2, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.2, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

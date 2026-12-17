## Kaeso 0.10.0 against 0.9.0

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.10.0 is worse than every run of 0.9.0.

| | |
| --- | --- |
| Builds | 0.10.0 at `8072cb7159ad`, 0.9.0 at `8de9cf4b796f`, release profile |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.9.0 | 0.10.0 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 3,735 | 3,715 | −0.5 % |  |
| Baseline | Overhead p50 | 141 µs | 144 µs | +2.1 % |  |
| Baseline | Overhead p99 | 1.89 ms | 2.03 ms | +7.7 % |  |
| Baseline | Added latency p50 | 14.0 ms | 14.0 ms | +0.4 % |  |
| Baseline | Gateway CPU per request | 709 µs | 716 µs | +1.1 % |  |
| 100 streams | Overhead p50 | 168 µs | 176 µs | +4.8 % |  |
| 100 streams | Added time to first byte p50 | 10.7 ms | 9.87 ms | −8.1 % |  |
| 100 streams | Added time to first byte p99 | 21.3 ms | 19.6 ms | −8.1 % |  |
| 100 streams | Memory per open stream | 103.4 KiB | 101.9 KiB | −1.4 % |  |
| 100 streams | Peak memory | 114.1 MiB | 117.7 MiB | +3.2 % |  |
| 1,000 streams | Overhead p50 | 172 µs | 171 µs | −0.6 % |  |
| 1,000 streams | Added time to first byte p50 | 13.5 ms | 14.5 ms | +7.7 % |  |
| 1,000 streams | Added time to first byte p99 | 36.4 ms | 41.3 ms | +13.5 % |  |
| 1,000 streams | Memory per open stream | 80.5 KiB | 78.1 KiB | −3.0 % |  |
| 1,000 streams | Peak memory | 194.7 MiB | 196.8 MiB | +1.1 % |  |
| 5,000 streams | Overhead p50 | 173 µs | 181 µs | +4.6 % |  |
| 5,000 streams | Added time to first byte p50 | 30.8 ms | 34.0 ms | +10.5 % |  |
| 5,000 streams | Added time to first byte p99 | 245 ms | 288 ms | +17.2 % |  |
| 5,000 streams | Memory per open stream | 83.0 KiB | 82.7 KiB | −0.4 % |  |
| 5,000 streams | Peak memory | 545.4 MiB | 544.2 MiB | −0.2 % |  |
| Cancellation | Disconnect to upstream closed p50 | 610 µs | 610 µs | −0.1 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.78 ms | 2.55 ms | +43.9 % | regression |
| Slow clients | Growth per stream | 125.9 KiB | 132.9 KiB | +5.6 % |  |
| Slow clients | Overhead p50 | 171 µs | 173 µs | +1.2 % |  |
| Mixed | Requests/s | 595 | 617 | +3.7 % |  |
| Mixed | Overhead p99 | 1.82 ms | 2.00 ms | +9.8 % |  |
| MCP portal | Calls/s | 6,428 | 6,482 | +0.8 % |  |
| MCP portal | Overhead p50 | 68 µs | 70 µs | +2.9 % |  |
| MCP portal | Gateway CPU per call | 336 µs | 339 µs | +0.8 % |  |
| Agent session | Overhead p50, back to back | 1.09 ms | 1.12 ms | +2.1 % |  |
| Agent session | Overhead p50, paced | 1.22 ms | 1.24 ms | +1.6 % |  |
| Agent session | Overhead p50, after a pause | 3.09 ms | 3.53 ms | +14.3 % |  |
| Agent session | Overhead p50, late turn | 39.1 ms | 39.4 ms | +0.9 % |  |
| Built-in rules | Scanned | 55.3 MiB/s | 53.1 MiB/s | −4.1 % |  |

**1 regressions past 10 %:** Cancellation: Disconnect to upstream closed p99.

Runs with problems:

- 0.10.0, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.9.0, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.9.0, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.0, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.0, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.9.0, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

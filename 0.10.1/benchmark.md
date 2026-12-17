## Kaeso 0.10.1 against 0.10.0

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.10.1 is worse than every run of 0.10.0.

| | |
| --- | --- |
| Builds | 0.10.1 at `d72b1a1b0fc5`, 0.10.0 at `8072cb7159ad`, release profile |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.10.0 | 0.10.1 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 3,718 | 3,751 | +0.9 % |  |
| Baseline | Overhead p50 | 141 µs | 140 µs | −0.7 % |  |
| Baseline | Overhead p99 | 2.28 ms | 2.25 ms | −1.4 % |  |
| Baseline | Added latency p50 | 13.7 ms | 13.9 ms | +1.8 % |  |
| Baseline | Gateway CPU per request | 704 µs | 704 µs | −0.1 % |  |
| 100 streams | Overhead p50 | 172 µs | 179 µs | +4.1 % |  |
| 100 streams | Added time to first byte p50 | 8.65 ms | 10.7 ms | +24.1 % |  |
| 100 streams | Added time to first byte p99 | 22.9 ms | 23.6 ms | +2.9 % |  |
| 100 streams | Memory per open stream | 104.6 KiB | 113.4 KiB | +8.5 % |  |
| 100 streams | Peak memory | 115.7 MiB | 118.0 MiB | +2.0 % |  |
| 1,000 streams | Overhead p50 | 171 µs | 167 µs | −2.3 % |  |
| 1,000 streams | Added time to first byte p50 | 17.2 ms | 14.4 ms | −16.6 % |  |
| 1,000 streams | Added time to first byte p99 | 47.2 ms | 44.8 ms | −5.0 % |  |
| 1,000 streams | Memory per open stream | 80.1 KiB | 80.5 KiB | +0.4 % |  |
| 1,000 streams | Peak memory | 194.6 MiB | 193.9 MiB | −0.3 % |  |
| 5,000 streams | Overhead p50 | 179 µs | 178 µs | −0.6 % |  |
| 5,000 streams | Added time to first byte p50 | 40.6 ms | 40.4 ms | −0.3 % |  |
| 5,000 streams | Added time to first byte p99 | 311 ms | 313 ms | +0.5 % |  |
| 5,000 streams | Memory per open stream | 82.7 KiB | 80.7 KiB | −2.4 % |  |
| 5,000 streams | Peak memory | 552.8 MiB | 546.2 MiB | −1.2 % |  |
| Cancellation | Disconnect to upstream closed p50 | 606 µs | 664 µs | +9.4 % |  |
| Cancellation | Disconnect to upstream closed p99 | 2.81 ms | 2.76 ms | −1.9 % |  |
| Slow clients | Growth per stream | 129.9 KiB | 127.8 KiB | −1.6 % |  |
| Slow clients | Overhead p50 | 172 µs | 172 µs | ±0.0 % |  |
| Mixed | Requests/s | 945 | 694 | −26.5 % |  |
| Mixed | Overhead p99 | 1.88 ms | 2.01 ms | +6.8 % |  |
| MCP portal | Calls/s | 5,999 | 6,045 | +0.8 % |  |
| MCP portal | Overhead p50 | 70 µs | 68 µs | −2.9 % |  |
| MCP portal | Gateway CPU per call | 347 µs | 340 µs | −2.1 % |  |
| Agent session | Overhead p50, back to back | 1.26 ms | 1.27 ms | +0.9 % |  |
| Agent session | Overhead p50, paced | 1.22 ms | 1.20 ms | −1.6 % |  |
| Agent session | Overhead p50, after a pause | 3.43 ms | 4.49 ms | +30.8 % |  |
| Agent session | Overhead p50, late turn | 41.2 ms | 41.1 ms | −0.4 % |  |
| Built-in rules | Scanned | 54.0 MiB/s | 46.8 MiB/s | −13.4 % |  |

No regression past 10 %.

Runs with problems:

- 0.10.1, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.0, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.0, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.1, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.1, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.0, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

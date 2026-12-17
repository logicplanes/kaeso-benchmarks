## Kaeso 0.7.8 against 0.7.7

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.7.8 is worse than every run of 0.7.7.

| | |
| --- | --- |
| Builds | 0.7.8 at `66c443edf28b`, 0.7.7 at `a468c57baeeb`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.7.7 | 0.7.8 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 3,804 | 3,985 | +4.8 % |  |
| Baseline | Overhead p50 | 151 µs | 129 µs | −14.6 % |  |
| Baseline | Overhead p99 | 2.10 ms | 2.16 ms | +2.9 % |  |
| Baseline | Added latency p50 | 13.6 ms | 12.8 ms | −5.3 % |  |
| Baseline | Gateway CPU per request | 698 µs | 636 µs | −8.9 % |  |
| 100 streams | Overhead p50 | 204 µs | 162 µs | −20.6 % |  |
| 100 streams | Added time to first byte p50 | 11.5 ms | 11.2 ms | −2.4 % |  |
| 100 streams | Added time to first byte p99 | 27.6 ms | 24.7 ms | −10.5 % |  |
| 100 streams | Memory per open stream | 119.8 KiB | 91.5 KiB | −23.6 % |  |
| 100 streams | Peak memory | 117.8 MiB | 106.1 MiB | −9.9 % |  |
| 1,000 streams | Overhead p50 | 179 µs | 159 µs | −11.2 % |  |
| 1,000 streams | Added time to first byte p50 | 15.4 ms | 15.7 ms | +2.0 % |  |
| 1,000 streams | Added time to first byte p99 | 47.1 ms | 40.7 ms | −13.6 % |  |
| 1,000 streams | Memory per open stream | 84.0 KiB | 83.4 KiB | −0.8 % |  |
| 1,000 streams | Peak memory | 194.0 MiB | 192.0 MiB | −1.1 % |  |
| 5,000 streams | Overhead p50 | 187 µs | 166 µs | −11.2 % |  |
| 5,000 streams | Added time to first byte p50 | 39.5 ms | 29.9 ms | −24.3 % |  |
| 5,000 streams | Added time to first byte p99 | 310 ms | 243 ms | −21.6 % |  |
| 5,000 streams | Memory per open stream | 85.5 KiB | 86.9 KiB | +1.6 % |  |
| 5,000 streams | Peak memory | 565.1 MiB | 555.2 MiB | −1.7 % |  |
| Cancellation | Disconnect to upstream closed p50 | 561 µs | 557 µs | −0.8 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.97 ms | 1.97 ms | −0.2 % |  |
| Slow clients | Growth per stream | 124.5 KiB | 129.2 KiB | +3.8 % |  |
| Slow clients | Overhead p50 | 177 µs | 160 µs | −9.6 % |  |
| Mixed | Requests/s | 641 | 690 | +7.7 % |  |
| Mixed | Overhead p99 | 2.27 ms | 1.66 ms | −26.7 % |  |
| MCP portal | Calls/s | 6,356 | 6,445 | +1.4 % |  |
| MCP portal | Overhead p50 | 64 µs | 62 µs | −3.1 % |  |
| MCP portal | Gateway CPU per call | 328 µs | 323 µs | −1.6 % |  |
| Agent session | Overhead p50, back to back | 1.03 ms | 931 µs | −9.5 % |  |
| Agent session | Overhead p50, paced | 1.14 ms | 1.04 ms | −8.2 % |  |
| Agent session | Overhead p50, after a pause | 2.92 ms | 3.10 ms | +6.0 % |  |
| Agent session | Overhead p50, late turn | 36.9 ms | 32.5 ms | −11.9 % |  |
| Built-in rules | Scanned | 52.4 MiB/s | 54.0 MiB/s | +2.9 % |  |

No regression past 10 %.

Runs with problems:

- 0.7.8, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.7, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.8, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.7, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.8, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.7, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

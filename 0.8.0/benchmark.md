## Kaeso 0.8.0 against 0.7.9

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.8.0 is worse than every run of 0.7.9.

| | |
| --- | --- |
| Builds | 0.8.0 at `40fbc3b51efa`, 0.7.9 at `e6323d78b22d`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.7.9 | 0.8.0 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,038 | 3,907 | −3.3 % |  |
| Baseline | Overhead p50 | 126 µs | 131 µs | +4.0 % |  |
| Baseline | Overhead p99 | 2.26 ms | 2.19 ms | −2.8 % |  |
| Baseline | Added latency p50 | 12.6 ms | 12.9 ms | +2.2 % |  |
| Baseline | Gateway CPU per request | 626 µs | 651 µs | +4.0 % |  |
| 100 streams | Overhead p50 | 166 µs | 173 µs | +4.2 % |  |
| 100 streams | Added time to first byte p50 | 11.6 ms | 9.47 ms | −18.7 % |  |
| 100 streams | Added time to first byte p99 | 26.0 ms | 24.1 ms | −7.2 % |  |
| 100 streams | Memory per open stream | 90.6 KiB | 108.4 KiB | +19.6 % | regression |
| 100 streams | Peak memory | 106.6 MiB | 107.0 MiB | +0.4 % |  |
| 1,000 streams | Overhead p50 | 157 µs | 159 µs | +1.3 % |  |
| 1,000 streams | Added time to first byte p50 | 15.1 ms | 14.9 ms | −0.8 % |  |
| 1,000 streams | Added time to first byte p99 | 42.0 ms | 44.3 ms | +5.4 % |  |
| 1,000 streams | Memory per open stream | 84.7 KiB | 84.4 KiB | −0.3 % |  |
| 1,000 streams | Peak memory | 193.0 MiB | 195.2 MiB | +1.1 % |  |
| 5,000 streams | Overhead p50 | 164 µs | 167 µs | +1.8 % |  |
| 5,000 streams | Added time to first byte p50 | 33.1 ms | 33.5 ms | +1.4 % |  |
| 5,000 streams | Added time to first byte p99 | 257 ms | 257 ms | −0.3 % |  |
| 5,000 streams | Memory per open stream | 84.6 KiB | 86.6 KiB | +2.3 % |  |
| 5,000 streams | Peak memory | 557.4 MiB | 562.6 MiB | +0.9 % |  |
| Cancellation | Disconnect to upstream closed p50 | 553 µs | 531 µs | −3.9 % |  |
| Cancellation | Disconnect to upstream closed p99 | 2.08 ms | 1.76 ms | −15.0 % |  |
| Slow clients | Growth per stream | 131.2 KiB | 133.4 KiB | +1.6 % |  |
| Slow clients | Overhead p50 | 155 µs | 160 µs | +3.2 % |  |
| Mixed | Requests/s | 817 | 1,230 | +50.5 % |  |
| Mixed | Overhead p99 | 1.40 ms | 1.64 ms | +17.2 % |  |
| MCP portal | Calls/s | 6,428 | 6,334 | −1.5 % |  |
| MCP portal | Overhead p50 | 61 µs | 67 µs | +9.8 % |  |
| MCP portal | Gateway CPU per call | 317 µs | 333 µs | +5.0 % |  |
| Agent session | Overhead p50, back to back | 903 µs | 1.09 ms | +21.0 % | regression |
| Agent session | Overhead p50, paced | 1.03 ms | 1.18 ms | +14.8 % | regression |
| Agent session | Overhead p50, after a pause | 5.97 ms | 5.53 ms | −7.3 % |  |
| Agent session | Overhead p50, late turn | 31.5 ms | 36.9 ms | +17.1 % | regression |
| Built-in rules | Scanned | 56.3 MiB/s | 56.6 MiB/s | +0.5 % |  |

**4 regressions past 10 %:** 100 streams: Memory per open stream; Agent session: Overhead p50, back to back; Agent session: Overhead p50, paced; Agent session: Overhead p50, late turn.

Runs with problems:

- 0.8.0, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.9, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.8.0, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.9, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.8.0, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.9, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

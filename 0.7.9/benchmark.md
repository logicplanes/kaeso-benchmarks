## Kaeso 0.7.9 against 0.7.8

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.7.9 is worse than every run of 0.7.8.

| | |
| --- | --- |
| Builds | 0.7.9 at `e6323d78b22d`, 0.7.8 at `66c443edf28b`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.7.8 | 0.7.9 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,148 | 4,034 | −2.8 % |  |
| Baseline | Overhead p50 | 125 µs | 129 µs | +3.2 % |  |
| Baseline | Overhead p99 | 2.10 ms | 2.09 ms | −0.5 % |  |
| Baseline | Added latency p50 | 12.3 ms | 12.7 ms | +2.8 % |  |
| Baseline | Gateway CPU per request | 619 µs | 634 µs | +2.4 % |  |
| 100 streams | Overhead p50 | 170 µs | 163 µs | −4.1 % |  |
| 100 streams | Added time to first byte p50 | 9.25 ms | 9.48 ms | +2.5 % |  |
| 100 streams | Added time to first byte p99 | 22.7 ms | 27.0 ms | +18.6 % |  |
| 100 streams | Memory per open stream | 99.1 KiB | -0.8 KiB | −100.8 % |  |
| 100 streams | Peak memory | 104.6 MiB | 106.1 MiB | +1.5 % |  |
| 1,000 streams | Overhead p50 | 154 µs | 160 µs | +3.9 % |  |
| 1,000 streams | Added time to first byte p50 | 12.2 ms | 14.8 ms | +21.1 % |  |
| 1,000 streams | Added time to first byte p99 | 36.6 ms | 34.0 ms | −7.0 % |  |
| 1,000 streams | Memory per open stream | 84.7 KiB | 84.4 KiB | −0.4 % |  |
| 1,000 streams | Peak memory | 189.6 MiB | 190.3 MiB | +0.4 % |  |
| 5,000 streams | Overhead p50 | 163 µs | 166 µs | +1.8 % |  |
| 5,000 streams | Added time to first byte p50 | 27.9 ms | 31.4 ms | +12.5 % |  |
| 5,000 streams | Added time to first byte p99 | 254 ms | 253 ms | −0.4 % |  |
| 5,000 streams | Memory per open stream | 85.9 KiB | 87.1 KiB | +1.3 % |  |
| 5,000 streams | Peak memory | 555.4 MiB | 557.9 MiB | +0.5 % |  |
| Cancellation | Disconnect to upstream closed p50 | 538 µs | 542 µs | +0.8 % |  |
| Cancellation | Disconnect to upstream closed p99 | 2.79 ms | 2.34 ms | −16.2 % |  |
| Slow clients | Growth per stream | 128.6 KiB | 134.7 KiB | +4.7 % |  |
| Slow clients | Overhead p50 | 158 µs | 158 µs | ±0.0 % |  |
| Mixed | Requests/s | 507 | 670 | +32.1 % |  |
| Mixed | Overhead p99 | 1.89 ms | 1.68 ms | −10.8 % |  |
| MCP portal | Calls/s | 6,505 | 6,486 | −0.3 % |  |
| MCP portal | Overhead p50 | 61 µs | 62 µs | +1.6 % |  |
| MCP portal | Gateway CPU per call | 316 µs | 322 µs | +1.9 % |  |
| Agent session | Overhead p50, back to back | 913 µs | 897 µs | −1.8 % |  |
| Agent session | Overhead p50, paced | 1.05 ms | 1.05 ms | +0.7 % |  |
| Agent session | Overhead p50, after a pause | 5.55 ms | 3.95 ms | −29.0 % |  |
| Agent session | Overhead p50, late turn | 29.6 ms | 31.8 ms | +7.5 % |  |
| Built-in rules | Scanned | 50.3 MiB/s | 55.6 MiB/s | +10.7 % |  |

No regression past 10 %.

Runs with problems:

- 0.7.9, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.8, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.9, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.8, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.9, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.8, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

## Kaeso 0.8.1 against 0.8.0

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.8.1 is worse than every run of 0.8.0.

| | |
| --- | --- |
| Builds | 0.8.1 at `daa1b5cc4ee8`, 0.8.0 at `40fbc3b51efa`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.8.0 | 0.8.1 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,007 | 3,907 | −2.5 % |  |
| Baseline | Overhead p50 | 125 µs | 130 µs | +4.0 % |  |
| Baseline | Overhead p99 | 2.22 ms | 2.19 ms | −1.2 % |  |
| Baseline | Added latency p50 | 12.7 ms | 12.9 ms | +1.5 % |  |
| Baseline | Gateway CPU per request | 636 µs | 654 µs | +2.8 % |  |
| 100 streams | Overhead p50 | 160 µs | 168 µs | +5.0 % |  |
| 100 streams | Added time to first byte p50 | 12.0 ms | 7.88 ms | −34.5 % |  |
| 100 streams | Added time to first byte p99 | 24.0 ms | 22.4 ms | −6.6 % |  |
| 100 streams | Memory per open stream | 93.3 KiB | 103.3 KiB | +10.7 % |  |
| 100 streams | Peak memory | 108.3 MiB | 114.4 MiB | +5.6 % |  |
| 1,000 streams | Overhead p50 | 156 µs | 156 µs | ±0.0 % |  |
| 1,000 streams | Added time to first byte p50 | 14.7 ms | 17.2 ms | +17.6 % |  |
| 1,000 streams | Added time to first byte p99 | 36.8 ms | 44.6 ms | +21.3 % |  |
| 1,000 streams | Memory per open stream | 83.3 KiB | 79.4 KiB | −4.7 % |  |
| 1,000 streams | Peak memory | 193.3 MiB | 195.3 MiB | +1.1 % |  |
| 5,000 streams | Overhead p50 | 161 µs | 162 µs | +0.6 % |  |
| 5,000 streams | Added time to first byte p50 | 24.5 ms | 38.3 ms | +56.2 % |  |
| 5,000 streams | Added time to first byte p99 | 257 ms | 273 ms | +5.9 % |  |
| 5,000 streams | Memory per open stream | 86.8 KiB | 82.4 KiB | −5.1 % |  |
| 5,000 streams | Peak memory | 563.1 MiB | 544.0 MiB | −3.4 % |  |
| Cancellation | Disconnect to upstream closed p50 | 533 µs | 501 µs | −6.1 % |  |
| Cancellation | Disconnect to upstream closed p99 | 2.16 ms | 2.26 ms | +4.5 % |  |
| Slow clients | Growth per stream | 131.5 KiB | 123.8 KiB | −5.8 % |  |
| Slow clients | Overhead p50 | 155 µs | 158 µs | +1.9 % |  |
| Mixed | Requests/s | 666 | 588 | −11.8 % |  |
| Mixed | Overhead p99 | 1.67 ms | 1.96 ms | +17.2 % |  |
| MCP portal | Calls/s | 6,451 | 6,366 | −1.3 % |  |
| MCP portal | Overhead p50 | 65 µs | 67 µs | +3.1 % |  |
| MCP portal | Gateway CPU per call | 321 µs | 329 µs | +2.5 % |  |
| Agent session | Overhead p50, back to back | 1.04 ms | 1.05 ms | +1.0 % |  |
| Agent session | Overhead p50, paced | 1.15 ms | 1.17 ms | +1.9 % |  |
| Agent session | Overhead p50, after a pause | 3.97 ms | 5.31 ms | +33.7 % |  |
| Agent session | Overhead p50, late turn | 40.0 ms | 38.2 ms | −4.5 % |  |
| Built-in rules | Scanned | 55.2 MiB/s | 52.0 MiB/s | −6.0 % |  |

No regression past 10 %.

Runs with problems:

- 0.8.1, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.8.0, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.8.1, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.8.0, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.8.1, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.8.0, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

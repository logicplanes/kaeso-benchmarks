## Kaeso 0.10.0 against 0.9.0

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.10.0 is worse than every run of 0.9.0.

| | |
| --- | --- |
| Builds | 0.10.0 at `8072cb7159ad`, 0.9.0 at `8de9cf4b796f`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8358 CPU @ 2.60GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.9.0 | 0.10.0 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,723 | 4,676 | −1.0 % |  |
| Baseline | Overhead p50 | 115 µs | 121 µs | +5.2 % |  |
| Baseline | Overhead p99 | 1.66 ms | 1.79 ms | +7.8 % |  |
| Baseline | Added latency p50 | 11.1 ms | 11.4 ms | +2.4 % |  |
| Baseline | Gateway CPU per request | 555 µs | 566 µs | +2.1 % |  |
| 100 streams | Overhead p50 | 138 µs | 140 µs | +1.4 % |  |
| 100 streams | Added time to first byte p50 | 8.12 ms | 9.51 ms | +17.1 % |  |
| 100 streams | Added time to first byte p99 | 19.2 ms | 21.3 ms | +11.0 % |  |
| 100 streams | Memory per open stream | 108.2 KiB | 104.6 KiB | −3.3 % |  |
| 100 streams | Peak memory | 114.3 MiB | 118.1 MiB | +3.4 % |  |
| 1,000 streams | Overhead p50 | 137 µs | 141 µs | +2.9 % |  |
| 1,000 streams | Added time to first byte p50 | 10.6 ms | 11.9 ms | +12.2 % |  |
| 1,000 streams | Added time to first byte p99 | 33.3 ms | 33.8 ms | +1.5 % |  |
| 1,000 streams | Memory per open stream | 80.5 KiB | 78.4 KiB | −2.5 % |  |
| 1,000 streams | Peak memory | 188.9 MiB | 194.0 MiB | +2.7 % |  |
| 5,000 streams | Overhead p50 | 138 µs | 144 µs | +4.3 % |  |
| 5,000 streams | Added time to first byte p50 | 23.1 ms | 23.1 ms | +0.0 % |  |
| 5,000 streams | Added time to first byte p99 | 180 ms | 134 ms | −25.7 % |  |
| 5,000 streams | Memory per open stream | 83.7 KiB | 83.6 KiB | −0.1 % |  |
| 5,000 streams | Peak memory | 535.7 MiB | 544.7 MiB | +1.7 % |  |
| Cancellation | Disconnect to upstream closed p50 | 502 µs | 489 µs | −2.6 % |  |
| Cancellation | Disconnect to upstream closed p99 | 2.20 ms | 1.52 ms | −30.7 % |  |
| Slow clients | Growth per stream | 128.6 KiB | 132.5 KiB | +3.0 % |  |
| Slow clients | Overhead p50 | 137 µs | 143 µs | +4.4 % |  |
| Mixed | Requests/s | 84.0 | 760 | +804.5 % |  |
| Mixed | Overhead p99 | 3.05 ms | 1.34 ms | −56.0 % |  |
| MCP portal | Calls/s | 8,036 | 8,020 | −0.2 % |  |
| MCP portal | Overhead p50 | 56 µs | 58 µs | +3.6 % |  |
| MCP portal | Gateway CPU per call | 265 µs | 267 µs | +1.1 % |  |
| Agent session | Overhead p50, back to back | 907 µs | 934 µs | +3.0 % |  |
| Agent session | Overhead p50, paced | 1.01 ms | 1.04 ms | +2.6 % |  |
| Agent session | Overhead p50, after a pause | 3.83 ms | 4.85 ms | +26.6 % | regression |
| Agent session | Overhead p50, late turn | 32.3 ms | 31.5 ms | −2.5 % |  |
| Built-in rules | Scanned | 64.1 MiB/s | 66.8 MiB/s | +4.2 % |  |

**1 regressions past 10 %:** Agent session: Overhead p50, after a pause.

Runs with problems:

- 0.10.0, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.9.0, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.0, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.9.0, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.10.0, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.9.0, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

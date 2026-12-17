## Kaeso 0.7.3 against 0.7.2

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.7.3 is worse than every run of 0.7.2.

| | |
| --- | --- |
| Builds | 0.7.3 at `75a7d60c4d76`, 0.7.2 at `fbc0b12be0ff`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.7.2 | 0.7.3 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,802 | 4,675 | −2.6 % |  |
| Baseline | Overhead p50 | 117 µs | 129 µs | +10.3 % | regression |
| Baseline | Overhead p99 | 1.45 ms | 1.64 ms | +13.3 % |  |
| Baseline | Added latency p50 | 10.8 ms | 11.1 ms | +2.5 % |  |
| Baseline | Gateway CPU per request | 562 µs | 581 µs | +3.3 % |  |
| 100 streams | Overhead p50 | 152 µs | 159 µs | +4.6 % |  |
| 100 streams | Added time to first byte p50 | 10.8 ms | 10.2 ms | −5.7 % |  |
| 100 streams | Added time to first byte p99 | 22.8 ms | 22.9 ms | +0.4 % |  |
| 100 streams | Memory per open stream | 79.4 KiB | 86.8 KiB | +9.3 % |  |
| 100 streams | Peak memory | 100.3 MiB | 108.4 MiB | +8.1 % |  |
| 1,000 streams | Overhead p50 | 137 µs | 147 µs | +7.3 % |  |
| 1,000 streams | Added time to first byte p50 | 13.8 ms | 17.4 ms | +25.9 % |  |
| 1,000 streams | Added time to first byte p99 | 35.2 ms | 40.1 ms | +13.9 % |  |
| 1,000 streams | Memory per open stream | 53.8 KiB | 76.5 KiB | +42.1 % |  |
| 1,000 streams | Peak memory | 179.6 MiB | 187.8 MiB | +4.5 % |  |
| 5,000 streams | Overhead p50 | 139 µs | 151 µs | +8.6 % |  |
| 5,000 streams | Added time to first byte p50 | 15.5 ms | 22.1 ms | +42.6 % | regression |
| 5,000 streams | Added time to first byte p99 | 209 ms | 170 ms | −18.4 % |  |
| 5,000 streams | Memory per open stream | 79.2 KiB | 83.2 KiB | +5.0 % |  |
| 5,000 streams | Peak memory | 527.4 MiB | 540.4 MiB | +2.5 % |  |
| Cancellation | Disconnect to upstream closed p50 | 447 µs | 435 µs | −2.6 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.42 ms | 1.55 ms | +8.9 % |  |
| Slow clients | Growth per stream | 126.5 KiB | 125.7 KiB | −0.7 % |  |
| Slow clients | Overhead p50 | 137 µs | 147 µs | +7.3 % |  |
| Mixed | Requests/s | 719 | 872 | +21.3 % |  |
| Mixed | Overhead p99 | 1.43 ms | 1.31 ms | −7.8 % |  |
| MCP portal | Calls/s | 7,956 | 7,849 | −1.3 % |  |
| MCP portal | Overhead p50 | 55 µs | 56 µs | +1.8 % |  |
| MCP portal | Gateway CPU per call | 275 µs | 282 µs | +2.7 % |  |
| Agent session | Overhead p50, back to back | 775 µs | 800 µs | +3.2 % |  |
| Agent session | Overhead p50, paced | 929 µs | 951 µs | +2.4 % |  |
| Agent session | Overhead p50, after a pause | 4.57 ms | 5.12 ms | +12.0 % | regression |
| Agent session | Overhead p50, late turn | 34.6 ms | 33.9 ms | −1.9 % |  |
| Built-in rules | Scanned | 1.8 MiB/s | 1.8 MiB/s | +0.5 % |  |

**3 regressions past 10 %:** Baseline: Overhead p50; 5,000 streams: Added time to first byte p50; Agent session: Overhead p50, after a pause.

Runs with problems:

- 0.7.3, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.2, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.3, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.2, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.3, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.2, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

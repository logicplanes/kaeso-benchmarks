## Kaeso 0.7.0 against 0.6.0

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.7.0 is worse than every run of 0.6.0.

| | |
| --- | --- |
| Builds | 0.7.0 at `c4f2efe291ec`, 0.6.0 at `ddbfbd936188`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.6.0 | 0.7.0 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,364 | 4,748 | +8.8 % |  |
| Baseline | Overhead p50 | 97 µs | 115 µs | +18.6 % | regression |
| Baseline | Overhead p99 | 1.12 ms | 1.40 ms | +25.1 % | regression |
| Baseline | Added latency p50 | 11.7 ms | 10.8 ms | −7.6 % |  |
| Baseline | Gateway CPU per request | 600 µs | 569 µs | −5.1 % |  |
| 100 streams | Overhead p50 | 118 µs | 137 µs | +16.1 % | regression |
| 100 streams | Added time to first byte p50 | 9.13 ms | 11.5 ms | +25.7 % |  |
| 100 streams | Added time to first byte p99 | 17.1 ms | 23.4 ms | +36.4 % |  |
| 100 streams | Memory per open stream | 95.3 KiB | 112.8 KiB | +18.3 % |  |
| 100 streams | Peak memory | 106.8 MiB | 104.7 MiB | −2.0 % |  |
| 1,000 streams | Overhead p50 | 120 µs | 136 µs | +13.3 % | regression |
| 1,000 streams | Added time to first byte p50 | 20.2 ms | 27.3 ms | +35.1 % |  |
| 1,000 streams | Added time to first byte p99 | 53.2 ms | 75.5 ms | +42.0 % | regression |
| 1,000 streams | Memory per open stream | 95.4 KiB | 105.3 KiB | +10.4 % | regression |
| 1,000 streams | Peak memory | 195.6 MiB | 199.2 MiB | +1.8 % |  |
| 5,000 streams | Overhead p50 | 121 µs | 142 µs | +17.4 % | regression |
| 5,000 streams | Added time to first byte p50 | 44.7 ms | 96.3 ms | +115.5 % | regression |
| 5,000 streams | Added time to first byte p99 | 488 ms | 773 ms | +58.3 % | regression |
| 5,000 streams | Memory per open stream | 100.8 KiB | 108.0 KiB | +7.1 % |  |
| 5,000 streams | Peak memory | 614.1 MiB | 663.1 MiB | +8.0 % |  |
| Cancellation | Disconnect to upstream closed p50 | 580 µs | 451 µs | −22.3 % |  |
| Cancellation | Disconnect to upstream closed p99 | 2.61 ms | 2.39 ms | −8.3 % |  |
| Slow clients | Growth per stream | 327.0 KiB | 293.1 KiB | −10.4 % |  |
| Slow clients | Overhead p50 | 120 µs | 138 µs | +15.0 % | regression |
| Mixed | Requests/s | 737 | 58.9 | −92.0 % |  |
| Mixed | Overhead p99 | 989 µs | 2.56 ms | +158.3 % |  |
| MCP portal | Calls/s | 7,556 | 7,866 | +4.1 % |  |
| MCP portal | Overhead p50 | 52 µs | 55 µs | +5.8 % |  |
| MCP portal | Gateway CPU per call | 296 µs | 281 µs | −5.0 % |  |
| Agent session | Overhead p50, back to back | 854 µs | 769 µs | −10.0 % |  |
| Agent session | Overhead p50, paced | 1.01 ms | 940 µs | −7.1 % |  |
| Agent session | Overhead p50, after a pause | 12.5 ms | 3.48 ms | −72.2 % |  |
| Agent session | Overhead p50, late turn | n/a | 33.0 ms | n/a |  |
| Built-in rules | Scanned | n/a | 1.8 MiB/s | n/a |  |

**10 regressions past 10 %:** Baseline: Overhead p50; Baseline: Overhead p99; 100 streams: Overhead p50; 1,000 streams: Overhead p50; 1,000 streams: Added time to first byte p99; 1,000 streams: Memory per open stream; 5,000 streams: Overhead p50; 5,000 streams: Added time to first byte p50; 5,000 streams: Added time to first byte p99; Slow clients: Overhead p50.

Runs with problems:

- 0.7.0, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.6.0, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.0, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.6.0, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.0, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.6.0, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

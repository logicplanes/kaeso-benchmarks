## Kaeso 0.9.0 against 0.8.1

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.9.0 is worse than every run of 0.8.1.

| | |
| --- | --- |
| Builds | 0.9.0 at `8de9cf4b796f`, 0.8.1 at `daa1b5cc4ee8`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8358 CPU @ 2.60GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.8.1 | 0.9.0 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,945 | 4,780 | −3.3 % |  |
| Baseline | Overhead p50 | 113 µs | 114 µs | +0.9 % |  |
| Baseline | Overhead p99 | 1.56 ms | 1.74 ms | +11.5 % |  |
| Baseline | Added latency p50 | 10.7 ms | 11.0 ms | +2.8 % |  |
| Baseline | Gateway CPU per request | 544 µs | 542 µs | −0.4 % |  |
| 100 streams | Overhead p50 | 141 µs | 141 µs | ±0.0 % |  |
| 100 streams | Added time to first byte p50 | 8.88 ms | 6.95 ms | −21.7 % |  |
| 100 streams | Added time to first byte p99 | 20.6 ms | 17.9 ms | −12.8 % |  |
| 100 streams | Memory per open stream | 111.0 KiB | 93.6 KiB | −15.7 % |  |
| 100 streams | Peak memory | 113.9 MiB | 114.4 MiB | +0.4 % |  |
| 1,000 streams | Overhead p50 | 141 µs | 132 µs | −6.4 % |  |
| 1,000 streams | Added time to first byte p50 | 13.5 ms | 13.2 ms | −2.0 % |  |
| 1,000 streams | Added time to first byte p99 | 34.1 ms | 42.2 ms | +24.0 % |  |
| 1,000 streams | Memory per open stream | 80.2 KiB | 79.7 KiB | −0.5 % |  |
| 1,000 streams | Peak memory | 190.2 MiB | 190.3 MiB | +0.1 % |  |
| 5,000 streams | Overhead p50 | 136 µs | 139 µs | +2.2 % |  |
| 5,000 streams | Added time to first byte p50 | 19.8 ms | 21.5 ms | +8.6 % |  |
| 5,000 streams | Added time to first byte p99 | 157 ms | 150 ms | −4.6 % |  |
| 5,000 streams | Memory per open stream | 83.3 KiB | 81.7 KiB | −1.9 % |  |
| 5,000 streams | Peak memory | 539.7 MiB | 538.2 MiB | −0.3 % |  |
| Cancellation | Disconnect to upstream closed p50 | 479 µs | 462 µs | −3.5 % |  |
| Cancellation | Disconnect to upstream closed p99 | 1.61 ms | 1.45 ms | −10.2 % |  |
| Slow clients | Growth per stream | 127.8 KiB | 131.7 KiB | +3.1 % |  |
| Slow clients | Overhead p50 | 131 µs | 139 µs | +6.1 % |  |
| Mixed | Requests/s | 830 | 72.8 | −91.2 % | regression |
| Mixed | Overhead p99 | 1.24 ms | 3.16 ms | +154.3 % | regression |
| MCP portal | Calls/s | 8,020 | 7,861 | −2.0 % |  |
| MCP portal | Overhead p50 | 55 µs | 57 µs | +3.6 % |  |
| MCP portal | Gateway CPU per call | 259 µs | 265 µs | +2.3 % |  |
| Agent session | Overhead p50, back to back | 877 µs | 925 µs | +5.5 % |  |
| Agent session | Overhead p50, paced | 1.00 ms | 1.01 ms | +1.4 % |  |
| Agent session | Overhead p50, after a pause | 4.26 ms | 2.45 ms | −42.6 % |  |
| Agent session | Overhead p50, late turn | 31.5 ms | 32.8 ms | +4.2 % |  |
| Built-in rules | Scanned | 65.5 MiB/s | 66.9 MiB/s | +2.1 % |  |

**2 regressions past 10 %:** Mixed: Requests/s; Mixed: Overhead p99.

Runs with problems:

- 0.9.0, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.8.1, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.9.0, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.8.1, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.9.0, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.8.1, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

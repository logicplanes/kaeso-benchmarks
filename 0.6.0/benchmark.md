## Kaeso 0.6.0 against 0.5.6

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.6.0 is worse than every run of 0.5.6.

| | |
| --- | --- |
| Builds | 0.6.0 at `ddbfbd936188`, 0.5.6 at `4e1f7cd0ca14`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.5.6 | 0.6.0 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,098 | 3,661 | −10.7 % | regression |
| Baseline | Overhead p50 | 91 µs | 110 µs | +20.9 % | regression |
| Baseline | Overhead p99 | 1.18 ms | 1.24 ms | +5.2 % |  |
| Baseline | Added latency p50 | n/a | 14.1 ms | n/a |  |
| Baseline | Gateway CPU per request | n/a | 694 µs | n/a |  |
| 100 streams | Overhead p50 | 103 µs | 132 µs | +28.2 % | regression |
| 100 streams | Added time to first byte p50 | 10.4 ms | 10.6 ms | +1.8 % |  |
| 100 streams | Added time to first byte p99 | 21.0 ms | 23.0 ms | +9.5 % |  |
| 100 streams | Memory per open stream | 77.0 KiB | 94.9 KiB | +23.2 % | regression |
| 100 streams | Peak memory | 77.2 MiB | 108.3 MiB | +40.3 % | regression |
| 1,000 streams | Overhead p50 | 103 µs | 135 µs | +31.1 % | regression |
| 1,000 streams | Added time to first byte p50 | 20.5 ms | 24.9 ms | +21.6 % | regression |
| 1,000 streams | Added time to first byte p99 | 56.5 ms | 57.6 ms | +2.0 % |  |
| 1,000 streams | Memory per open stream | 84.4 KiB | 95.7 KiB | +13.4 % | regression |
| 1,000 streams | Peak memory | 157.5 MiB | 199.4 MiB | +26.7 % | regression |
| 5,000 streams | Overhead p50 | 108 µs | 141 µs | +30.6 % | regression |
| 5,000 streams | Added time to first byte p50 | 66.7 ms | 65.3 ms | −2.0 % |  |
| 5,000 streams | Added time to first byte p99 | 531 ms | 560 ms | +5.4 % |  |
| 5,000 streams | Memory per open stream | 91.6 KiB | 103.1 KiB | +12.5 % | regression |
| 5,000 streams | Peak memory | 512.7 MiB | 596.4 MiB | +16.3 % | regression |
| Cancellation | Disconnect to upstream closed p50 | 738 µs | 841 µs | +14.0 % | regression |
| Cancellation | Disconnect to upstream closed p99 | 3.29 ms | 3.39 ms | +3.0 % |  |
| Slow clients | Growth per stream | 404.1 KiB | 320.6 KiB | −20.7 % |  |
| Slow clients | Overhead p50 | 104 µs | 141 µs | +35.6 % | regression |
| Mixed | Requests/s | 1,465 | 597 | −59.2 % | regression |
| Mixed | Overhead p99 | 1.57 ms | 1.48 ms | −5.9 % |  |
| MCP portal | Calls/s | n/a | 6,484 | n/a |  |
| MCP portal | Overhead p50 | n/a | 57 µs | n/a |  |
| MCP portal | Gateway CPU per call | n/a | 329 µs | n/a |  |
| Agent session | Overhead p50, back to back | n/a | 981 µs | n/a |  |
| Agent session | Overhead p50, paced | n/a | 1.08 ms | n/a |  |
| Agent session | Overhead p50, after a pause | n/a | 15.2 ms | n/a |  |

**15 regressions past 10 %:** Baseline: Requests/s; Baseline: Overhead p50; 100 streams: Overhead p50; 100 streams: Memory per open stream; 100 streams: Peak memory; 1,000 streams: Overhead p50; 1,000 streams: Added time to first byte p50; 1,000 streams: Memory per open stream; 1,000 streams: Peak memory; 5,000 streams: Overhead p50; 5,000 streams: Memory per open stream; 5,000 streams: Peak memory; Cancellation: Disconnect to upstream closed p50; Slow clients: Overhead p50; Mixed: Requests/s.

Runs with problems:

- 0.6.0, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.6.0, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.6.0, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

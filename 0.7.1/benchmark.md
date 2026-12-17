## Kaeso 0.7.1 against 0.7.0

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.7.1 is worse than every run of 0.7.0.

| | |
| --- | --- |
| Builds | 0.7.1 at `7ec73d23a16b`, 0.7.0 at `c4f2efe291ec`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.7.0 | 0.7.1 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,688 | 4,473 | −4.6 % |  |
| Baseline | Overhead p50 | 116 µs | 135 µs | +16.4 % | regression |
| Baseline | Overhead p99 | 1.37 ms | 1.62 ms | +18.1 % | regression |
| Baseline | Added latency p50 | 11.1 ms | 11.7 ms | +5.6 % |  |
| Baseline | Gateway CPU per request | 576 µs | 607 µs | +5.4 % |  |
| 100 streams | Overhead p50 | 139 µs | 189 µs | +36.0 % | regression |
| 100 streams | Added time to first byte p50 | 10.7 ms | 12.0 ms | +13.0 % | regression |
| 100 streams | Added time to first byte p99 | 21.4 ms | 23.6 ms | +10.4 % |  |
| 100 streams | Memory per open stream | 130.9 KiB | 184.0 KiB | +40.6 % |  |
| 100 streams | Peak memory | 101.6 MiB | 113.6 MiB | +11.9 % | regression |
| 1,000 streams | Overhead p50 | 135 µs | 155 µs | +14.8 % | regression |
| 1,000 streams | Added time to first byte p50 | 33.1 ms | 12.9 ms | −61.1 % |  |
| 1,000 streams | Added time to first byte p99 | 114 ms | 35.3 ms | −69.0 % |  |
| 1,000 streams | Memory per open stream | 103.4 KiB | 136.2 KiB | +31.6 % |  |
| 1,000 streams | Peak memory | 202.3 MiB | 230.1 MiB | +13.8 % | regression |
| 5,000 streams | Overhead p50 | 144 µs | 158 µs | +9.7 % |  |
| 5,000 streams | Added time to first byte p50 | 109 ms | 25.4 ms | −76.6 % |  |
| 5,000 streams | Added time to first byte p99 | 820 ms | 173 ms | −78.9 % |  |
| 5,000 streams | Memory per open stream | 109.5 KiB | 128.0 KiB | +16.9 % | regression |
| 5,000 streams | Peak memory | 662.5 MiB | 740.1 MiB | +11.7 % | regression |
| Cancellation | Disconnect to upstream closed p50 | 527 µs | 453 µs | −14.0 % |  |
| Cancellation | Disconnect to upstream closed p99 | 2.18 ms | 1.68 ms | −22.9 % |  |
| Slow clients | Growth per stream | 282.3 KiB | 133.5 KiB | −52.7 % |  |
| Slow clients | Overhead p50 | 138 µs | 156 µs | +13.0 % | regression |
| Mixed | Requests/s | 58.4 | 863 | +1378.8 % |  |
| Mixed | Overhead p99 | 2.76 ms | 1.44 ms | −47.9 % |  |
| MCP portal | Calls/s | 7,771 | 7,482 | −3.7 % |  |
| MCP portal | Overhead p50 | 54 µs | 57 µs | +5.6 % |  |
| MCP portal | Gateway CPU per call | 281 µs | 286 µs | +1.9 % |  |
| Agent session | Overhead p50, back to back | 799 µs | 850 µs | +6.4 % |  |
| Agent session | Overhead p50, paced | 954 µs | 972 µs | +1.9 % |  |
| Agent session | Overhead p50, after a pause | 2.81 ms | 4.45 ms | +58.3 % |  |
| Agent session | Overhead p50, late turn | 34.5 ms | 35.9 ms | +4.2 % |  |
| Built-in rules | Scanned | 1.8 MiB/s | 1.8 MiB/s | −0.2 % |  |

**10 regressions past 10 %:** Baseline: Overhead p50; Baseline: Overhead p99; 100 streams: Overhead p50; 100 streams: Added time to first byte p50; 100 streams: Peak memory; 1,000 streams: Overhead p50; 1,000 streams: Peak memory; 5,000 streams: Memory per open stream; 5,000 streams: Peak memory; Slow clients: Overhead p50.

Runs with problems:

- 0.7.1, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.0, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.1, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.0, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.1, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.0, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

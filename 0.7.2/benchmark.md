## Kaeso 0.7.2 against 0.7.1

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.7.2 is worse than every run of 0.7.1.

| | |
| --- | --- |
| Builds | 0.7.2 at `fbc0b12be0ff`, 0.7.1 at `7ec73d23a16b`, release profile |
| Droplet | c-4 in lon1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8280 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-149-generic, Docker 29.1.3 |

| Scenario | Number | 0.7.1 | 0.7.2 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 4,678 | 4,661 | −0.4 % |  |
| Baseline | Overhead p50 | 126 µs | 122 µs | −3.6 % |  |
| Baseline | Overhead p99 | 1.59 ms | 1.67 ms | +5.2 % |  |
| Baseline | Added latency p50 | 11.1 ms | 11.1 ms | +0.1 % |  |
| Baseline | Gateway CPU per request | 578 µs | 577 µs | −0.3 % |  |
| 100 streams | Overhead p50 | 181 µs | 147 µs | −19.1 % |  |
| 100 streams | Added time to first byte p50 | 7.01 ms | 10.5 ms | +49.7 % | regression |
| 100 streams | Added time to first byte p99 | 17.0 ms | 22.5 ms | +31.8 % |  |
| 100 streams | Memory per open stream | 166.2 KiB | -42.6 KiB | −125.7 % |  |
| 100 streams | Peak memory | 117.2 MiB | 104.2 MiB | −11.1 % |  |
| 1,000 streams | Overhead p50 | 143 µs | 142 µs | −0.7 % |  |
| 1,000 streams | Added time to first byte p50 | 15.9 ms | 15.7 ms | −1.4 % |  |
| 1,000 streams | Added time to first byte p99 | 38.0 ms | 43.6 ms | +14.8 % |  |
| 1,000 streams | Memory per open stream | 128.4 KiB | 64.9 KiB | −49.5 % |  |
| 1,000 streams | Peak memory | 224.3 MiB | 185.8 MiB | −17.2 % |  |
| 5,000 streams | Overhead p50 | 150 µs | 149 µs | −0.7 % |  |
| 5,000 streams | Added time to first byte p50 | 23.9 ms | 26.4 ms | +10.4 % |  |
| 5,000 streams | Added time to first byte p99 | 182 ms | 168 ms | −7.5 % |  |
| 5,000 streams | Memory per open stream | 127.1 KiB | 83.0 KiB | −34.7 % |  |
| 5,000 streams | Peak memory | 743.1 MiB | 526.6 MiB | −29.1 % |  |
| Cancellation | Disconnect to upstream closed p50 | 416 µs | 505 µs | +21.3 % | regression |
| Cancellation | Disconnect to upstream closed p99 | 1.37 ms | 2.11 ms | +54.5 % |  |
| Slow clients | Growth per stream | 121.5 KiB | 125.8 KiB | +3.6 % |  |
| Slow clients | Overhead p50 | 147 µs | 145 µs | −1.4 % |  |
| Mixed | Requests/s | 89.3 | 72.3 | −19.0 % |  |
| Mixed | Overhead p99 | 3.20 ms | 3.15 ms | −1.7 % |  |
| MCP portal | Calls/s | 7,871 | 7,624 | −3.1 % |  |
| MCP portal | Overhead p50 | 54 µs | 58 µs | +6.5 % |  |
| MCP portal | Gateway CPU per call | 277 µs | 288 µs | +3.9 % |  |
| Agent session | Overhead p50, back to back | 800 µs | 839 µs | +4.9 % |  |
| Agent session | Overhead p50, paced | 938 µs | 962 µs | +2.5 % |  |
| Agent session | Overhead p50, after a pause | 4.87 ms | 3.73 ms | −23.4 % |  |
| Agent session | Overhead p50, late turn | 33.8 ms | 33.9 ms | +0.1 % |  |
| Built-in rules | Scanned | 1.8 MiB/s | 1.8 MiB/s | −0.5 % |  |

**2 regressions past 10 %:** 100 streams: Added time to first byte p50; Cancellation: Disconnect to upstream closed p50.

Runs with problems:

- 0.7.2, round 1 (not counted): exited with 101 and wrote no report
- 0.7.1, round 1: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.2, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.1, round 2: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.2, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed
- 0.7.1, round 3: failed the check Kaeso logged every stalled stream as client_stalled in slow-clients; failed the check every other stream completed in slow-clients; failed the check every non-streamed request succeeded in mixed; failed the check every disconnect reached the mock provider in mixed; failed the check every other stream completed in mixed; failed the check Kaeso logged every stalled stream as client_stalled in mixed

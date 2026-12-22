## Kaeso 0.10.6 against 0.10.5

Both releases ran on one droplet in one run, 3 times each in turn, each run on fresh databases. The table shows the median of each release's runs; a change is a regression when it is more than 10 % worse and every run of 0.10.6 is worse than every run of 0.10.5.

| | |
| --- | --- |
| Builds | 0.10.6 at `95af703d493a`, 0.10.5 at `5a89b1e03b66`, release profile |
| Droplet | c-4 in nyc1, ubuntu-24-04-x64 |
| Machine | Intel(R) Xeon(R) Platinum 8168 CPU @ 2.70GHz, 4 cores, 7.8 GiB memory |
| System | Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, Docker 29.1.3 |

| Scenario | Number | 0.10.5 | 0.10.6 | Change | |
| --- | --- | --- | --- | --- | --- |
| Baseline | Requests/s | 3,682 | 3,747 | +1.8 % |  |
| Baseline | Overhead p50 | 141 µs | 141 µs | +0.0 % |  |
| Baseline | Overhead p99 | 2.25 ms | 2.26 ms | +0.3 % |  |
| Baseline | Added latency p50 | 13.9 ms | 13.3 ms | −4.2 % |  |
| Baseline | Gateway CPU per request | 688 µs | 686 µs | −0.2 % |  |
| 100 streams | Overhead p50 | 182 µs | 173 µs | −4.9 % |  |
| 100 streams | Added time to first byte p50 | 11.1 ms | 12.1 ms | +8.6 % |  |
| 100 streams | Added time to first byte p99 | 24.5 ms | 25.3 ms | +3.4 % |  |
| 100 streams | Memory per open stream | 107.4 KiB | 42.9 KiB | −60.0 % |  |
| 100 streams | Peak memory | 120.1 MiB | 119.1 MiB | −0.8 % |  |
| 1,000 streams | Overhead p50 | 164 µs | 169 µs | +3.4 % |  |
| 1,000 streams | Added time to first byte p50 | 17.3 ms | 18.1 ms | +4.8 % |  |
| 1,000 streams | Added time to first byte p99 | 52.7 ms | 58.5 ms | +11.0 % |  |
| 1,000 streams | Memory per open stream | 60.8 KiB | 65.1 KiB | +7.0 % |  |
| 1,000 streams | Peak memory | 189.7 MiB | 191.6 MiB | +1.0 % |  |
| 5,000 streams | Overhead p50 | 174 µs | 176 µs | +1.1 % |  |
| 5,000 streams | Added time to first byte p50 | 38.4 ms | 38.8 ms | +1.0 % |  |
| 5,000 streams | Added time to first byte p99 | 260 ms | 307 ms | +18.1 % |  |
| 5,000 streams | Memory per open stream | 70.8 KiB | 72.4 KiB | +2.2 % |  |
| 5,000 streams | Peak memory | 500.9 MiB | 506.0 MiB | +1.0 % |  |
| Cancellation | Disconnect to upstream closed p50 | 541 µs | 512 µs | −5.3 % |  |
| Cancellation | Disconnect to upstream closed p99 | 2.03 ms | 2.20 ms | +8.5 % |  |
| Slow clients | Growth per stream | 99.9 KiB | 99.2 KiB | −0.7 % |  |
| Slow clients | Overhead p50 | 171 µs | 170 µs | −0.6 % |  |
| Mixed | Requests/s | 2,065 | 2,006 | −2.9 % |  |
| Mixed | Overhead p99 | 2.62 ms | 2.78 ms | +5.9 % |  |
| MCP portal | Calls/s | 6,261 | 6,281 | +0.3 % |  |
| MCP portal | Overhead p50 | 67 µs | 66 µs | −1.5 % |  |
| MCP portal | Gateway CPU per call | 335 µs | 333 µs | −0.6 % |  |
| Agent session | Overhead p50, back to back | 1.37 ms | 1.37 ms | −0.2 % |  |
| Agent session | Overhead p50, paced | 1.48 ms | 1.48 ms | +0.1 % |  |
| Agent session | Overhead p50, after a pause | 1.65 ms | 1.60 ms | −3.1 % |  |
| Agent session | Overhead p50, late turn | 39.2 ms | 38.6 ms | −1.3 % |  |
| Built-in rules | Scanned | 38.9 MiB/s | 45.0 MiB/s | +15.7 % |  |

No regression past 10 %.

Runs with problems:

- 0.10.6, round 1 (not counted): exited with 101 and wrote no report

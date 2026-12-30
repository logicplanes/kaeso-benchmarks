DigitalOcean s-8vcpu-16gb-amd, nyc1, 8 vCPUs, DO-Premium-AMD, 2026-12-30

### 0.12.2 against 0.10.7, request logs off

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

| | 0.10.7 | 0.12.2 | Difference (99%) | |
| --- | ---: | ---: | ---: | --- |
| requests a second, 64 clients (requests/s) | 7,203 | 7,323 | +1.7% (-7.8 to +11.2) | not shown |
| CPU a request, 64 clients (us) | 279 | 274 | -1.9% (-11.1 to +7.3) | not shown |
| peak memory, 64 clients (MB) | 129 | 133 | +3.8% (-11.7 to +19.2) | not shown |
| added p50, 1 client (ms) | 1.02 | 1.03 | +0.01 ms (-0.06 to +0.09) | not shown |
| added p99, 1 client (ms) | 1.30 | 1.33 | +0.03 ms (-0.22 to +0.28) | not shown |
| added p50, 4 clients (ms) | 0.85 | 0.91 | +0.06 ms (-0.03 to +0.14) | not shown |
| added p99, 4 clients (ms) | 1.16 | 1.26 | +0.10 ms (-0.05 to +0.25) | not shown |
| added p50, 16 clients (ms) | 1.15 | 1.16 | +0.01 ms (-0.09 to +0.10) | not shown |
| added p99, 16 clients (ms) | 1.59 | 1.57 | -0.02 ms (-0.22 to +0.18) | not shown |
| CPU a request, 16 clients (us) | 400 | 393 | -1.8% (-8.1 to +4.4) | not shown |

### 0.12.2 against 0.8.0, request logs off

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

| | 0.8.0 | 0.12.2 | Difference (99%) | |
| --- | ---: | ---: | ---: | --- |
| requests a second, 64 clients (requests/s) | 4,357 | 7,323 | +68.1% (+57.5 to +78.6) | holds |
| CPU a request, 64 clients (us) | 458 | 274 | -40.2% (-44.0 to -36.3) | holds |
| peak memory, 64 clients (MB) | 147 | 133 | -9.4% (-21.0 to +2.1) | not shown |
| added p50, 1 client (ms) | 1.42 | 1.03 | -0.39 ms (-0.48 to -0.30) | holds |
| added p99, 1 client (ms) | 1.76 | 1.33 | -0.43 ms (-0.61 to -0.25) | holds |
| added p50, 4 clients (ms) | 1.23 | 0.91 | -0.32 ms (-0.40 to -0.23) | holds |
| added p99, 4 clients (ms) | 2.00 | 1.26 | -0.75 ms (-1.03 to -0.46) | holds |
| added p50, 16 clients (ms) | 1.47 | 1.16 | -0.31 ms (-0.45 to -0.18) | holds |
| added p99, 16 clients (ms) | 2.52 | 1.57 | -0.95 ms (-1.24 to -0.67) | holds |
| CPU a request, 16 clients (us) | 595 | 393 | -33.9% (-39.7 to -28.1) | holds |

### 0.10.7 against 0.8.0, request logs off

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

| | 0.8.0 | 0.10.7 | Difference (99%) | |
| --- | ---: | ---: | ---: | --- |
| requests a second, 64 clients (requests/s) | 4,357 | 7,203 | +65.3% (+52.9 to +77.8) | holds |
| CPU a request, 64 clients (us) | 458 | 279 | -39.0% (-44.5 to -33.5) | holds |
| peak memory, 64 clients (MB) | 147 | 129 | -12.7% (-20.7 to -4.7) | holds |
| added p50, 1 client (ms) | 1.42 | 1.02 | -0.40 ms (-0.50 to -0.31) | holds |
| added p99, 1 client (ms) | 1.76 | 1.30 | -0.46 ms (-0.68 to -0.23) | holds |
| added p50, 4 clients (ms) | 1.23 | 0.85 | -0.37 ms (-0.48 to -0.27) | holds |
| added p99, 4 clients (ms) | 2.00 | 1.16 | -0.84 ms (-1.17 to -0.52) | holds |
| added p50, 16 clients (ms) | 1.47 | 1.15 | -0.32 ms (-0.43 to -0.21) | holds |
| added p99, 16 clients (ms) | 2.52 | 1.59 | -0.93 ms (-1.22 to -0.65) | holds |
| CPU a request, 16 clients (us) | 595 | 400 | -32.7% (-38.1 to -27.2) | holds |

### 0.12.2 against 0.10.7, request logs on

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

| | 0.10.7 | 0.12.2 | Difference (99%) | |
| --- | ---: | ---: | ---: | --- |
| requests a second, 64 clients (requests/s) | 6,044 | 5,900 | -2.4% (-9.9 to +5.1) | not shown |
| CPU a request, 64 clients (us) | 331 | 339 | +2.4% (-5.2 to +10.0) | not shown |
| peak memory, 64 clients (MB) | 285 | 217 | -23.7% (-34.7 to -12.8) | holds |
| added p50, 1 client (ms) | 1.00 | 0.95 | -0.05 ms (-0.11 to +0.02) | not shown |
| added p99, 1 client (ms) | 1.45 | 1.24 | -0.21 ms (-0.55 to +0.12) | not shown |
| added p50, 4 clients (ms) | 0.91 | 0.95 | +0.04 ms (-0.03 to +0.11) | not shown |
| added p99, 4 clients (ms) | 1.35 | 1.30 | -0.05 ms (-0.32 to +0.22) | not shown |
| added p50, 16 clients (ms) | 1.14 | 1.17 | +0.03 ms (-0.07 to +0.13) | not shown |
| added p99, 16 clients (ms) | 1.83 | 1.87 | +0.04 ms (-0.18 to +0.26) | not shown |
| CPU a request, 16 clients (us) | 442 | 452 | +2.3% (-3.3 to +7.9) | not shown |

### 0.12.2 against 0.8.0, request logs on

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

| | 0.8.0 | 0.12.2 | Difference (99%) | |
| --- | ---: | ---: | ---: | --- |
| requests a second, 64 clients (requests/s) | 3,896 | 5,900 | +51.4% (+42.9 to +60.0) | holds |
| CPU a request, 64 clients (us) | 515 | 339 | -34.1% (-39.5 to -28.8) | holds |
| peak memory, 64 clients (MB) | 207 | 217 | +5.0% (-6.8 to +16.8) | not shown |
| added p50, 1 client (ms) | 1.39 | 0.95 | -0.44 ms (-0.53 to -0.36) | holds |
| added p99, 1 client (ms) | 1.92 | 1.24 | -0.68 ms (-1.07 to -0.29) | holds |
| added p50, 4 clients (ms) | 1.32 | 0.95 | -0.37 ms (-0.48 to -0.26) | holds |
| added p99, 4 clients (ms) | 2.03 | 1.30 | -0.73 ms (-1.00 to -0.46) | holds |
| added p50, 16 clients (ms) | 1.62 | 1.17 | -0.45 ms (-0.62 to -0.28) | holds |
| added p99, 16 clients (ms) | 3.14 | 1.87 | -1.27 ms (-2.08 to -0.47) | holds |
| CPU a request, 16 clients (us) | 681 | 452 | -33.7% (-40.7 to -26.6) | holds |

### 0.10.7 against 0.8.0, request logs on

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

| | 0.8.0 | 0.10.7 | Difference (99%) | |
| --- | ---: | ---: | ---: | --- |
| requests a second, 64 clients (requests/s) | 3,896 | 6,044 | +55.2% (+47.1 to +63.3) | holds |
| CPU a request, 64 clients (us) | 515 | 331 | -35.7% (-41.0 to -30.4) | holds |
| peak memory, 64 clients (MB) | 207 | 285 | +37.6% (+25.0 to +50.2) | holds |
| added p50, 1 client (ms) | 1.39 | 1.00 | -0.39 ms (-0.51 to -0.28) | holds |
| added p99, 1 client (ms) | 1.92 | 1.45 | -0.47 ms (-1.05 to +0.11) | not shown |
| added p50, 4 clients (ms) | 1.32 | 0.91 | -0.41 ms (-0.53 to -0.29) | holds |
| added p99, 4 clients (ms) | 2.03 | 1.35 | -0.68 ms (-1.03 to -0.33) | holds |
| added p50, 16 clients (ms) | 1.62 | 1.14 | -0.48 ms (-0.66 to -0.29) | holds |
| added p99, 16 clients (ms) | 3.14 | 1.83 | -1.31 ms (-2.17 to -0.46) | holds |
| CPU a request, 16 clients (us) | 681 | 442 | -35.2% (-43.7 to -26.6) | holds |

DigitalOcean s-8vcpu-16gb-amd, nyc1, 8 shared vCPUs, DO-Premium-AMD, 2026-12-24

### 0.11.1 against 0.10.7, request logs off

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

| | 0.10.7 | 0.11.1 | Difference (99%) | |
| --- | ---: | ---: | ---: | --- |
| requests a second, 64 clients (requests/s) | 7,733 | 7,641 | -1.2% (-9.7 to +7.3) | not shown |
| CPU a request, 64 clients (us) | 260 | 263 | +1.3% (-6.6 to +9.3) | not shown |
| peak memory, 64 clients (MB) | 129 | 139 | +8.4% (-3.5 to +20.2) | not shown |
| added p50, 1 client (ms) | 1.04 | 1.07 | +0.03 ms (-0.06 to +0.12) | not shown |
| added p99, 1 client (ms) | 1.41 | 1.35 | -0.06 ms (-0.41 to +0.28) | not shown |
| added p50, 4 clients (ms) | 0.96 | 0.95 | -0.01 ms (-0.10 to +0.08) | not shown |
| added p99, 4 clients (ms) | 1.44 | 1.22 | -0.22 ms (-0.57 to +0.13) | not shown |
| added p50, 16 clients (ms) | 1.20 | 1.22 | +0.02 ms (-0.15 to +0.18) | not shown |
| added p99, 16 clients (ms) | 1.85 | 1.79 | -0.07 ms (-0.70 to +0.56) | not shown |
| CPU a request, 16 clients (us) | 406 | 422 | +4.1% (-4.9 to +13.1) | not shown |

### 0.11.1 against 0.8.0, request logs off

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

| | 0.8.0 | 0.11.1 | Difference (99%) | |
| --- | ---: | ---: | ---: | --- |
| requests a second, 64 clients (requests/s) | 4,619 | 7,641 | +65.4% (+54.0 to +76.9) | holds |
| CPU a request, 64 clients (us) | 433 | 263 | -39.3% (-44.0 to -34.6) | holds |
| peak memory, 64 clients (MB) | 142 | 139 | -2.0% (-11.2 to +7.3) | not shown |
| added p50, 1 client (ms) | 1.52 | 1.07 | -0.45 ms (-0.58 to -0.33) | holds |
| added p99, 1 client (ms) | 2.13 | 1.35 | -0.79 ms (-1.22 to -0.36) | holds |
| added p50, 4 clients (ms) | 1.31 | 0.95 | -0.36 ms (-0.53 to -0.20) | holds |
| added p99, 4 clients (ms) | 2.03 | 1.22 | -0.82 ms (-1.29 to -0.34) | holds |
| added p50, 16 clients (ms) | 1.50 | 1.22 | -0.28 ms (-0.45 to -0.11) | holds |
| added p99, 16 clients (ms) | 2.54 | 1.79 | -0.75 ms (-1.28 to -0.23) | holds |
| CPU a request, 16 clients (us) | 607 | 422 | -30.4% (-37.2 to -23.6) | holds |

### 0.10.7 against 0.8.0, request logs off

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

| | 0.8.0 | 0.10.7 | Difference (99%) | |
| --- | ---: | ---: | ---: | --- |
| requests a second, 64 clients (requests/s) | 4,619 | 7,733 | +67.4% (+55.1 to +79.8) | holds |
| CPU a request, 64 clients (us) | 433 | 260 | -40.1% (-46.0 to -34.2) | holds |
| peak memory, 64 clients (MB) | 142 | 129 | -9.5% (-16.9 to -2.1) | holds |
| added p50, 1 client (ms) | 1.52 | 1.04 | -0.48 ms (-0.61 to -0.35) | holds |
| added p99, 1 client (ms) | 2.13 | 1.41 | -0.73 ms (-1.24 to -0.21) | holds |
| added p50, 4 clients (ms) | 1.31 | 0.96 | -0.35 ms (-0.49 to -0.21) | holds |
| added p99, 4 clients (ms) | 2.03 | 1.44 | -0.60 ms (-1.09 to -0.10) | holds |
| added p50, 16 clients (ms) | 1.50 | 1.20 | -0.30 ms (-0.48 to -0.12) | holds |
| added p99, 16 clients (ms) | 2.54 | 1.85 | -0.69 ms (-1.32 to -0.05) | holds |
| CPU a request, 16 clients (us) | 607 | 406 | -33.2% (-39.3 to -27.0) | holds |

### 0.11.1 against 0.10.7, request logs on

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

| | 0.10.7 | 0.11.1 | Difference (99%) | |
| --- | ---: | ---: | ---: | --- |
| requests a second, 64 clients (requests/s) | 6,356 | 6,268 | -1.4% (-8.6 to +5.9) | not shown |
| CPU a request, 64 clients (us) | 314 | 320 | +1.7% (-4.9 to +8.4) | not shown |
| peak memory, 64 clients (MB) | 280 | 226 | -19.4% (-35.2 to -3.5) | holds |
| added p50, 1 client (ms) | 1.04 | 1.03 | -0.01 ms (-0.09 to +0.07) | not shown |
| added p99, 1 client (ms) | 1.44 | 1.28 | -0.16 ms (-0.59 to +0.27) | not shown |
| added p50, 4 clients (ms) | 1.00 | 0.97 | -0.03 ms (-0.14 to +0.08) | not shown |
| added p99, 4 clients (ms) | 1.53 | 1.36 | -0.16 ms (-0.78 to +0.45) | not shown |
| added p50, 16 clients (ms) | 1.22 | 1.18 | -0.04 ms (-0.16 to +0.09) | not shown |
| added p99, 16 clients (ms) | 2.14 | 1.87 | -0.27 ms (-0.88 to +0.34) | not shown |
| CPU a request, 16 clients (us) | 470 | 461 | -1.8% (-7.6 to +4.0) | not shown |

### 0.11.1 against 0.8.0, request logs on

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

| | 0.8.0 | 0.11.1 | Difference (99%) | |
| --- | ---: | ---: | ---: | --- |
| requests a second, 64 clients (requests/s) | 4,188 | 6,268 | +49.7% (+38.0 to +61.3) | holds |
| CPU a request, 64 clients (us) | 479 | 320 | -33.3% (-40.1 to -26.4) | holds |
| peak memory, 64 clients (MB) | 201 | 226 | +12.4% (-4.0 to +28.9) | not shown |
| added p50, 1 client (ms) | 1.45 | 1.03 | -0.42 ms (-0.52 to -0.31) | holds |
| added p99, 1 client (ms) | 2.01 | 1.28 | -0.73 ms (-1.07 to -0.38) | holds |
| added p50, 4 clients (ms) | 1.38 | 0.97 | -0.41 ms (-0.53 to -0.29) | holds |
| added p99, 4 clients (ms) | 1.98 | 1.36 | -0.62 ms (-0.92 to -0.32) | holds |
| added p50, 16 clients (ms) | 1.60 | 1.18 | -0.41 ms (-0.57 to -0.26) | holds |
| added p99, 16 clients (ms) | 3.10 | 1.87 | -1.23 ms (-1.82 to -0.63) | holds |
| CPU a request, 16 clients (us) | 665 | 461 | -30.6% (-35.9 to -25.3) | holds |

### 0.10.7 against 0.8.0, request logs on

Shared vCPUs: these numbers compare only with each other, not with those of earlier runs.

| | 0.8.0 | 0.10.7 | Difference (99%) | |
| --- | ---: | ---: | ---: | --- |
| requests a second, 64 clients (requests/s) | 4,188 | 6,356 | +51.8% (+45.9 to +57.6) | holds |
| CPU a request, 64 clients (us) | 479 | 314 | -34.4% (-38.9 to -29.9) | holds |
| peak memory, 64 clients (MB) | 201 | 280 | +39.4% (+15.9 to +62.9) | holds |
| added p50, 1 client (ms) | 1.45 | 1.04 | -0.41 ms (-0.51 to -0.31) | holds |
| added p99, 1 client (ms) | 2.01 | 1.44 | -0.57 ms (-0.99 to -0.14) | holds |
| added p50, 4 clients (ms) | 1.38 | 1.00 | -0.38 ms (-0.47 to -0.28) | holds |
| added p99, 4 clients (ms) | 1.98 | 1.53 | -0.46 ms (-1.02 to +0.11) | not shown |
| added p50, 16 clients (ms) | 1.60 | 1.22 | -0.37 ms (-0.55 to -0.20) | holds |
| added p99, 16 clients (ms) | 3.10 | 2.14 | -0.95 ms (-1.32 to -0.58) | holds |
| CPU a request, 16 clients (us) | 665 | 470 | -29.3% (-35.9 to -22.7) | holds |

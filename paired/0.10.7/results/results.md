DigitalOcean Basic Premium AMD (s-8vcpu-16gb-amd), nyc1, 8 shared vCPUs, DO-Premium-AMD, 2026-12-23

### 0.10.7 against 0.10.6, request logs off

| | 0.10.6 | 0.10.7 | Difference (99%) | |
| --- | ---: | ---: | ---: | --- |
| requests a second, 64 clients (requests/s) | 5,004 | 7,957 | +59.0% (+48.3 to +69.7) | holds |
| CPU a request, 64 clients (us) | 401 | 252 | -37.2% (-43.0 to -31.3) | holds |
| peak memory, 64 clients (MB) | 154 | 132 | -14.1% (-25.4 to -2.9) | holds |
| added p50, 1 client (ms) | 1.34 | 0.92 | -0.42 ms (-0.49 to -0.35) | holds |
| added p99, 1 client (ms) | 1.77 | 1.20 | -0.57 ms (-0.83 to -0.31) | holds |
| added p50, 4 clients (ms) | 1.13 | 0.88 | -0.25 ms (-0.33 to -0.18) | holds |
| added p99, 4 clients (ms) | 1.66 | 1.25 | -0.41 ms (-0.69 to -0.14) | holds |
| added p50, 16 clients (ms) | 1.36 | 1.15 | -0.20 ms (-0.29 to -0.11) | holds |
| added p99, 16 clients (ms) | 2.23 | 1.56 | -0.67 ms (-0.92 to -0.41) | holds |
| CPU a request, 16 clients (us) | 546 | 365 | -33.2% (-37.7 to -28.6) | holds |

### 0.10.7 against 0.8.0, request logs off

| | 0.8.0 | 0.10.7 | Difference (99%) | |
| --- | ---: | ---: | ---: | --- |
| requests a second, 64 clients (requests/s) | 4,855 | 7,957 | +63.9% (+50.4 to +77.4) | holds |
| CPU a request, 64 clients (us) | 413 | 252 | -38.9% (-46.1 to -31.7) | holds |
| peak memory, 64 clients (MB) | 138 | 132 | -4.0% (-18.4 to +10.3) | not shown |
| added p50, 1 client (ms) | 1.38 | 0.92 | -0.46 ms (-0.54 to -0.38) | holds |
| added p99, 1 client (ms) | 1.69 | 1.20 | -0.49 ms (-0.79 to -0.18) | holds |
| added p50, 4 clients (ms) | 1.12 | 0.88 | -0.24 ms (-0.33 to -0.15) | holds |
| added p99, 4 clients (ms) | 1.68 | 1.25 | -0.43 ms (-0.73 to -0.13) | holds |
| added p50, 16 clients (ms) | 1.35 | 1.15 | -0.20 ms (-0.30 to -0.10) | holds |
| added p99, 16 clients (ms) | 2.32 | 1.56 | -0.76 ms (-0.97 to -0.55) | holds |
| CPU a request, 16 clients (us) | 542 | 365 | -32.7% (-36.8 to -28.6) | holds |

### 0.10.6 against 0.8.0, request logs off

| | 0.8.0 | 0.10.6 | Difference (99%) | |
| --- | ---: | ---: | ---: | --- |
| requests a second, 64 clients (requests/s) | 4,855 | 5,004 | +3.1% (-3.9 to +10.0) | not shown |
| CPU a request, 64 clients (us) | 413 | 401 | -2.8% (-9.6 to +4.0) | not shown |
| peak memory, 64 clients (MB) | 138 | 154 | +11.7% (+1.5 to +22.0) | holds |
| added p50, 1 client (ms) | 1.38 | 1.34 | -0.04 ms (-0.12 to +0.04) | not shown |
| added p99, 1 client (ms) | 1.69 | 1.77 | +0.08 ms (-0.28 to +0.44) | not shown |
| added p50, 4 clients (ms) | 1.12 | 1.13 | +0.01 ms (-0.09 to +0.11) | not shown |
| added p99, 4 clients (ms) | 1.68 | 1.66 | -0.02 ms (-0.20 to +0.16) | not shown |
| added p50, 16 clients (ms) | 1.35 | 1.36 | +0.00 ms (-0.13 to +0.13) | not shown |
| added p99, 16 clients (ms) | 2.32 | 2.23 | -0.09 ms (-0.42 to +0.24) | not shown |
| CPU a request, 16 clients (us) | 542 | 546 | +0.7% (-6.1 to +7.6) | not shown |

### 0.10.7 against 0.10.6, request logs on

With request logs on, 0.10.7 missed one of the room checks set before the run: half of the load's CPUs changed its requests a second by -6.7%, and the limit is 5%. [What that means](https://github.com/logicplanes/kaeso-benchmarks/blob/main/paired/0.10.7/README.md#the-room-check).

| | 0.10.6 | 0.10.7 | Difference (99%) | |
| --- | ---: | ---: | ---: | --- |
| requests a second, 64 clients (requests/s) | 4,187 | 6,904 | +64.9% (+53.0 to +76.8) | holds |
| CPU a request, 64 clients (us) | 477 | 291 | -39.0% (-43.9 to -34.1) | holds |
| peak memory, 64 clients (MB) | 245 | 300 | +22.5% (+5.1 to +39.9) | holds |
| added p50, 1 client (ms) | 1.27 | 0.92 | -0.35 ms (-0.40 to -0.30) | holds |
| added p99, 1 client (ms) | 1.65 | 1.19 | -0.46 ms (-0.62 to -0.31) | holds |
| added p50, 4 clients (ms) | 1.23 | 0.85 | -0.38 ms (-0.47 to -0.28) | holds |
| added p99, 4 clients (ms) | 1.83 | 1.15 | -0.68 ms (-1.02 to -0.34) | holds |
| added p50, 16 clients (ms) | 1.45 | 1.13 | -0.33 ms (-0.46 to -0.19) | holds |
| added p99, 16 clients (ms) | 2.75 | 1.76 | -0.99 ms (-1.30 to -0.68) | holds |
| CPU a request, 16 clients (us) | 618 | 408 | -33.9% (-38.4 to -29.5) | holds |

### 0.10.7 against 0.8.0, request logs on

With request logs on, 0.10.7 missed one of the room checks set before the run: half of the load's CPUs changed its requests a second by -6.7%, and the limit is 5%. [What that means](https://github.com/logicplanes/kaeso-benchmarks/blob/main/paired/0.10.7/README.md#the-room-check).

| | 0.8.0 | 0.10.7 | Difference (99%) | |
| --- | ---: | ---: | ---: | --- |
| requests a second, 64 clients (requests/s) | 4,426 | 6,904 | +56.0% (+44.0 to +68.0) | holds |
| CPU a request, 64 clients (us) | 453 | 291 | -35.8% (-42.5 to -29.1) | holds |
| peak memory, 64 clients (MB) | 217 | 300 | +38.2% (+20.9 to +55.4) | holds |
| added p50, 1 client (ms) | 1.28 | 0.92 | -0.37 ms (-0.43 to -0.30) | holds |
| added p99, 1 client (ms) | 1.66 | 1.19 | -0.47 ms (-0.65 to -0.28) | holds |
| added p50, 4 clients (ms) | 1.19 | 0.85 | -0.34 ms (-0.39 to -0.29) | holds |
| added p99, 4 clients (ms) | 1.84 | 1.15 | -0.68 ms (-0.86 to -0.51) | holds |
| added p50, 16 clients (ms) | 1.46 | 1.13 | -0.34 ms (-0.49 to -0.19) | holds |
| added p99, 16 clients (ms) | 2.68 | 1.76 | -0.92 ms (-1.22 to -0.62) | holds |
| CPU a request, 16 clients (us) | 606 | 408 | -32.7% (-37.6 to -27.7) | holds |

### 0.10.6 against 0.8.0, request logs on

| | 0.8.0 | 0.10.6 | Difference (99%) | |
| --- | ---: | ---: | ---: | --- |
| requests a second, 64 clients (requests/s) | 4,426 | 4,187 | -5.4% (-10.8 to +0.0) | not shown |
| CPU a request, 64 clients (us) | 453 | 477 | +5.2% (-0.2 to +10.7) | not shown |
| peak memory, 64 clients (MB) | 217 | 245 | +12.8% (-0.6 to +26.1) | not shown |
| added p50, 1 client (ms) | 1.28 | 1.27 | -0.01 ms (-0.08 to +0.05) | not shown |
| added p99, 1 client (ms) | 1.66 | 1.65 | -0.00 ms (-0.21 to +0.21) | not shown |
| added p50, 4 clients (ms) | 1.19 | 1.23 | +0.04 ms (-0.05 to +0.13) | not shown |
| added p99, 4 clients (ms) | 1.84 | 1.83 | -0.00 ms (-0.35 to +0.34) | not shown |
| added p50, 16 clients (ms) | 1.46 | 1.45 | -0.01 ms (-0.15 to +0.13) | not shown |
| added p99, 16 clients (ms) | 2.68 | 2.75 | +0.07 ms (-0.27 to +0.40) | not shown |
| CPU a request, 16 clients (us) | 606 | 618 | +1.9% (-3.3 to +7.2) | not shown |

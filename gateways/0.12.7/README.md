# Kaeso 0.12.7 beside LiteLLM, Agentgateway, GoModel, Bifrost and Portkey

**At full load, Agentgateway (8,841 requests a second) is ahead of Kaeso (8,407): every one of its rounds is above every one of Kaeso's. Its p99 there is lower and it needs less CPU per request. Agentgateway and GoModel also deliver the first token sooner and need less memory.** Kaeso ran with request logs off and on, and Kaeso 0.12.2, 0.10.5 and 0.8.0 ran in the same rounds.

The load is BerriAI's [ai-gateway-bench](https://github.com/BerriAI/ai-gateway-bench) at `44365ca`, on 1 January 2027. Every gateway ran on the same two dedicated cores of one machine, right after a direct run of the same shape, and every round went through all of them in a new shuffled order. None of 6.4 million requests, 16,800 streams and 336 agent sessions failed. [kaeso.app/benchmarks/0.12.7](https://kaeso.app/benchmarks/0.12.7) shows the same numbers, with each round's range.

## At full load

| Gateway | Requests a second | CPU a request | Peak memory, 1 to 64 clients |
| --- | ---: | ---: | --- |
| Agentgateway 1.9.0 | 8,841 (8,806 to 8,888) | 225 µs | 59 MB |
| Kaeso 0.12.7 | 8,407 (8,085 to 8,592) | 236 µs | 150 MB, and 263 MB for its databases |
| Kaeso 0.12.7, request logs on | 6,646 (6,285 to 6,793) | 294 µs | 263 MB, and 1,240 MB for its databases |
| GoModel 0.2.16 | 4,672 (4,657 to 4,683) | 409 µs | 63 MB |
| Bifrost 2.10.0 | 2,308 (2,274 to 2,309) | 863 µs | 628 MB |
| LiteLLM Rust 1.116.0 | 675 (674 to 691) | 2,946 µs | 129 MB |
| Portkey 1.15.2 | 665 (646 to 687) | 1,714 µs | 291 MB |
| LiteLLM Python 1.116.0 | 86 (85 to 87) | 23,296 µs | 2,985 MB |

## Time added to a request

| p50 / p99 | 1 client | 4 clients | 16 clients |
| --- | ---: | ---: | ---: |
| Agentgateway 1.9.0 | +0.50 / +0.59 ms | +0.45 / +0.90 ms | +0.38 / +0.75 ms |
| Kaeso 0.12.7 | +0.58 / +1.05 ms | +0.50 / +1.67 ms | +0.50 / +1.71 ms |
| Kaeso 0.12.7, request logs on | +0.52 / +2.28 ms | +0.48 / +1.47 ms | +0.52 / +1.67 ms |
| GoModel 0.2.16 | +0.65 / +1.51 ms | +0.37 / +1.84 ms | +0.23 / +2.55 ms |
| Bifrost 2.10.0 | +1.18 / +1.58 ms | +0.96 / +2.44 ms | +0.67 / +3.34 ms |
| LiteLLM Rust 1.116.0 | +2.40 / +3.04 ms | +4.08 / +8.17 ms | +6.8 / +17.6 ms |
| Portkey 1.15.2 | +2.15 / +5.42 ms | +1.30 / +7.79 ms | +4.4 / +23.2 ms |
| LiteLLM Python 1.116.0 | +21.6 / +25.1 ms | +26.3 / +54.6 ms | +164 / +219 ms |

## Streams and agent sessions

| Gateway | First token, added | Gap between chunks, p99 | Claude Code session, added | Codex session, added |
| --- | ---: | ---: | ---: | ---: |
| Agentgateway 1.9.0 | +0.45 ms | 8.4 ms | +31.2 ms | +29.5 ms |
| Kaeso 0.12.7 | +1.07 ms | 8.5 ms | +41.9 ms | +31.3 ms |
| Kaeso 0.12.7, request logs on | +0.99 ms | 8.6 ms | +43.4 ms | +61.6 ms |
| GoModel 0.2.16 | +0.51 ms | 8.2 ms | +70.3 ms | +67.0 ms |
| Bifrost 2.10.0 | +2.05 ms | 8.5 ms | +149.5 ms | +99.0 ms |
| LiteLLM Rust 1.116.0 | +2.15 ms | 39.9 ms | +101.8 ms | +106.4 ms |
| Portkey 1.15.2 | +27.72 ms | 8.9 ms | +101.4 ms | +128.4 ms |
| LiteLLM Python 1.116.0 | +78.40 ms | 39.2 ms | +707.5 ms | +721.5 ms |

## Kaeso's versions in the same rounds

| Version | Requests a second | Request logs on | Added p50 / p99, 16 clients | CPU a request |
| --- | ---: | ---: | ---: | ---: |
| Kaeso 0.12.7 | 8,407 (8,085 to 8,592) | 6,646 (6,285 to 6,793) | +0.50 / +1.71 ms | 236 µs |
| Kaeso 0.12.2 | 8,034 (7,959 to 8,093) | 6,595 (6,321 to 6,653) | +0.49 / +0.91 ms | 246 µs |
| Kaeso 0.10.5 | 5,528 (5,233 to 5,539) | 4,437 (4,317 to 4,440) | +0.51 / +1.89 ms | 361 µs |
| Kaeso 0.8.0 | 5,411 (5,362 to 5,643) | 4,514 (4,492 to 4,636) | +0.54 / +1.32 ms | 368 µs |

Each value is the median of three rounds, and memory is the highest of them; the brackets hold the slowest and the fastest round. Kaeso's databases are PostgreSQL and Valkey, and ClickHouse with request logs on; the other gateways ran without a database. Three rounds settle large gaps between gateways, not small steps between Kaeso's versions: the [paired tests](../../README.md) do that better.

## Where other gateways are ahead of Kaeso

In every round:

- **Requests a second at full load:** Agentgateway 8,841, Kaeso 8,407.
- **Latency at full load:** Agentgateway 7.2 ms at the median and 10.4 ms at p99, Kaeso 7.4 and 11.9 ms.
- **CPU a request at full load:** Agentgateway 225 µs, Kaeso 236 µs.
- **First token:** Agentgateway added 0.45 ms and GoModel 0.51 ms, Kaeso 1.07 ms.
- **Time added with one client:** Agentgateway 0.50 ms at the median and 0.59 ms at p99, Kaeso 0.58 and 1.05 ms.
- **Time added with 16 clients, at the median:** GoModel 0.23 ms, Kaeso 0.50 ms.
- **Memory:** Agentgateway 59 MB, GoModel 63 MB, LiteLLM Rust 129 MB and Portkey 291 MB. Kaeso took 150 MB, and its PostgreSQL and Valkey another 263 MB. The others ran without a database.

With rounds that overlap: Agentgateway added less than Kaeso at 4 and 16 clients and in both agent sessions, and GoModel less at the median with 4 clients. Agentgateway, GoModel and Bifrost had a slightly smaller gap between chunks at p99.

With request logs on, Kaeso served 21% fewer requests a second, 6,646, and its databases took 1,240 MB.

Between Kaeso 0.12.7 and 0.12.2 the rounds overlap in requests a second, CPU a request, the time added to a request and the first token, so this run shows no difference there. Two smaller values were lower in every round of 0.12.7: the median latency at full load (7.4 against 7.7 ms) and the time added to a streamed Claude Code session (22 against 28 ms). Three rounds are too few to settle steps that small.

## What each gateway did

The run has every gateway on the benchmark's own list, and those proposed there with a configuration that runs: Agentgateway ([#2](https://github.com/BerriAI/ai-gateway-bench/pull/2)) and GoModel ([#9](https://github.com/BerriAI/ai-gateway-bench/pull/9)).

| Gateway | Checked on each request | Kept | Settings |
| --- | --- | --- | --- |
| Kaeso | A project's API key and the models the project allows | Usage in PostgreSQL | Its defaults |
| Kaeso, request logs on | The same | Usage, and every request in ClickHouse | Its defaults |
| LiteLLM Rust | One master key | Nothing, no database | The Rust gateway in LiteLLM's release image, started as in #9 |
| Agentgateway | No key | Nothing | The configuration from #2, its base URL with the `/v1` its newer versions need, and `RUST_LOG=warn` |
| GoModel | No key | Nothing, logging and usage off | The settings from #9, with the mock's model named |
| Bifrost | No key | Nothing, logging and stores off | `GOGC=200` and `GOMEMLIMIT=7200MiB`, as its [Docker guide](https://docs.getbifrost.ai/deployment-guides/docker-tuning) says for production |
| Portkey | No key | Nothing, logging off | Its defaults |
| LiteLLM Python | One master key | Nothing, no database | Two workers, one for each core, as [LiteLLM's guide](https://docs.litellm.ai/docs/proxy/prod) says for a single machine |

The settings are those of the run with Kaeso 0.12.2. Before that run, Agentgateway 1.8.1, Bifrost 2.10.0 and LiteLLM Python 1.116.0 were measured with two settings each, and the faster one counted. This run didn't repeat that check; its figures are in [`gateways/0.12.2`](../0.12.2/README.md#what-each-gateway-did).

## The machine

A DigitalOcean CPU-Optimized droplet (`c-4`): 4 **dedicated** vCPUs of an Intel Xeon Platinum 8168 at 2.7 GHz and 8 GB in London (`lon1`), with Ubuntu 24.04. The gateway had two of the cores; the mock provider, the drivers and Kaeso's databases had the other two. The driver reached about 24,800 requests a second straight to the mock, so the gateways were the limit.

Kaeso's author ran this, on one machine. BerriAI calls its own published results single-host and vendor-run, and the same holds here.

## The files

- `versions.txt`: every image by its digest, and the benchmark's commit.
- `plan.py`: what is measured, and the rule for the rounds, set before the run: three, or five when any gateway's requests a second lie further apart than a tenth of their median. The widest here was 7.6%, for Kaeso 0.12.7 with request logs on, so three rounds it was.
- `setup.sh`, `record-host.sh`, `smoke.py`, `run.py`, `run_capacity.py`, `side_check.py`, `measure.sh`, `cfg/`: the scripts, from a fresh machine to the results.
- `validate.py`, `analyze.py`, `analyze_cap.py`, `export.py`, `archive.sh`: from the raw results to the numbers.
- `results/results.csv`, `results.json`: every number with its rounds.
- `results/raw/`: every measurement (`out/` for added time, streams and sessions, `cap/` for full load), the machine and the checks.
- `sha256sums.txt`: the checksum of every file here.

## Run it again

The run needs a fresh Ubuntu 24.04 machine with four cores that you can throw away, since `setup.sh` changes its settings. Copy this folder to `/root/kaeso-gateway-bench` and run as root:

```bash
bash /root/kaeso-gateway-bench/setup.sh
bash /root/kaeso-gateway-bench/measure.sh
```

It takes about two hours and a quarter and leaves everything in `/root/download`.

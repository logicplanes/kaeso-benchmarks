# Kaeso 0.12.2 beside LiteLLM, Agentgateway, GoModel, Bifrost and Portkey

**At full load, Kaeso (8,100 requests a second) is level with Agentgateway (8,073): their rounds overlap. Agentgateway and GoModel deliver the first token sooner and need less memory, and Agentgateway's p99 at full load is lower too.** Kaeso ran with request logs off and on, and Kaeso 0.12.1, 0.10.5 and 0.8.0 ran in the same rounds.

The load is BerriAI's [ai-gateway-bench](https://github.com/BerriAI/ai-gateway-bench) at `44365ca`, on 30 December 2026. Every gateway ran on the same two dedicated cores of one machine, right after a direct run of the same shape, and every round went through all of them in a new shuffled order. None of 6.4 million requests, 16,800 streams and 336 agent sessions failed. [kaeso.app/benchmarks/0.12.2](https://kaeso.app/benchmarks/0.12.2) shows the same numbers, with each round's range.

## At full load

| Gateway | Requests a second | CPU a request | Peak memory, 1 to 64 clients |
| --- | ---: | ---: | --- |
| Kaeso 0.12.2 | 8,100 (8,041 to 8,252) | 245 µs | 141 MB, and 322 MB for its databases |
| Agentgateway 1.8.1 | 8,073 (8,059 to 8,130) | 244 µs | 57 MB |
| Kaeso 0.12.2, request logs on | 6,422 (6,399 to 6,711) | 303 µs | 279 MB, and 1,168 MB for its databases |
| GoModel 0.2.15 | 4,828 (4,719 to 4,836) | 398 µs | 64 MB |
| Bifrost 2.10.0 | 2,335 (2,297 to 2,350) | 852 µs | 635 MB |
| LiteLLM Rust 1.116.0 | 681 (675 to 683) | 2,922 µs | 130 MB |
| Portkey 1.15.2 | 676 (676 to 697) | 1,681 µs | 305 MB |
| LiteLLM Python 1.116.0 | 89 (85 to 90) | 22,434 µs | 2,988 MB |

## Time added to a request

| p50 / p99 | 1 client | 4 clients | 16 clients |
| --- | ---: | ---: | ---: |
| Kaeso 0.12.2 | +0.48 / +0.80 ms | +0.32 / +0.91 ms | +0.37 / +1.29 ms |
| Agentgateway 1.8.1 | +0.43 / +0.60 ms | +0.28 / +0.88 ms | +0.25 / +0.53 ms |
| Kaeso 0.12.2, request logs on | +0.46 / +1.81 ms | +0.36 / +1.57 ms | +0.41 / +1.45 ms |
| GoModel 0.2.15 | +0.60 / +1.44 ms | +0.32 / +1.63 ms | +0.26 / +1.81 ms |
| Bifrost 2.10.0 | +1.03 / +1.55 ms | +0.77 / +2.15 ms | +0.67 / +3.56 ms |
| LiteLLM Rust 1.116.0 | +2.24 / +3.06 ms | +4.12 / +8.17 ms | +6.1 / +17.4 ms |
| Portkey 1.15.2 | +1.86 / +5.06 ms | +1.29 / +8.05 ms | +4.4 / +27.1 ms |
| LiteLLM Python 1.116.0 | +20.6 / +25.0 ms | +25.4 / +53.9 ms | +158 / +210 ms |

## Streams and agent sessions

| Gateway | First token, added | Gap between chunks, p99 | Claude Code session, added | Codex session, added |
| --- | ---: | ---: | ---: | ---: |
| Kaeso 0.12.2 | +0.81 ms | 8.2 ms | +33.3 ms | +45.1 ms |
| Agentgateway 1.8.1 | +0.35 ms | 8.0 ms | +21.8 ms | +32.8 ms |
| Kaeso 0.12.2, request logs on | +1.03 ms | 8.8 ms | +44.3 ms | +71.1 ms |
| GoModel 0.2.15 | +0.40 ms | 8.2 ms | +65.9 ms | +66.5 ms |
| Bifrost 2.10.0 | +2.32 ms | 8.5 ms | +141.9 ms | +110.2 ms |
| LiteLLM Rust 1.116.0 | +1.80 ms | 39.9 ms | +95.1 ms | +94.8 ms |
| Portkey 1.15.2 | +27.74 ms | 9.8 ms | +97.1 ms | +114.5 ms |
| LiteLLM Python 1.116.0 | +78.92 ms | 37.2 ms | +698.1 ms | +710.0 ms |

## Kaeso's versions in the same rounds

| Version | Requests a second | Request logs on | Added p50 / p99, 16 clients | CPU a request |
| --- | ---: | ---: | ---: | ---: |
| Kaeso 0.12.2 | 8,100 (8,041 to 8,252) | 6,422 (6,399 to 6,711) | +0.37 / +1.29 ms | 245 µs |
| Kaeso 0.12.1 | 8,173 (7,894 to 8,202) | 6,823 (6,295 to 6,867) | +0.36 / +0.75 ms | 243 µs |
| Kaeso 0.10.5 | 5,214 (5,192 to 5,299) | 4,472 (4,421 to 4,486) | +0.50 / +1.69 ms | 379 µs |
| Kaeso 0.8.0 | 5,564 (5,239 to 5,621) | 4,661 (4,622 to 4,971) | +0.47 / +1.41 ms | 359 µs |

Each value is the median of three rounds, and memory is the highest of them; the brackets hold the slowest and the fastest round. Kaeso's databases are PostgreSQL and Valkey, and ClickHouse with request logs on; the other gateways ran without a database. Three rounds settle large gaps between gateways, not small steps between Kaeso's versions: the [paired tests](../../README.md) do that better.

## Where other gateways are ahead of Kaeso

In every round:

- **First token:** Agentgateway added 0.35 ms and GoModel 0.40 ms, Kaeso 0.81 ms.
- **p99 at full load:** Agentgateway 11.5 ms, Kaeso 13.4 ms.
- **Time added with one client:** Agentgateway 0.43 ms at the median and 0.60 ms at p99, Kaeso 0.48 and 0.80 ms.
- **Memory:** Agentgateway 57 MB, GoModel 64 MB, LiteLLM Rust 130 MB and Portkey 305 MB. Kaeso took 141 MB, and its PostgreSQL and Valkey another 322 MB. Agentgateway, GoModel, LiteLLM Rust and Portkey ran without a database.

At the median, with rounds that overlap: Agentgateway added less than Kaeso at 4 and 16 clients and in both agent sessions, and GoModel less at the median with 16 clients.

With request logs on, Kaeso served 21% fewer requests a second, 6,422, and its databases took 1,168 MB.

Between Kaeso 0.12.2 and 0.12.1 the rounds overlap in every measure, so this run shows no difference between them.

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
| LiteLLM Python | One master key | Nothing, no database | Two workers, one for each core, as [LiteLLM's guide](https://docs.litellm.ai/docs/proxy/prod) says for a single machine. Earlier runs gave it one |

Two settings were tried for three gateways, three rounds each on this machine before the run, and the faster one counts:

| Requests a second, 64 clients | Counts | The other setting |
| --- | --- | --- |
| Agentgateway | 8,193 (8,125 to 8,597), `RUST_LOG=warn` | 7,144 (7,144 to 7,173), a log line for each request |
| Bifrost | 2,278 (2,278 to 2,282), its guide's settings | 2,173 (2,149 to 2,192), its defaults |
| LiteLLM Python | 84 (84 to 85), two workers | 46 (45 to 47), one worker |

Their raw results are in `results/raw/side/`.

## The machine

A DigitalOcean CPU-Optimized droplet (`c-4`): 4 **dedicated** vCPUs of an Intel Xeon Platinum 8168 at 2.7 GHz and 8 GB in London (`lon1`), with Ubuntu 24.04. The gateway had two of the cores; the mock provider, the drivers and Kaeso's databases had the other two. The driver reached about 24,900 requests a second straight to the mock, so the gateways were the limit.

Kaeso's author ran this, on one machine. BerriAI calls its own published results single-host and vendor-run, and the same holds here.

## The files

- `versions.txt`: every image by its digest, and the benchmark's commit.
- `plan.py`: what is measured, and the rule for the rounds, set before the run: three, or five when any gateway's requests a second lie further apart than a tenth of their median. The widest here was 8.4%, for Kaeso 0.12.1 with request logs on, so three rounds it was.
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

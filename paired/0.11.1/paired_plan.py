"""What the test measures and how it is judged, for paired.py and analyse.py alike. Written before the test ran."""
VERSIONS = ["0.8.0", "0.10.7", "0.11.1"]
NEWEST = VERSIONS[-1]
NAMES = [f"kaeso-{logs}{v}" for logs in ("", "logs-") for v in VERSIONS]
# The first pair is the release's question, the second how far it is from 0.8.0. The third says what there was to regain.
PAIRS = [("0.10.7", "0.11.1"), ("0.8.0", "0.11.1"), ("0.8.0", "0.10.7")]
SEEDS = {"room": 1700, "capacity": 1800, "latency": 1900}
FULL = 64
LOAD = ("mock", "probe", "databases")
# Enough for 10 seconds and more of each release; the direct run answers several times as many a second.
COUNT, DIRECT_COUNT = 100_000, 200_000
SWEEP = [(1, 1000), (4, 2000), (16, 4000)]
# The load has room when no part of it uses more than half of its CPUs, the direct runs answer on average at least three times
# as many requests a second as the gateway, and half of the load's CPUs change the gateway's requests a second by less than 5%.
MOST_USED, LEAST_DIRECT, HALF_MOVES = 0.5, 3, 5

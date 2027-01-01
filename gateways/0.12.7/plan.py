"""What the run measures, read from versions.txt, and the rule for its rounds. Written before the run.

A new run needs only new lines in versions.txt: the Kaeso releases (each one a gateway of its own, with request logs off and
on) and the newest image of every other gateway, all by digest.
"""

import json
import sys
from pathlib import Path

PINS = dict(line.split() for line in (Path(__file__).parent / "versions.txt").read_text().splitlines() if "@sha256:" in line)


def image(repository: str) -> str:
    """The one image of a repository, by the tag setup.sh gave its digest."""
    [tag] = [tag for tag in PINS if tag.rsplit(":", 1)[0] == repository]
    return tag


def version(repository: str) -> str:
    return image(repository).rsplit(":", 1)[1].removeprefix("v")


KAESO = "ghcr.io/logicplanes/kaeso-gateway"
LITELLM = "ghcr.io/berriai/litellm"
BIFROST = "maximhq/bifrost"
GOMODEL = "enterpilot/gomodel"
AGENTGATEWAY = "ghcr.io/agentgateway/agentgateway"
PORTKEY = "portkeyai/gateway"

# Every Kaeso release measured in the same rounds as the other gateways, oldest first.
KAESO_VERSIONS = sorted((t.rsplit(":", 1)[1] for t in PINS if t.startswith(f"{KAESO}:")), key=lambda v: tuple(map(int, v.split("."))))

LABELS = {
    **{f"kaeso-{v}": f"Kaeso {v}" for v in reversed(KAESO_VERSIONS)},
    **{f"kaeso-logs-{v}": f"Kaeso {v} (request logs on)" for v in reversed(KAESO_VERSIONS)},
    "litellm-rust": f"LiteLLM Rust {version(LITELLM)}",
    "agentgateway": f"Agentgateway {version(AGENTGATEWAY)}",
    "gomodel": f"GoModel {version(GOMODEL)}",
    "bifrost": f"Bifrost {version(BIFROST)}",
    "portkey": f"Portkey {version(PORTKEY)}",
    "litellm-python": f"LiteLLM Python {version(LITELLM)}",
}
OFF = ["#020617", "#1e40af", "#2563eb", "#60a5fa", "#93c5fd", "#bfdbfe"]
ON = ["#022c22", "#155e75", "#0891b2", "#22d3ee", "#67e8f9", "#a5f3fc"]
COLORS = {
    **{f"kaeso-{v}": OFF[i] for i, v in enumerate(reversed(KAESO_VERSIONS))},
    **{f"kaeso-logs-{v}": ON[i] for i, v in enumerate(reversed(KAESO_VERSIONS))},
    "litellm-rust": "#16a34a",
    "agentgateway": "#ca8a04",
    "gomodel": "#db2777",
    "bifrost": "#ea580c",
    "portkey": "#7c3aed",
    "litellm-python": "#64748b",
}

# Three rounds, and two more when three are too few: when any gateway's requests a second lie further apart than a tenth of
# their median, between its lowest round and its highest. The rule looks at the spread alone, never at who is ahead.
ROUNDS, MORE_ROUNDS, MOST_SPREAD = 3, 5, 0.1


def rounds_needed(results: dict) -> int:
    for name in LABELS:
        rps = sorted(results[f"r{r}:{name}"]["gateway"]["rps"] for r in range(1, ROUNDS + 1))
        if (rps[-1] - rps[0]) / rps[1] > MOST_SPREAD:
            print(f"{LABELS[name]}: {rps[0]:.0f} to {rps[-1]:.0f} requests a second, more than a tenth apart", file=sys.stderr)
            return MORE_ROUNDS
    return ROUNDS


if __name__ == "__main__":
    print(rounds_needed(json.loads(Path("/root/cap/results.json").read_text())))

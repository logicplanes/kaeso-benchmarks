#!/usr/bin/env bash
# Prepares a fresh Ubuntu 24.04 machine with sixteen or eight CPUs, as root: Docker, BerriAI/ai-gateway-bench at the pinned commit, every
# image by its digest, and the scripts and configs in /root where paired.py expects them.
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
BENCH_COMMIT=44365ca99307c2fde47c7ca0aa5e17c1665dcf38

export DEBIAN_FRONTEND=noninteractive
# A quiet machine: nothing scheduled may start while the benchmark runs, and the kernel settings the run used.
command -v cloud-init >/dev/null && cloud-init status --wait >/dev/null || true
systemctl disable --now unattended-upgrades apt-daily.timer apt-daily-upgrade.timer man-db.timer fwupd-refresh.timer motd-news.timer e2scrub_all.timer fstrim.timer logrotate.timer sysstat-collect.timer 2>/dev/null || true
systemctl disable --now snapd snapd.socket snapd.seeded droplet-agent do-agent 2>/dev/null || true
echo never > /sys/kernel/mm/transparent_hugepage/enabled || true
swapoff -a || true
sysctl -w vm.swappiness=0 kernel.numa_balancing=0 net.core.somaxconn=65535 net.ipv4.ip_local_port_range="1024 65535" net.ipv4.tcp_tw_reuse=1 >/dev/null
# Keep database, gateway and mock listener ports out of the client source-port pool.
sysctl -w net.ipv4.ip_local_reserved_ports=5432,6379,8080,8101-8103,8123,8787,9000,9004-9005,9009-9010,9100 >/dev/null
# A machine that just booted is still running cloud-init and its first package updates: wait for both.
command -v cloud-init >/dev/null && cloud-init status --wait >/dev/null || true
APT="apt-get -o DPkg::Lock::Timeout=900"
$APT update -q
$APT install -yq docker.io python3-venv python3-pip build-essential pkg-config libssl-dev git jq curl util-linux
systemctl enable --now docker

[ -x "$HOME/.cargo/bin/cargo" ] || curl -sSf https://sh.rustup.rs | RUSTUP_INIT_SKIP_PATH_CHECK=yes sh -s -- -y --profile minimal
. "$HOME/.cargo/env"

cd /root
[ -d ai-gateway-bench ] || git clone -q https://github.com/BerriAI/ai-gateway-bench.git
git -C ai-gateway-bench checkout -q "$BENCH_COMMIT"
(
  cd ai-gateway-bench
  python3 -m venv .venv
  .venv/bin/pip install -q -r requirements.txt
  cargo build --release -q -p mock-upstream -p load-probe
)

# The gateway images people install: by the digest each release's release.json names. 0.8.0 and 0.10.7 are pinned here too.
declare -A pinned=(
  [0.8.0]=sha256:978b1dd6444585c09cee954cf700dd596bc0d11bf60a1d2a3407b993b5046709
  [0.10.7]=sha256:59de5cb536c8f4cc4309bc0ed2f7da19e939aad283b263d5f1f8309ac5bcf739
)
: > /root/versions.txt
for v in ${VERSIONS:-$(cd "$HERE" && python3 -c 'import paired_plan; print(*paired_plan.VERSIONS)')}; do
  digest="$(curl -fsSL --retry 5 "https://github.com/logicplanes/kaeso/releases/download/v$v/release.json" |
    jq -er --arg v "$v" 'select(.version == $v) | .images.gateway | select(.name == "ghcr.io/logicplanes/kaeso-gateway") | .digest')"
  [[ "$digest" =~ ^sha256:[0-9a-f]{64}$ ]] || { echo "v$v names no gateway image" >&2; exit 1; }
  [[ -z "${pinned[$v]:-}" || "${pinned[$v]}" == "$digest" ]] || { echo "v$v is not the image measured before" >&2; exit 1; }
  docker pull -q "ghcr.io/logicplanes/kaeso-gateway@$digest"
  docker tag "ghcr.io/logicplanes/kaeso-gateway@$digest" "ghcr.io/logicplanes/kaeso-gateway:$v"
  echo "ghcr.io/logicplanes/kaeso-gateway:$v ghcr.io/logicplanes/kaeso-gateway@$digest" >> /root/versions.txt
done
# Kaeso's databases: run.py names them by digest already.
for image in postgres:18.6-alpine@sha256:9ba53c7d41ea093baf5c1ba635ba5434c4f979880527d49bb7d9237d3193085b \
  valkey/valkey:9.1.3-alpine@sha256:bf09d58e96d6b4524a15396b65b242bbe18beebbcc15a04d8ee75ddac62fae0b \
  clickhouse/clickhouse-server:26.3.62.3-alpine@sha256:1d45e52080e6ed136a6377863046a0e53d69fb0418d799f12e23184ed6460c55; do
  docker pull -q "$image"
  echo "$image $image" >> /root/versions.txt
done

# The scripts and configs where they expect to be.
cp "$HERE"/{siblings,run,paired,paired_plan}.py /root/
mkdir -p /root/cfg && cp "$HERE"/cfg/* /root/cfg/

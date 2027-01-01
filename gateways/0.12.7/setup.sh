#!/usr/bin/env bash
# Prepares a fresh Ubuntu 24.04 machine with four cores, as root, the way the 0.12.7 run was prepared:
# Docker, BerriAI/ai-gateway-bench at the pinned commit, every image of versions.txt pulled by the digest the run used,
# and the scripts and configs in /root where run.py and run_capacity.py expect them.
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
sysctl -w net.ipv4.ip_local_reserved_ports=5432,6379,8080,8101-8105,8123,8787,9000,9004-9005,9009-9010,9100,15000,15020-15021 >/dev/null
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

# Every image by its digest, tagged with the name the scripts use.
while read -r tag pin; do
  [[ "$pin" == *@sha256:* ]] || continue
  docker pull -q "$pin"
  [ "${pin%@*}" = "$tag" ] || docker tag "$pin" "$tag"
done < "$HERE/versions.txt"
cp "$HERE/versions.txt" /root/

# The scripts and configs where they expect to be.
cp "$HERE"/{plan,run,run_capacity,validate,analyze,analyze_cap,smoke}.py /root/
mkdir -p /root/cfg && cp "$HERE"/cfg/* /root/cfg/
echo "Ready. Run: cd /root && ai-gateway-bench/.venv/bin/python run.py && ai-gateway-bench/.venv/bin/python run_capacity.py"

#!/usr/bin/env bash
set -euo pipefail
printf 'Started (UTC): '; date -u +%FT%TZ
printf 'DigitalOcean %s, %s, %s vCPUs\n' "$(cat /root/size)" "$(curl -s --max-time 3 http://169.254.169.254/metadata/v1/region || echo 'region unknown')" "$(nproc)"
lscpu | grep -E '^(Architecture|CPU\(s\)|Model name|Thread\(s\) per core|Core\(s\) per socket|Socket\(s\)|Hypervisor vendor):'
awk '/^MemTotal:/ {print}' /proc/meminfo
grep '^PRETTY_NAME=' /etc/os-release
uname -sr
printf '\nRuntime versions\n'
docker version -f 'Docker client {{.Client.Version}}, server {{.Server.Version}}'
python3 --version
/root/.cargo/bin/rustc --version
/root/.cargo/bin/cargo --version
git -C /root/ai-gateway-bench rev-parse HEAD
printf '\nPinned image references and local image IDs\n'
while read -r tag pin; do
  [[ "$pin" == *@sha256:* ]] || continue
  digest_id=$(docker image inspect -f '{{.Id}}' "$pin")
  if docker image inspect -f '{{.Id}}' "$tag" > /dev/null 2>&1; then
    test "$(docker image inspect -f '{{.Id}}' "$tag")" = "$digest_id"
  fi
  printf '%s %s\n' "$pin" "$digest_id"
done < /root/versions.txt
printf '\nCPUs of each part\n'
cat /root/layout.json

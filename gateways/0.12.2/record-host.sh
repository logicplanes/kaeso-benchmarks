#!/usr/bin/env bash
set -euo pipefail
printf 'Started (UTC): '; date -u +%FT%TZ
printf 'DigitalOcean c-4, %s, four dedicated vCPUs\n' "$(curl -s --max-time 3 http://169.254.169.254/metadata/v1/region || echo 'region unknown')"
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
printf '\nLiteLLM Rust binary digest\n'
docker run --rm --entrypoint sha256sum "$(python3 -c 'import plan; print(plan.image(plan.LITELLM))')" /app/.venv/bin/litellm-gateway | awk '{print $1}'
printf '\nPinned image references and local image IDs\n'
while read -r tag pin; do
  [[ "$pin" == *@sha256:* ]] || continue
  digest_id=$(docker image inspect -f '{{.Id}}' "$pin")
  if docker image inspect -f '{{.Id}}' "$tag" > /dev/null 2>&1; then
    test "$(docker image inspect -f '{{.Id}}' "$tag")" = "$digest_id"
  fi
  printf '%s %s\n' "$pin" "$digest_id"
done < versions.txt

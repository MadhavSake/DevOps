#!/usr/bin/env bash
# Usage: SEVERITY=HIGH,CRITICAL ./scan-image.sh <image:tag>
# Scans a local image with Trivy (run through Docker, so nothing needs installing).
# Exit codes: 0 = no findings at the chosen severity, 1 = findings, 2 = usage error
set -euo pipefail

image="${1:-}"
if [ -z "$image" ]; then
  echo "Usage: SEVERITY=HIGH,CRITICAL $0 <image:tag>" >&2
  exit 2
fi

severity="${SEVERITY:-CRITICAL}"
cache="${TRIVY_CACHE:-$HOME/.cache/trivy}"
mkdir -p "$cache"

echo "Scanning $image for severity: $severity (unfixed findings are ignored)"
docker run --rm \
  -v /var/run/docker.sock:/var/run/docker.sock \
  -v "$cache:/root/.cache" \
  aquasec/trivy:latest image \
  --severity "$severity" \
  --ignore-unfixed \
  --exit-code 1 \
  "$image"

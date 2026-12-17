#!/usr/bin/env bash
# Usage: ./shift.sh 100-0 | 90-10 | 50-50 | 0-100
# Switches the router to a traffic split and reloads it. Run it from this folder.
set -euo pipefail

split="${1:?usage: $0 100-0|90-10|50-50|0-100}"
src="router/router-${split}.conf"

if [ ! -f "$src" ]; then
  echo "Unknown split: $split" >&2
  exit 2
fi

cp "$src" router/active.conf
docker compose exec -T router nginx -t
docker compose exec -T router nginx -s reload
echo "Router now uses $split (on-prem to cloud)."

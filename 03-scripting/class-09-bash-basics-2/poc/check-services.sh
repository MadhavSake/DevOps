#!/usr/bin/env bash
# Usage: ./check-services.sh <service> [service...]
# Prints OK or DOWN for each systemd service.
# Exit codes: 0 = all active, 1 = at least one is not active, 2 = usage error
set -euo pipefail

if [ "$#" -eq 0 ]; then
  echo "Usage: $0 <service> [service...]" >&2
  exit 2
fi

down=0

check_service() {
  local name="$1"
  if systemctl is-active --quiet "$name"; then
    echo "OK   $name"
  else
    echo "DOWN $name"
    down=$((down + 1))
  fi
}

for svc in "$@"; do
  check_service "$svc"
done

if [ "$down" -gt 0 ]; then
  echo "$down service(s) not active" >&2
  exit 1
fi

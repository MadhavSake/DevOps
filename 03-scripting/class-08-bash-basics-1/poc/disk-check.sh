#!/usr/bin/env bash
# Usage: ./disk-check.sh [limit_percent]
# Exit codes: 0 = OK, 1 = disk usage at or above the limit
set -euo pipefail

limit="${1:-80}"
used=$(df --output=pcent / | tail -n 1 | tr -dc '0-9')

if [ "$used" -ge "$limit" ]; then
  echo "WARN: / is ${used}% used (limit ${limit}%)"
  exit 1
fi

echo "OK: / is ${used}% used (limit ${limit}%)"

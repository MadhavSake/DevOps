#!/usr/bin/env bash
# Usage: ./check-file.sh <path>
# Exit codes: 0 = file or directory exists, 1 = missing, 2 = usage error
set -euo pipefail

if [ "$#" -ne 1 ]; then
  echo "Usage: $0 <path>" >&2
  exit 2
fi

path="$1"

if [ -f "$path" ]; then
  echo "$path is a file ($(wc -c < "$path") bytes)"
elif [ -d "$path" ]; then
  echo "$path is a directory"
else
  echo "$path does not exist" >&2
  exit 1
fi

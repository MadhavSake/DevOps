#!/usr/bin/env bash
# Creates a folder of sample files that stands in for the application's uploads.
set -euo pipefail

dir="${1:-uploads}"
mkdir -p "$dir/2027" "$dir/invoices"
for i in $(seq 1 12); do
  echo "customer document $i" > "$dir/2027/doc-$i.txt"
done
for i in $(seq 1 8); do
  echo "invoice $i amount $((i * 100))" > "$dir/invoices/inv-$i.txt"
done
echo "Created $(find "$dir" -type f | wc -l | tr -d ' ') files in $dir/"

#!/usr/bin/env bash
# Generates a sample application log at logs/app.log (about 200 lines).
# Format: DATE TIME LEVEL SERVICE message

set -eu

mkdir -p logs
out="logs/app.log"
: > "$out"

levels=(INFO INFO INFO INFO WARN ERROR)
services=(auth payment orders search)
messages=(
  "request completed"
  "slow response"
  "connection refused"
  "timeout calling downstream"
  "cache miss"
  "user login"
)

for i in $(seq 1 200); do
  level=${levels[$((RANDOM % ${#levels[@]}))]}
  service=${services[$((RANDOM % ${#services[@]}))]}
  msg=${messages[$((RANDOM % ${#messages[@]}))]}
  printf '2027-01-15 10:%02d:%02d %s %s %s\n' $((i / 60)) $((i % 60)) "$level" "$service" "$msg" >> "$out"
done

echo "Wrote $(wc -l < "$out") lines to $out"

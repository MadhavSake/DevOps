#!/usr/bin/env bash
# Usage: ./triage.sh [namespace]
# A first look at a namespace: unhealthy Pods, recent warnings, and Services with no endpoints.
# It only reads. It changes nothing.
set -euo pipefail

ns="${1:-default}"

echo "== Context: $(kubectl config current-context)   Namespace: $ns"

echo
echo "== Pods that are not Running, or not Ready"
kubectl get pods -n "$ns" --no-headers 2>/dev/null \
  | awk '{ split($2, r, "/"); if ($3 != "Running" || r[1] != r[2]) print }' || true

echo
echo "== Pods with restarts"
kubectl get pods -n "$ns" --no-headers 2>/dev/null | awk '$4 > 0 { print }' || true

echo
echo "== Newest warning events"
kubectl get events -n "$ns" --field-selector type=Warning --sort-by=.lastTimestamp 2>/dev/null | tail -n 12 || true

echo
echo "== Services without endpoints"
for svc in $(kubectl get svc -n "$ns" -o name 2>/dev/null | sed 's|service/||'); do
  addrs=$(kubectl get endpoints "$svc" -n "$ns" -o jsonpath='{.subsets[*].addresses[*].ip}' 2>/dev/null || true)
  if [ -z "$addrs" ]; then
    echo "$svc has no ready endpoints"
  fi
done

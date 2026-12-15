#!/usr/bin/env bash
# health-check.sh - basic server health check (skeleton)
# Exit codes: 0 = healthy, 1 = at least one problem found
set -euo pipefail

# --- configuration (override with environment variables) ---
DISK_LIMIT="${DISK_LIMIT:-80}"
MEM_LIMIT="${MEM_LIMIT:-80}"
LOG_FILE="${LOG_FILE:-./health.log}"

problems=0

# --- helpers ---
log() {
  echo "$(date '+%F %T') $*" | tee -a "$LOG_FILE"
}

problem() {
  log "WARN $*"
  problems=$((problems + 1))
}

# --- checks (one function each) ---
check_disk() {
  # TODO: read the used percentage of / and compare it with DISK_LIMIT
  # use: log "OK   ..." when fine, problem "..." when not
  :
}

check_memory() {
  # TODO: read the memory used percentage and compare it with MEM_LIMIT
  :
}

check_load() {
  # TODO: compare the 1-minute load average with the number of cores
  # hint: use awk for the decimal comparison
  :
}

check_failed_services() {
  # TODO: if systemctl exists, count failed units and warn when more than 0
  :
}

show_top_processes() {
  # TODO: log the top 5 processes by CPU (information only, not a problem)
  :
}

# --- main ---
log "INFO health check started on $(hostname)"
check_disk
check_memory
check_load
check_failed_services
show_top_processes

if [ "$problems" -gt 0 ]; then
  log "RESULT $problems problem(s)"
  exit 1
fi

log "RESULT healthy"

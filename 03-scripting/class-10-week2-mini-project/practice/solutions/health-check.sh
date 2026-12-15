#!/usr/bin/env bash
# health-check.sh - basic server health check (reference solution)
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

# --- checks ---
check_disk() {
  local used
  used=$(df --output=pcent / | tail -n 1 | tr -dc '0-9')
  if [ "$used" -ge "$DISK_LIMIT" ]; then
    problem "disk / is ${used}% used (limit ${DISK_LIMIT}%)"
  else
    log "OK   disk / is ${used}% used"
  fi
}

check_memory() {
  local used
  used=$(free | awk '/Mem:/ {printf "%d", $3 / $2 * 100}')
  if [ "$used" -ge "$MEM_LIMIT" ]; then
    problem "memory is ${used}% used (limit ${MEM_LIMIT}%)"
  else
    log "OK   memory is ${used}% used"
  fi
}

check_load() {
  local load cores
  load=$(awk '{print $1}' /proc/loadavg)
  cores=$(nproc)
  if awk -v l="$load" -v c="$cores" 'BEGIN { exit !(l > c) }'; then
    problem "load ${load} is above the core count (${cores})"
  else
    log "OK   load ${load} with ${cores} core(s)"
  fi
}

check_failed_services() {
  if ! command -v systemctl >/dev/null 2>&1; then
    log "INFO systemctl not available, skipping service check"
    return 0
  fi
  local failed
  failed=$(systemctl --failed --no-legend --plain 2>/dev/null | wc -l)
  if [ "$failed" -gt 0 ]; then
    problem "${failed} failed systemd service(s): $(systemctl --failed --no-legend --plain | awk '{print $1}' | paste -sd, -)"
  else
    log "OK   no failed services"
  fi
}

show_top_processes() {
  log "INFO top 5 processes by CPU:"
  ps -eo pid,comm,%cpu,%mem --sort=-%cpu | head -n 6 | while IFS= read -r line; do
    log "     $line"
  done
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

# Solutions: Class 10

The reference script is [health-check.sh](health-check.sh).

**1.** The `RESULT healthy` or `RESULT N problem(s)` line.

**2.** `DISK_LIMIT=1 ./health-check.sh`

**3.**
```bash
log "INFO uptime: $(uptime -p)"
```

**4.**
```bash
check_port() {
  local port="$1"
  if ss -tuln | grep -q ":${port} "; then
    log "OK   port ${port} is listening"
  else
    problem "nothing is listening on port ${port}"
  fi
}
check_port 22
```

**5.** Add `QUIET=0`, parse `--quiet` to set `QUIET=1`, and change `log`:
```bash
log() {
  local line; line="$(date '+%F %T') $*"
  echo "$line" >> "$LOG_FILE"
  if [ "$QUIET" -eq 0 ] || [[ "$*" == WARN* || "$*" == RESULT* ]]; then echo "$line"; fi
}
```

**6.**
```bash
INODE_LIMIT="${INODE_LIMIT:-80}"
check_inodes() {
  local used
  used=$(df -i --output=ipcent / | tail -n 1 | tr -dc '0-9')
  [ "$used" -ge "$INODE_LIMIT" ] && problem "inodes ${used}% used" || log "OK   inodes ${used}% used"
}
```

**7.**
```bash
if [ "$(id -u)" -eq 0 ]; then LOG_FILE="${LOG_FILE:-/var/log/health-check.log}"; fi
LOG_FILE="${LOG_FILE:-./health.log}"
```

**8.** (1) Is cron running? `systemctl status cron`, and look at cron lines in `journalctl -u cron`. (2) Is the cron line correct, with absolute paths and the right user? (3) Can that user write to the log file, and does the script rely on environment variables that cron does not set?

**9.**
```bash
exec 9>/tmp/health.lock
flock -n 9 || { echo "already running"; exit 0; }
```

**10.**
```bash
printf '{"host":"%s","problems":%d,"disk":%d}\n' "$(hostname)" "$problems" "$used_disk"
```
Store the disk value in a global variable inside `check_disk`.

**11.**
```ini
# health.service
[Service]
Type=oneshot
ExecStart=/home/me/devops/health/health-check.sh
# health.timer
[Timer]
OnCalendar=*:0/5
[Install]
WantedBy=timers.target
```
Enable with `sudo systemctl enable --now health.timer`. Timers give you logs in the journal, `systemctl list-timers`, and dependency control. cron is simpler and everywhere, so know both.

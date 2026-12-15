# Class 09: Bash Basics 2 (Loops, Functions, cron)

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** [Class 08](../class-08-bash-basics-1/README.md)

Now you repeat work, organize code into functions, and run scripts on a schedule.

## 1. Loops

```bash
# for: repeat for each item
for server in web-1 web-2 db-1; do
  echo "Checking $server"
done

# for with a file list
for f in /var/log/*.log; do
  echo "$f"
done

# counting
for i in $(seq 1 5); do echo "Attempt $i"; done

# while: repeat while a condition is true
count=0
while [ "$count" -lt 3 ]; do
  echo "count=$count"
  count=$((count + 1))
done

# read a file line by line
while IFS= read -r line; do
  echo "Line: $line"
done < servers.txt
```

Use `break` to leave a loop and `continue` to skip to the next item.

## 2. Arrays and arithmetic

```bash
services=(ssh cron rsyslog)
echo "${services[0]}"        # first item
echo "${#services[@]}"       # number of items
for s in "${services[@]}"; do echo "$s"; done

total=$((5 + 3 * 2))         # 11
```

## 3. Functions

```bash
log() {
  echo "$(date '+%F %T') $*"
}

check_disk() {
  local used
  used=$(df --output=pcent / | tail -n 1 | tr -dc '0-9')
  echo "$used"
}

log "disk is $(check_disk)% full"
```

- `local` keeps a variable inside the function.
- A function can `return` a number (an exit code). To return text, `echo` it and capture with `$(...)`.

## 4. case

```bash
case "$1" in
  start)  echo "starting" ;;
  stop)   echo "stopping" ;;
  *)      echo "Usage: $0 {start|stop}" >&2; exit 2 ;;
esac
```

## 5. Retry pattern (common in DevOps)

```bash
for attempt in 1 2 3; do
  if curl -fsS https://example.com >/dev/null; then
    echo "ok"; break
  fi
  echo "attempt $attempt failed, retrying"; sleep 2
done
```

## 6. cron: running on a schedule

```bash
crontab -e       # edit your schedule
crontab -l       # list it
```

Format: five time fields, then the command.

```
┌ minute (0-59)
│ ┌ hour (0-23)
│ │ ┌ day of month (1-31)
│ │ │ ┌ month (1-12)
│ │ │ │ ┌ day of week (0-7, Sunday is 0 or 7)
* * * * *  command
```

| Schedule | Meaning |
|----------|---------|
| `*/5 * * * *` | Every 5 minutes |
| `0 2 * * *` | Every day at 02:00 |
| `30 1 * * 1` | Mondays at 01:30 |
| `0 9 * * 1-5` | Weekdays at 09:00 |

### cron pitfalls

- cron has a **minimal environment**: use absolute paths for scripts and commands.
- Output goes nowhere by default. Redirect it: `>> /var/log/job.log 2>&1`.
- Make scripts executable and test them by hand first.
- cron uses the server's time zone.
- Make jobs safe to run twice (or use `flock` to avoid overlap).

In WSL, start the cron service first: `sudo systemctl enable --now cron`.

Note: cloud schedulers (EventBridge, GitHub Actions `schedule:`, Kubernetes CronJob) use the same five-field format.

## Real projects

- Looping over servers, regions, or buckets to run a command
- Retry logic around flaky network calls in CI
- Nightly backups and cleanup of old files
- Health check scripts run every few minutes

## Common mistakes

| Mistake | Fix |
|---------|-----|
| `for f in $(ls)` | Use `for f in *` so names with spaces work |
| Using `=` inside `[ ]` for numbers | Use `-eq`, `-lt` for numbers |
| cron job works by hand, fails in cron | Absolute paths, set `PATH`, redirect output to a log |
| Forgetting `local` | Variables leak into the rest of the script |
| Script runs twice at the same time | Use `flock -n /tmp/job.lock script.sh` |

## Recap

- `for` and `while` repeat work. Arrays hold lists.
- Functions keep scripts readable. `local` limits scope.
- `case` handles options. A retry loop handles flaky steps.
- cron runs scripts on a schedule, with five time fields and a minimal environment.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)

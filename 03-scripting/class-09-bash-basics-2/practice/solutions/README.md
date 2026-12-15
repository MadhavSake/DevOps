# Solutions: Class 09

**1.**
```bash
for i in $(seq 1 10); do
  if [ $((i % 2)) -eq 0 ]; then echo "$i even"; else echo "$i odd"; fi
done
```

**2.**
```bash
servers=(web-1 web-2 db-1)
for i in "${!servers[@]}"; do echo "$i: ${servers[$i]}"; done
```

**3.**
```bash
greet() { echo "Hello, $1"; }
greet Madhav
greet DevOps
```

**4.**
```bash
#!/usr/bin/env bash
set -euo pipefail
total=0
for f in "$@"; do
  n=$(wc -l < "$f")
  echo "$f: $n"
  total=$((total + n))
done
echo "total: $total"
```

**5.**
```bash
while IFS= read -r line; do
  [[ -z "$line" || "$line" == \#* ]] && continue
  echo "Pinging $line"
done < servers.txt
```

**6.**
```bash
#!/usr/bin/env bash
set -euo pipefail
dir="${1:?usage: $0 <dir> <days> [--delete]}"
days="${2:?usage: $0 <dir> <days> [--delete]}"
echo "Files older than $days days in $dir:"
find "$dir" -type f -mtime +"$days" -print
if [ "${3:-}" = "--delete" ]; then
  find "$dir" -type f -mtime +"$days" -delete
  echo "Deleted."
fi
```

**7.**
```
30 18 * * 1-5  /path/script.sh      # minute 30, hour 18, any day, any month, Mon to Fri
0 3 1 * *      /path/script.sh      # minute 0, hour 3, day 1, any month, any weekday
```

**8.**
```bash
#!/usr/bin/env bash
times="${1:?usage: $0 <times> <command...>}"
shift
for attempt in $(seq 1 "$times"); do
  if "$@"; then exit 0; fi
  echo "attempt $attempt failed" >&2
  sleep 2
done
exit 1
```

**9.** Problems: (1) `backup.sh` has no absolute path and cron's `PATH` and working directory differ. (2) `data` and `backups` are relative paths. (3) Output is not redirected, so errors vanish. Also check the execute bit. Fixed:
```
* * * * * /home/me/bin/backup.sh /home/me/data /home/me/backups >> /home/me/backup.log 2>&1
```

**10.** Terminal 1: `flock -n /tmp/job.lock sleep 30`. Terminal 2: `flock -n /tmp/job.lock echo run; echo $?` prints `1` right away because the lock is held.

**11.** Use `while getopts "v" opt; do case $opt in v) verbose=1;; esac; done; shift $((OPTIND - 1))`, then print `systemctl show -p ActiveEnterTimestamp "$svc"` when `verbose` is set.

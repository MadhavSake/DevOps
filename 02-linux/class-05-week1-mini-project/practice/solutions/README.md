# Solutions: Class 05

**1.**
```bash
{ echo; echo "== Resources =="; free -h; echo "CPUs: $(nproc)"; } >> audit-report.txt
```

**2.**
```bash
echo "Audited by $(whoami) on $(date '+%F')" >> audit-report.txt
```

**3.**
```bash
find ~ -type f -exec du -h {} + 2>/dev/null | sort -rh | head -n 5
```

**4.**
```bash
find /var/log -type f -mtime -1 2>/dev/null
```

**5.** The command prints only accounts with UID 0. The expected output is `root` alone. Any other name is a serious finding.

**6.** Example helper:
```bash
section() {
  echo; echo "== $1 =="; echo "(run at $(date '+%T'))"
}
```
Then print the command text before each command, as in the POC.

**7.** Example skeleton:
```bash
#!/usr/bin/env bash
set -euo pipefail
out="audit-report.txt"
echo "SERVER AUDIT - $(date '+%F %T')" > "$out"
{
  echo "== System =="; uname -r
  echo "== Disk ==";   df -h
} >> "$out"
echo "Wrote $out"
```

**8.** Example: "Risk: a private key file in the project folder is readable by every user on the system. Impact: anyone with access could use it to log in as us. Fix: set the file to mode 600 and rotate the key if the host is shared. We will verify with `find -name '*.pem' ! -perm 600`."

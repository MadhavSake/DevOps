# Solutions: Class 08

**1.**
```bash
#!/usr/bin/env bash
echo "User: $(whoami)"
echo "Host: $(hostname)"
echo "Date: $(date +%F)"
```

**2.**
```bash
#!/usr/bin/env bash
echo "Arguments: $#"
printf '%s\n' "$@"
```

**3.**
```bash
ls /etc/hosts; echo $?   # 0
ls /nope;      echo $?   # non-zero (2)
```

**4.**
```bash
#!/usr/bin/env bash
set -euo pipefail
f="${1:?usage: $0 <file>}"
if [ -f "$f" ]; then
  cp "$f" "$f.bak"
  echo "Copied to $f.bak"
else
  echo "$f not found" >&2
  exit 1
fi
```

**5.**
```bash
#!/usr/bin/env bash
if [ "$(id -u)" -eq 0 ]; then echo "running as root"; else echo "not root"; fi
```

**6.**
```bash
#!/usr/bin/env bash
port="${1:?usage: $0 <port>}"
if ss -tuln | grep -q ":${port} "; then
  echo "port $port is listening"
else
  echo "port $port is not listening"
  exit 1
fi
```

**7.** Use `path="${2:-/}"` and `df --output=pcent "$path"`.

**8.** If `$1` is empty, `rm -rf $dir/*` becomes `rm -rf /*`. If the value has a space, it splits into two paths. Fix:
```bash
#!/usr/bin/env bash
set -euo pipefail
dir="${1:?usage: $0 <dir>}"
rm -rf "${dir:?}"/*
```

**9.** `grep` returns exit code 1 for "no match", and `set -e` treats that as a failure. Option 1: `if grep -q needle file.txt; then ...; fi`. Option 2: `grep needle file.txt || true`.

**10.**
```bash
#!/usr/bin/env bash
missing=()
for tool in git docker aws; do
  command -v "$tool" >/dev/null 2>&1 || missing+=("$tool")
done
if [ "${#missing[@]}" -gt 0 ]; then
  echo "Missing: ${missing[*]}" >&2
  exit 1
fi
echo "All tools found"
```
(This uses a loop and an array, which are covered in Class 09.)

**11.** Common warnings: SC2086 (unquoted variable), SC2155 (declare and assign separately), SC2164 (use `cd ... || exit`).

# Hints: Class 08

- **Task 1:** `whoami`, `hostname`, `date +%F`.
- **Task 2:** Loop later in Class 09. For now use `echo "$1"; echo "$2"` or `printf '%s\n' "$@"`.
- **Task 4:** `cp "$1" "$1.bak"`. Print errors with `>&2`.
- **Task 5:** `id -u` prints 0 for root.
- **Task 6:** `ss -tuln | grep -q ":$1 "`. `grep -q` sets the exit code without printing.
- **Task 8:** With an empty `$dir` the command becomes `rm -rf /*`. Use `set -u` and `"${dir:?}"`.
- **Task 9:** `grep` exits 1 when there is no match. Use `if grep -q ...; then`, or `grep ... || true`.
- **Task 10:** `command -v git >/dev/null 2>&1`.

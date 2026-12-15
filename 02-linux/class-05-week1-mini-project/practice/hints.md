# Hints: Class 05

- **Task 1:** `free -h` and `nproc`.
- **Task 3:** `find ~ -type f -exec du -h {} + 2>/dev/null | sort -rh | head -n 5`.
- **Task 4:** `find /var/log -type f -mtime -1 2>/dev/null`.
- **Task 6:** Print a header line with `date` before each command's output.
- **Task 7:** Start the script with `#!/usr/bin/env bash` and `set -euo pipefail`. Test it with `bash script.sh`.
- **Task 8:** State the risk, the impact, the fix, and how you will verify.

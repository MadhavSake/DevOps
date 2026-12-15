# Hints: Class 03

- **Task 2:** `mkdir -p`.
- **Task 5:** `grep -cE "WARN|ERROR" file` counts matching lines.
- **Task 6:** `grep ERROR` then `awk '{print $4}'`, then `sort | uniq -c | sort -nr`.
- **Task 7:** `du -sh /var/* 2>/dev/null | sort -h | tail -n 5`.
- **Task 8:** `find /var/log -name "*.log" -mtime -1`.
- **Task 9:** The message is everything after the fourth column. Try `cut -d' ' -f5-`.
- **Task 10:** `>` captures normal output, `2>` captures errors. To combine, use `> out.txt 2>&1`.
- **Task 11:** Start with `df -h`, then `du -sh /* 2>/dev/null | sort -h` and go deeper into the biggest folder.

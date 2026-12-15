# Hints: Class 09

- **Task 1:** `for i in $(seq 1 10)` and `$((i % 2))`.
- **Task 2:** `"${!arr[@]}"` lists indexes.
- **Task 4:** Keep a running total with `total=$((total + n))`. `wc -l < "$f"` prints only the number.
- **Task 5:** Skip with `[[ -z "$line" || "$line" == \#* ]] && continue`.
- **Task 6:** `find "$dir" -type f -mtime +"$days"`. Add `-delete` only in the delete branch.
- **Task 7:** Weekdays are `1-5`. First of the month is `1` in the day-of-month field.
- **Task 8:** Use `"${@:2}"` to get every argument after the first.
- **Task 9:** Think about the path, the working directory, the execute bit, and where output goes.
- **Task 10:** `flock -n` fails immediately if the lock is held.
- **Task 11:** `getopts "v" opt` reads `-v`.

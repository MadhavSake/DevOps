# Hints: Class 06

- **Task 2:** `$$` is the PID of the current shell. PPID is its parent.
- **Task 3:** Compare the 1-minute load average with the number of cores.
- **Task 5:** `bg` resumes the job in the background, `fg` returns it to the foreground.
- **Task 7:** After editing the script, `sudo cp` it again, then `sudo systemctl restart heartbeat`.
- **Task 8:** `Restart=always` can restart after a clean exit, but `systemctl stop` is still treated as an intentional stop.
- **Task 9:** Look for `status=203/EXEC` in the status output.
- **Task 10:** The service user needs execute on the directories and read plus execute on the script.
- **Task 11:** Load counts processes in uninterruptible I/O wait too. Check `top` (the `wa` value), `vmstat 1 5`, and `iostat` if installed.

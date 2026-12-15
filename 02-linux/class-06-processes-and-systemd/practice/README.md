# Practice: Class 06

## 🟢 Easy

1. Run `ps aux | head -n 5`. Name each column in your own words.
2. Find the PID and parent PID of your current shell (`echo $$` and `ps -o pid,ppid,comm -p $$`).
3. Run `uptime` and `nproc`. Is the machine busy? Explain using the load average rule of thumb.
4. List the five services that use the most memory (`ps aux --sort=-%mem | head`).

## 🟡 Medium

5. Start `sleep 300`, pause it with Ctrl+Z, list it with `jobs`, resume it in the background with `bg`, then bring it to the front with `fg` and stop it with Ctrl+C.
6. Use `systemctl status cron` (or `ssh`). Find its PID, its state, and its last log lines. Then run `systemctl is-active cron`.
7. Change `heartbeat.service` so the message interval is 2 seconds (edit the script), reload, restart, and prove the change from the journal.
8. Write down what happens with `Restart=on-failure` versus `Restart=always` when you run `systemctl stop`. Test both.

## 🔴 Hard

9. Break-and-fix: change `ExecStart` in the unit to `/opt/heartbeat/missing.sh`, reload, and start. Read the error from `systemctl status` and `journalctl`. Fix it. Note the exit status shown by systemd.
10. Run `heartbeat.sh` as a different user (`User=alice` instead of `nobody`). What breaks if `alice` cannot read `/opt/heartbeat`? Reproduce it and fix with the least permissions needed.
11. Scenario: a server's load average is 12 on a 4-core machine, but CPU shows 20 percent. List three possible causes (hint: processes waiting for disk or network) and the command you would use to check each.

## Self-check

- I know why SIGTERM comes before SIGKILL.
- I can read `systemctl status` and `journalctl -u`.
- I can write a unit file from memory.

Solutions: [solutions/README.md](solutions/README.md)

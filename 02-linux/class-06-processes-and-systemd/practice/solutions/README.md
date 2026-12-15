# Solutions: Class 06

**1.** Columns: USER (owner), PID, %CPU, %MEM, VSZ (virtual memory), RSS (resident memory), TTY (terminal), STAT (state), START, TIME (CPU time), COMMAND.

**2.**
```bash
echo $$
ps -o pid,ppid,comm -p $$
```

**3.** Example: load 0.5 on 8 cores means the machine is mostly idle. Load 8 on 8 cores means it is fully used. Load well above the core count means processes are waiting.

**4.** `ps aux --sort=-%mem | head -n 6` (the first line is the header).

**5.**
```bash
sleep 300
# Ctrl+Z  -> Stopped
jobs
bg %1
fg %1
# Ctrl+C
```

**7.** Edit `sleep 5` to `sleep 2` in the script, then:
```bash
sudo cp heartbeat.sh /opt/heartbeat/heartbeat.sh
sudo systemctl restart heartbeat
journalctl -u heartbeat -n 6 --no-pager    # timestamps now 2 seconds apart
```

**8.** In both cases `systemctl stop` leaves the service `inactive`. The difference is a process that exits on its own: with `on-failure` a clean exit (code 0) is not restarted, with `always` it is.

**9.** `systemctl status` shows `status=203/EXEC` because the file does not exist, and `journalctl -u heartbeat` shows `Failed to execute /opt/heartbeat/missing.sh: No such file or directory`. Fix the path, `daemon-reload`, `restart`.

**10.** With `User=alice`, if `/opt/heartbeat` is `700 root`, you get `203/EXEC` with `Permission denied`. Fix with `chmod 755 /opt/heartbeat` and `chmod 755` on the script. Do not use 777.

**11.** Possible causes: (1) disk I/O wait (`top` `wa`, `vmstat 1 5`, `iostat -x 1`), (2) network filesystem or slow dependency (`mount`, `ss -tp`), (3) many short-lived processes or runnable threads (`ps -eo stat | sort | uniq -c`, look at R and D states).

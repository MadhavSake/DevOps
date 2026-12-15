# POC 06: Find a process, then run your own systemd service

**Goal:** Practice process control, then run a small script as a service that restarts itself.
**Time:** 30 min
**Track:** Local (Ubuntu in WSL with systemd on). Cost: free. On an EC2 Ubuntu instance the steps are identical.

## Prerequisites

```bash
ps -p 1 -o comm=      # must print: systemd
```

If it does not, follow the "systemd in WSL" section of the class notes first.

## Part A: Processes and signals

1. Start a background process and find it:

   ```bash
   sleep 600 &
   pgrep -a sleep
   ps aux | grep "[s]leep 600"
   ```

2. Ask it to stop, then confirm:

   ```bash
   kill $(pgrep -f "sleep 600")
   pgrep -a sleep || echo "gone"
   ```

3. See a process that ignores SIGTERM:

   ```bash
   bash -c 'trap "" TERM; sleep 600' &
   pid=$(pgrep -f "trap" | head -n 1)
   kill $pid;    sleep 1; ps -p $pid >/dev/null && echo "still running (ignored SIGTERM)"
   kill -9 $pid; sleep 1; ps -p $pid >/dev/null || echo "gone after SIGKILL"
   ```

4. Look at the machine:

   ```bash
   uptime
   nproc
   free -h
   ps aux --sort=-%mem | head -n 5
   ```

## Part B: A service

Files for this part: [heartbeat.sh](heartbeat.sh) and [heartbeat.service](heartbeat.service).

1. Install the script and the unit:

   ```bash
   sudo mkdir -p /opt/heartbeat
   sudo cp heartbeat.sh /opt/heartbeat/heartbeat.sh
   sudo chmod 755 /opt/heartbeat/heartbeat.sh
   sudo cp heartbeat.service /etc/systemd/system/heartbeat.service
   sudo systemctl daemon-reload
   ```

2. Start it and check:

   ```bash
   sudo systemctl enable --now heartbeat
   systemctl status heartbeat --no-pager
   journalctl -u heartbeat -n 5 --no-pager
   ```

   Expected: `active (running)` and lines like `heartbeat 2027-01-15 10:00:05`.

3. Prove that it restarts itself after a crash:

   ```bash
   systemctl show heartbeat -p MainPID
   sudo pkill -9 -f heartbeat.sh
   sleep 4
   systemctl show heartbeat -p MainPID
   systemctl status heartbeat --no-pager | head -n 5
   ```

   Expected: a different `MainPID` and the service is `active (running)` again.

4. Stop it on purpose (a clean stop is not restarted):

   ```bash
   sudo systemctl stop heartbeat
   systemctl is-active heartbeat
   ```

   Expected: `inactive`.

## Verify

- You found a process by name and stopped it with SIGTERM.
- You saw SIGTERM ignored and SIGKILL work.
- `heartbeat` restarted with a new PID after `kill -9`.

## Cleanup

```bash
pkill -f "sleep 600"          # leftover sleep processes from Part A
sudo systemctl disable --now heartbeat
sudo rm /etc/systemd/system/heartbeat.service
sudo rm -r /opt/heartbeat
sudo systemctl daemon-reload
```

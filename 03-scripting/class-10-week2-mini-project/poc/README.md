# POC 10: Build health-check.sh

**Goal:** Write a health-check script, test it with passing and failing limits, and schedule it.
**Time:** 40 min
**Track:** Local (Ubuntu in WSL). Cost: free. The script only reads data.

Files: [health-check-skeleton.sh](health-check-skeleton.sh). The reference solution is [here](../practice/solutions/health-check.sh). Try the skeleton first.

## Setup

```bash
mkdir -p ~/devops/health && cd ~/devops/health
# copy health-check-skeleton.sh from this repo folder, and name the copy health-check.sh
cp health-check-skeleton.sh health-check.sh
chmod +x health-check.sh
code health-check.sh
```

## Steps

1. Fill in each `TODO` in the skeleton, one function at a time. Run after each function:

   ```bash
   ./health-check.sh
   echo "exit code: $?"
   ```

2. Use these commands inside your functions:

   | Check | Command idea |
   |-------|--------------|
   | Disk | `df --output=pcent / \| tail -n 1 \| tr -dc '0-9'` |
   | Memory | `free \| awk '/Mem:/ {printf "%d", $3 / $2 * 100}'` |
   | Load and cores | `awk '{print $1}' /proc/loadavg` and `nproc` |
   | Failed services | `systemctl --failed --no-legend --plain \| wc -l` |
   | Top processes | `ps -eo pid,comm,%cpu,%mem --sort=-%cpu \| head -n 6` |

3. Test the **healthy** case:

   ```bash
   ./health-check.sh; echo "exit code: $?"
   ```

   Expected: lines starting with `OK` and the final line `RESULT healthy`, exit code 0.

4. Test the **failing** case by lowering the limits:

   ```bash
   DISK_LIMIT=1 MEM_LIMIT=1 ./health-check.sh; echo "exit code: $?"
   ```

   Expected: `WARN` lines and `RESULT 2 problem(s)` (or more), exit code 1.

5. Check the log file:

   ```bash
   tail -n 5 health.log
   ```

6. Schedule it with cron (use absolute paths, replace `youruser`):

   ```bash
   crontab -e
   ```

   ```
   */5 * * * * LOG_FILE=/home/youruser/devops/health/health.log /home/youruser/devops/health/health-check.sh >/dev/null 2>&1
   ```

   Wait for 5 minutes and confirm new lines in `health.log`.

## Verify

- Each check has its own function.
- Healthy run exits 0. Forced failure exits 1.
- `health.log` contains timestamped lines for each run, including from cron.
- `shellcheck health-check.sh` reports nothing.

## Stretch goals

- Add a `--quiet` flag that prints only warnings.
- Check that a port (for example 22) is listening and warn if not.
- Send a failure line to a file called `alerts.log`, and think about how a real system would send a Slack or email message.

## Cleanup

```bash
crontab -l | grep -v health-check | crontab -
rm -r ~/devops/health
```

Save a copy of `health-check.sh` first. It goes in your portfolio repo.

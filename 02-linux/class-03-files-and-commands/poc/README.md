# POC 03: Investigate an application log

**Goal:** Build a project folder, generate a sample log, and answer questions about it using only Linux commands.
**Time:** 30 min
**Track:** Local (Ubuntu in WSL). Cost: free.

## Steps

1. Create the folder structure:

   ```bash
   mkdir -p ~/devops/linux-poc/{logs,config,backup}
   cd ~/devops/linux-poc
   ls
   ```

2. Copy [generate-log.sh](generate-log.sh) into `~/devops/linux-poc/` and run it:

   ```bash
   bash generate-log.sh
   ls -l logs
   ```

   Expected: a file `logs/app.log` with about 200 lines.

3. Look at the log:

   ```bash
   head -n 5 logs/app.log
   tail -n 5 logs/app.log
   wc -l logs/app.log
   ```

4. Answer these using `grep`, `wc`, `sort`, `uniq`, and pipes:

   ```bash
   grep -c ERROR logs/app.log                       # how many errors?
   grep ERROR logs/app.log | head -n 3              # first three errors
   grep -v INFO logs/app.log | wc -l                # lines that are not INFO
   awk '{print $3}' logs/app.log | sort | uniq -c   # count per level
   grep ERROR logs/app.log | awk '{print $4}' | sort | uniq -c | sort -nr
   ```

   (Column 3 is the level, column 4 is the service name.)

5. Save the error lines to a file and make a backup:

   ```bash
   grep ERROR logs/app.log > logs/errors.log
   cp logs/app.log backup/app.log.bak
   ls -l logs backup
   ```

6. Follow a log live. In one terminal run `tail -f logs/app.log`. In a second terminal run:

   ```bash
   echo "$(date '+%F %T') ERROR payment manual test line" >> ~/devops/linux-poc/logs/app.log
   ```

   Expected: the new line appears in the first terminal. Press Ctrl+C to stop.

7. Find files and sizes:

   ```bash
   find ~/devops/linux-poc -type f -name "*.log"
   du -sh ~/devops/linux-poc/*
   df -h
   ```

## Expected output

- `errors.log` contains only ERROR lines.
- You can state how many lines are INFO, WARN, and ERROR, and which service has the most errors.

## Verify

```bash
grep -c ERROR logs/errors.log
grep -vc ERROR logs/errors.log
```

The first number should equal the number of error lines. The second should be 0.

## Cleanup

```bash
rm -r ~/devops/linux-poc
```

Check the path with `ls ~/devops/linux-poc` before running `rm -r`.

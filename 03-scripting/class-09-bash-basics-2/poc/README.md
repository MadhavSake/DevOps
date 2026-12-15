# POC 09: Service checker, backup with rotation, and a cron job

**Goal:** Use loops, functions, and arrays in two scripts, then schedule one with cron.
**Time:** 30 min
**Track:** Local (Ubuntu in WSL). Cost: free.

Files: [check-services.sh](check-services.sh) and [backup.sh](backup.sh).

## Setup

```bash
mkdir -p ~/devops/bash-poc2 && cd ~/devops/bash-poc2
# copy check-services.sh and backup.sh here
chmod +x check-services.sh backup.sh
```

## Part A: check several services in a loop

```bash
./check-services.sh ssh cron
echo "exit code: $?"
./check-services.sh ssh not-a-real-service
echo "exit code: $?"
```

Expected: `OK ssh`, `OK cron` and exit code 0 (if both run). With a bad name you see `DOWN not-a-real-service` and exit code 1.

If a service shows `DOWN` even though it should run, start it: `sudo systemctl start cron`.

## Part B: backup with rotation

1. Create sample data:

   ```bash
   mkdir -p data && echo "important" > data/notes.txt
   ```

2. Run the backup several times:

   ```bash
   for i in 1 2 3 4 5; do ./backup.sh data backups; sleep 1; done
   ls -l backups
   ```

   Expected: only the **3 newest** `.tar.gz` files remain, because the script deletes older ones.

3. Test that the backup contains your data:

   ```bash
   tar -tzf "$(ls -t backups/*.tar.gz | head -n 1)"
   ```

## Part C: schedule it with cron

1. Make sure cron runs:

   ```bash
   sudo systemctl enable --now cron
   systemctl is-active cron
   ```

2. Add a job that runs every minute (for testing only). Use absolute paths:

   ```bash
   crontab -e
   ```

   Add this line (replace `youruser`):

   ```
   * * * * * /home/youruser/devops/bash-poc2/backup.sh /home/youruser/devops/bash-poc2/data /home/youruser/devops/bash-poc2/backups >> /home/youruser/devops/bash-poc2/backup.log 2>&1
   ```

3. Wait two minutes, then check:

   ```bash
   crontab -l
   cat backup.log
   ls -l backups
   ```

4. **Remove the job** so it does not keep running:

   ```bash
   crontab -l | grep -v bash-poc2 | crontab -
   crontab -l
   ```

## Verify

- `check-services.sh` returns 1 when a service is down and 0 when all are up.
- The backup folder never holds more than 3 files.
- `backup.log` shows entries written by cron.

## Cleanup

```bash
crontab -l | grep -v bash-poc2 | crontab -
rm -r ~/devops/bash-poc2
```

If `crontab -l` printed nothing before you added the job, the last command leaves an empty crontab, which is fine.

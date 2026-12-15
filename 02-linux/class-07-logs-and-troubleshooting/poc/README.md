# POC 07: Break-and-fix a failing service

**Goal:** Diagnose a service that will not start, using `systemctl status` and `journalctl`, and fix two different faults.
**Time:** 30 min
**Track:** Local (Ubuntu in WSL with systemd on). Cost: free.

Files: [webapp.sh](webapp.sh) and [webapp.service](webapp.service).

## Setup

```bash
sudo mkdir -p /opt/webapp
sudo cp webapp.sh /opt/webapp/webapp.sh
sudo chmod 755 /opt/webapp/webapp.sh
sudo cp webapp.service /etc/systemd/system/webapp.service
sudo systemctl daemon-reload
```

## Fault 1: missing config

1. Start the service:

   ```bash
   sudo systemctl start webapp
   systemctl status webapp --no-pager
   ```

   Expected: `failed` with `status=1/FAILURE`.

2. Read the reason:

   ```bash
   journalctl -u webapp -n 10 --no-pager
   ```

   Expected: `ERROR config file /etc/webapp/app.conf not found`.

3. Fix it:

   ```bash
   sudo mkdir -p /etc/webapp
   echo "PORT=8080" | sudo tee /etc/webapp/app.conf
   sudo chmod 600 /etc/webapp/app.conf        # note: private on purpose
   ```

## Fault 2: wrong permissions

4. Start again:

   ```bash
   sudo systemctl start webapp
   systemctl status webapp --no-pager | head -n 8
   journalctl -u webapp -n 5 --no-pager
   ```

   Expected: failure again, with `ERROR cannot read /etc/webapp/app.conf (permission denied)`. The service runs as `nobody`, and the file is `600 root:root`.

5. Fix with the least access that works. Check who owns the file first:

   ```bash
   ls -l /etc/webapp/app.conf
   sudo chmod 644 /etc/webapp/app.conf
   sudo systemctl restart webapp
   ```

6. Verify:

   ```bash
   systemctl is-active webapp
   journalctl -u webapp -n 5 --no-pager
   ```

   Expected: `active` and `INFO webapp started on port 8080`.

## Practice the method

Write your answers in `troubleshooting-notes.md` using this template:

```
Symptom:
What I checked first:
Evidence (log line + time):
Hypothesis:
Change made (one thing):
Result:
Prevention:
```

Fill it in once for each fault.

## Find the logs of the whole system

```bash
journalctl -p err -b --no-pager | tail -n 10
sudo tail -n 5 /var/log/auth.log     # may not exist if the system only uses the journal
dmesg -T | tail -n 5
```

## Verify

- You found both faults using logs only, without guessing.
- You changed one thing at a time.
- The service is `active`.

## Cleanup

```bash
sudo systemctl stop webapp
sudo rm /etc/systemd/system/webapp.service
sudo rm -r /opt/webapp /etc/webapp
sudo systemctl daemon-reload
```

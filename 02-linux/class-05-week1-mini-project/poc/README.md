# POC 05: Server audit report

**Goal:** Produce `audit-report.txt` using Linux commands and redirection.
**Time:** 40 min
**Track:** Local (Ubuntu in WSL). Cost: free. This POC only reads data. The setup step creates a few test files in your own folder.

## Setup

```bash
mkdir -p ~/devops/audit-poc/{logs,keys}
cd ~/devops/audit-poc

# sample log: copy generate-log.sh from the class 03 POC folder of this repo into
# ~/devops/audit-poc, then run it
bash generate-log.sh

# a fake key with bad permissions, and a world-writable file for the audit to find
echo "not a real key" > keys/test.pem && chmod 644 keys/test.pem
echo "data" > logs/open.txt && chmod 666 logs/open.txt
```

The script is at `02-linux/class-03-files-and-commands/poc/generate-log.sh` in this repo.

## Steps

Create the report section by section. `>` starts the file, `>>` appends.

```bash
# 0. Title
echo "SERVER AUDIT - $(date '+%F %T')" > audit-report.txt

# 1. System info
{
  echo; echo "== 1. System info =="
  echo "$ cat /etc/os-release | head -n 2";  head -n 2 /etc/os-release
  echo "$ uname -r";   uname -r
  echo "$ hostname";   hostname
  echo "$ uptime -p";  uptime -p
} >> audit-report.txt

# 2. Disk
{
  echo; echo "== 2. Disk =="
  echo "$ df -h";  df -h
  echo "$ du -sh /var/* | sort -h | tail -n 5"
  du -sh /var/* 2>/dev/null | sort -h | tail -n 5
} >> audit-report.txt

# 3. Users
{
  echo; echo "== 3. Users =="
  echo "Accounts with a login shell:"
  grep -E "/bin/(bash|sh|zsh)$" /etc/passwd | cut -d: -f1
  echo "Members of the sudo group:"
  getent group sudo
} >> audit-report.txt

# 4. Permissions
{
  echo; echo "== 4. Permissions =="
  echo "World-writable files in the project folder:"
  find ~/devops/audit-poc -type f -perm -o+w
  echo "Key files with loose permissions (not 600 or 400):"
  find ~/devops/audit-poc -name "*.pem" ! -perm 600 ! -perm 400
} >> audit-report.txt

# 5. Logs
{
  echo; echo "== 5. Logs =="
  echo "ERROR lines: $(grep -c ERROR logs/app.log)"
  echo "Errors per service:"
  grep ERROR logs/app.log | awk '{print $4}' | sort | uniq -c | sort -nr
} >> audit-report.txt
```

Now open the report and write section 6 yourself:

```bash
code audit-report.txt
```

Add:

```
== 6. Findings and recommendations ==
- (finding 1, with the file path and the current mode)
- (recommendation, and how to verify it afterward)
```

## Expected output

- Sections 1 to 5 are filled from command output.
- Section 4 lists `logs/open.txt` and `keys/test.pem`.
- Section 6 has at least 3 findings written by you.

## Verify

```bash
grep -c "^==" audit-report.txt     # should print 6 after you add section 6
```

## Fix what you found (optional)

```bash
chmod 600 keys/test.pem
chmod 644 logs/open.txt
find ~/devops/audit-poc -type f -perm -o+w     # should print nothing
```

## Cleanup

```bash
rm -r ~/devops/audit-poc
```

Keep `audit-report.txt` first if you want it for your portfolio. Copy it somewhere safe before cleanup.

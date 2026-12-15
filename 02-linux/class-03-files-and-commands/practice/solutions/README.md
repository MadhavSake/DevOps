# Solutions: Class 03

```bash
# 1
pwd
ls -la

# 2
mkdir -p ~/practice/a/b/c

# 3
cp app.log app-copy.log
mv app-copy.log app-old.log
rm app-old.log

# 4
head -n 10 app.log
tail -n 10 app.log

# 5
grep -cE "WARN|ERROR" app.log

# 6
grep ERROR app.log | awk '{print $4}' | sort | uniq -c | sort -nr | head -n 1

# 7
du -sh /var/* 2>/dev/null | sort -h | tail -n 5

# 8
find /var/log -name "*.log" -mtime -1

# 9
grep ERROR app.log | cut -d' ' -f5- | sort | uniq -c | sort -nr | head -n 3
```

**10.** `> out.txt` captures only normal output (empty here). `2> err.txt` captures the "No such file or directory" error. Combined:

```bash
grep ERROR /var/log/nonexistent.log > all.txt 2>&1
```

**11.**
```bash
df -h                              # which filesystem is full
du -sh /* 2>/dev/null | sort -h    # biggest top-level folders
du -sh /var/* 2>/dev/null | sort -h
find / -xdev -type f -size +500M 2>/dev/null   # very large files
```

Then decide what is safe to remove or rotate (old logs, caches). Do not delete files you do not understand.

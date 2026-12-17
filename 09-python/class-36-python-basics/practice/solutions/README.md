# Solutions: Class 36

**1.**
```python
import sys
from datetime import date
print("Madhav", sys.version.split()[0], date.today())
```

**2.**
```python
servers = ["web-1", "web-2", "db-1", "cache-1", "web-3"]
print([s for s in servers if s.startswith("web")])
```

**3.**
```python
replicas = {"dev": 1, "staging": 2, "prod": 3}
for env, count in replicas.items():
    print(env, count)
```

**4.**
```python
def is_even(n):
    return n % 2 == 0
for n in range(1, 7):
    print(n, is_even(n))
```

**5.**
```python
def parse_cpu(text):
    return int(text.strip().rstrip("%"))
print(parse_cpu("85%"), parse_cpu(" 40 "))
```

**6.**
```python
with open("sample.log", encoding="utf-8") as f:
    lines = [l for l in f if l.strip()]
first = " ".join(lines[0].split()[:2])
last = " ".join(lines[-1].split()[:2])
print(first, last)
```

**7.**
```python
from collections import Counter
services = Counter(l.split()[3] for l in lines)
for name, count in sorted(services.items(), key=lambda kv: kv[1], reverse=True):
    print(name, count)
```

**8.**
```python
def error_rate(lines):
    errors = sum(1 for l in lines if l.split()[2] == "ERROR")
    return f"{100 * errors / len(lines):.1f}%"
```

**9.**
```python
from collections import defaultdict
by_service = defaultdict(set)
for l in lines:
    _d, _t, level, service, message = l.strip().split(" ", 4)
    if level == "ERROR":
        by_service[service].add(message)
```

**10.**
```python
def parse_line(line):
    if not line.strip():
        return None
    parts = line.strip().split(" ", 4)
    if len(parts) < 5:
        return None
    ...
```
Add blank lines and a short line to a test file and confirm the summary still works.

**11.** Removing items from a list while looping over it shifts the positions, so the loop skips the next item. Fix:
```python
items = [1, 2, 2, 3, 4]
kept = [n for n in items if n != 2]     # a new list
```

**12.**
```python
def top_n(counter, n):
    return sorted(counter.items(), key=lambda kv: kv[1], reverse=True)[:n]
```

**13.**
```python
import os, shutil, sys
usage = shutil.disk_usage("/")
used_pct = 100 * usage.used / usage.total
print("cores:", os.cpu_count(), "disk used: %.0f%%" % used_pct, "load:", os.getloadavg())
sys.exit(1 if used_pct > 80 else 0)
```
(`os.getloadavg` exists on Linux and macOS, not on Windows.)

# Class 36: Python Basics

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** [Class 08](../../03-scripting/class-08-bash-basics-1/README.md) (scripts, exit codes), Python 3.10 or newer

The class is small on purpose: only what you need to write useful ops scripts. Depth comes from the practice tasks and your own repo lessons.

## 1. Run Python

```bash
python3 hello.py            # run a file
python3                     # interactive shell (exit with Ctrl+D)
python3 -c 'print(2 + 2)'   # one line
```

A script starts with a shebang if you want to run it directly:

```python
#!/usr/bin/env python3
print("Hello, DevOps")
```

## 2. Variables and types

```python
name = "web-1"            # str
replicas = 3              # int
cpu = 0.75                # float
is_prod = False           # bool
nothing = None            # no value
```

Python is dynamically typed: the type belongs to the value. Use `type(x)` to check, and `int("5")` or `str(5)` to convert.

### f-strings

```python
print(f"{name} runs {replicas} replicas, cpu {cpu:.0%}")    # web-1 runs 3 replicas, cpu 75%
```

## 3. Strings

```python
line = "2027-01-15 10:00:01 ERROR payment timeout"
line.split()              # ['2027-01-15', '10:00:01', 'ERROR', 'payment', 'timeout']
line.split(" ", 4)        # at most 5 parts
"ERROR" in line           # True
line.startswith("2027")   # True
line.strip().lower()      # remove spaces at the ends, make lowercase
"a,b,c".split(",")        # ['a', 'b', 'c']
",".join(["a", "b"])      # 'a,b'
```

## 4. Lists, dictionaries, sets, tuples

```python
servers = ["web-1", "web-2", "db-1"]     # list: ordered, changeable
servers.append("cache-1")
servers[0]                                # 'web-1'
servers[-1]                               # last item
servers[1:3]                              # slice

server = {"name": "web-1", "port": 8080}  # dict: key to value
server["port"]                            # 8080
server.get("region", "unknown")           # a default when the key is missing
server["env"] = "prod"
for key, value in server.items():
    print(key, value)

envs = {"dev", "staging", "prod"}         # set: unique items
point = (10, 20)                          # tuple: fixed
```

## 5. Decisions and loops

```python
if cpu > 0.9:
    status = "CRITICAL"
elif cpu > 0.75:
    status = "WARNING"
else:
    status = "OK"

for s in servers:
    print(s)

for i, s in enumerate(servers, start=1):
    print(i, s)

count = 0
while count < 3:
    count += 1

squares = [n * n for n in range(5)]                   # list comprehension
prod_only = [s for s in servers if s.endswith("1")]
```

Indentation (4 spaces) is part of the syntax.

## 6. Functions

```python
def disk_status(used_percent, limit=80):
    """Return OK or WARN."""
    return "WARN" if used_percent >= limit else "OK"

disk_status(85)             # 'WARN'
disk_status(85, limit=90)   # 'OK'
```

## 7. Counting with a dictionary (a very common pattern)

```python
from collections import Counter

levels = Counter()
for line in lines:
    level = line.split()[2]
    levels[level] += 1
print(levels.most_common(3))
```

## 8. Python vs Bash

| | Bash | Python |
|---|------|--------|
| Best for | Running commands, pipes, small glue | Logic, data, APIs, SDKs, tests |
| Data structures | Weak (arrays) | Lists, dicts, sets, classes |
| Errors | Exit codes, `set -e` | Exceptions |
| Readability at 100+ lines | Falls | Holds up |

Use Bash for 10-line glue, Python for anything that parses data or calls an API.

## Real projects

- Parse logs and reports, and turn them into a summary or an alert
- Read and validate YAML and JSON configuration
- Call cloud APIs with boto3 (classes 38 and 39)
- Write small CLI tools for your team

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Mixing tabs and spaces | Use 4 spaces. Configure your editor |
| Changing a list while looping over it | Loop over a copy, or build a new list |
| `if x = 5:` | `==` compares, `=` assigns |
| Mutable default arguments (`def f(x=[])`) | Use `None` and create the list inside |
| Forgetting that `input` and file data are strings | Convert with `int()` |
| Wrong key on a dict | `.get(key, default)` |
| Running with the wrong Python | `python3 --version`, use a venv |

## Recap

- Variables, strings, lists, dicts, `if`, `for`, and functions cover most ops scripts.
- Use `Counter` and dicts to summarize data.
- Use Python when the script handles data or an API.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)

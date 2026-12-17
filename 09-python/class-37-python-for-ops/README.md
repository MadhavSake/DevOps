# Class 37: Python for Ops (Files, JSON/YAML, Errors, venv, CLIs)

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** [Class 36](../class-36-python-basics/README.md)

This class teaches the parts of Python that ops scripts use every day: reading and writing files, JSON and YAML, handling errors, installing packages safely, and building a command-line tool that returns proper exit codes.

## 1. Files and paths

```python
from pathlib import Path

path = Path("config") / "app.yaml"        # joins with the right separator
path.exists()                              # True or False
text = path.read_text(encoding="utf-8")    # read the whole file
path.write_text("hello\n", encoding="utf-8")

with open("sample.log", encoding="utf-8") as handle:   # line by line, closes automatically
    for line in handle:
        print(line.rstrip())

for file in Path(".").glob("*.py"):        # find files
    print(file.name, file.stat().st_size)
```

Use `pathlib` for paths and `with open(...)` for streams. Always pass `encoding="utf-8"`.

## 2. JSON and YAML

```python
import json
data = json.loads('{"name": "web", "ports": [80, 443]}')    # text to dict
text = json.dumps(data, indent=2)                           # dict to text
with open("out.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)

import yaml                                                  # pip install PyYAML
config = yaml.safe_load(open("app.yaml", encoding="utf-8")) # always safe_load
docs = list(yaml.safe_load_all(text))                       # several YAML documents
```

Never use `yaml.load` on files you do not control. `safe_load` blocks code execution.

## 3. Errors and exceptions

```python
try:
    data = json.loads(text)
except json.JSONDecodeError as error:
    print(f"Bad JSON at line {error.lineno}: {error.msg}", file=sys.stderr)
    sys.exit(2)
except FileNotFoundError:
    ...
else:
    print("parsed")
finally:
    print("always runs")
```

Rules:

- Catch **specific** exceptions. Avoid a bare `except:`.
- Print errors to **stderr**, and exit with a **non-zero code**.
- Raise your own errors with a clear message: `raise ValueError("port must be 1-65535")`.
- Log or re-raise, do not silently ignore.

## 4. Exit codes in Python

```python
import sys
sys.exit(0)    # success
sys.exit(1)    # failure
```

A common convention: `0` success, `1` the check failed, `2` bad usage or input.

## 5. Command-line tools with argparse

```python
import argparse

parser = argparse.ArgumentParser(description="Check websites")
parser.add_argument("urls", nargs="+", help="URLs to check")
parser.add_argument("--timeout", type=float, default=5.0)
parser.add_argument("--json", action="store_true", help="print JSON")
args = parser.parse_args()
```

`argparse` gives you `--help`, type checks, defaults, and usage errors for free.

## 6. HTTP calls

```python
import urllib.request

with urllib.request.urlopen("https://example.com", timeout=5) as response:
    print(response.status)
```

`urllib` is in the standard library. The `requests` package is friendlier (`pip install requests`):

```python
import requests
r = requests.get(url, timeout=5)
r.raise_for_status()
r.json()
```

Always set a **timeout**. Without one, a hung server can block your script forever.

## 7. Virtual environments and pip

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install PyYAML boto3
pip freeze > requirements.txt          # or write requirements by hand
pip install -r requirements.txt
deactivate
```

A venv keeps each project's packages separate. Commit `requirements.txt`, never `.venv`.

## 8. subprocess (run other programs)

```python
import subprocess

result = subprocess.run(["kubectl", "get", "pods", "-o", "json"], capture_output=True, text=True, check=False)
if result.returncode != 0:
    print(result.stderr, file=sys.stderr)
```

Pass the command as a **list**, not a shell string, to avoid injection problems. Avoid `shell=True` with untrusted input.

## 9. Logging

```python
import logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger(__name__)
log.info("checked %d sites", 3)
log.error("failed: %s", error)
```

Use `logging` instead of `print` in tools that run in CI or cron, so level and time are consistent.

## 10. Tests with unittest or pytest

Small functions are easy to test:

```python
import unittest
from config_check import validate

class TestValidate(unittest.TestCase):
    def test_missing_key(self):
        self.assertIn("port", " ".join(validate({"name": "web"})))
```

Run with `python3 -m unittest -v` (or `pytest`). Tests are what let you change scripts safely.

## Real projects

- Validate YAML (Kubernetes, Helm values, CI files) before it is applied
- Health checkers and report generators that run in cron or CI
- Glue between APIs: GitHub, Slack, AWS
- The same habits apply to Lambda functions and internal CLI tools

## Common mistakes

| Mistake | Fix |
|---------|-----|
| `yaml.load` on a file | `yaml.safe_load` |
| No timeout on HTTP calls | Set `timeout=` every time |
| Bare `except:` that hides errors | Catch specific exceptions and report them |
| Returning exit code 0 after a failure | `sys.exit(1)` |
| `subprocess.run(cmd, shell=True)` with user input | A list of arguments, no shell |
| Committing `.venv` or secrets | `.gitignore` them |
| Printing everything with `print` | Use `logging` for tools |
| Opening files without `with` | Use `with` so they always close |

## Recap

- `pathlib` and `with open` for files, `json` and `yaml.safe_load` for structured data.
- Catch specific exceptions, print to stderr, and exit non-zero.
- `argparse` for CLIs, `urllib` or `requests` with a timeout, `subprocess` with a list.
- A venv per project, `requirements.txt` in Git, and tests for the logic.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)

# Hints: Class 37

- **Task 1:** `yaml.load` can build arbitrary Python objects from a document, which allows code execution. `safe_load` only builds plain data.
- **Task 3:** `sys.exit(1)` raises `SystemExit(1)`. They behave the same.
- **Task 5:** `parser.add_argument("--min-replicas", type=int, default=1)`, then pass the value into `validate`.
- **Task 6:** `re.fullmatch(r"[a-z][a-z0-9-]{1,30}", name)`.
- **Task 7:** `with ThreadPoolExecutor(max_workers=8) as pool: results = list(pool.map(check, urls))`.
- **Task 9:** `json.loads(result.stdout)`. Check `returncode` first.
- **Task 10:** `yaml.YAMLError` has `problem_mark.line` for many parser errors.
- **Task 11:** `nc -l 9999` accepts a connection and never replies.
- **Task 12:** Use `yaml.safe_load_all`, filter `kind == "Deployment"`, and look in `spec.template.spec.containers`.
- **Task 13:** A folder `opscheck/` with `__init__.py` and `__main__.py` is enough for `python3 -m opscheck`.

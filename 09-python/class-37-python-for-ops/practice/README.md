# Practice: Class 37

## 🟢 Easy

1. Why is `yaml.safe_load` used instead of `yaml.load`?
2. Write code that reads `sites.json` and prints the number of URLs.
3. What is the difference between `sys.exit(1)` and `raise SystemExit`?
4. Why should HTTP calls have a timeout?

## 🟡 Medium

5. Add a `--min-replicas` option to `config_check.py` using `argparse`, with a default of 1, and use it in the prod rule.
6. Add a rule to `config_check.py`: `name` must match `^[a-z][a-z0-9-]{1,30}$`. Add tests for good and bad names.
7. Make `site_check.py` check in parallel with `concurrent.futures.ThreadPoolExecutor` and compare the time with the sequential version.
8. Add `--expect` to `site_check.py` so a different status (for example 301 for a redirect) counts as OK.
9. Use `subprocess.run` to call `kubectl get nodes -o json` (or `docker ps --format json`), parse the output, and print a summary.

## 🔴 Hard

10. Break-and-fix: a YAML file has an indentation error. `yaml.safe_load` raises an error with a line number. Show it, print a friendly message with the line, and exit with code 1.
11. Break-and-fix: `site_check.py` hangs on a server that accepts the connection but never answers. Reproduce it with `nc -l 9999` (and `http://localhost:9999`) and show that the timeout saves you.
12. Write a script that checks that every Kubernetes Deployment YAML in a folder sets `resources.requests` and `resources.limits` for each container, and prints the files that do not. Exit 1 if any fails. (This is a real CI check.)
13. Package the checker as a tool: add a `pyproject.toml` or a `__main__.py` so you can run `python3 -m opscheck`, and write a short README with usage and exit codes.

## Self-check

- Every script returns a meaningful exit code.
- I validate input and handle errors without hiding them.
- My functions have tests.

Solutions: [solutions/README.md](solutions/README.md)

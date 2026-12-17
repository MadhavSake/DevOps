# POC 37: A config validator and a site checker

**Goal:** Run two small CLI tools, read their exit codes, and run their tests.
**Time:** 30 min
**Track:** Local only. Cost: free. `site_check.py` needs internet access.

Files: [config_check.py](config_check.py), [site_check.py](site_check.py), [test_config_check.py](test_config_check.py), and sample data ([app-config.yaml](app-config.yaml), [bad-config.yaml](bad-config.yaml), [sites.json](sites.json)).

## Part A: set up a venv

```bash
cd 09-python
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cd class-37-python-for-ops/poc
```

On Windows PowerShell use `.venv\Scripts\Activate.ps1`.

## Part B: validate configs

```bash
python3 config_check.py app-config.yaml; echo "exit code: $?"
python3 config_check.py bad-config.yaml; echo "exit code: $?"
python3 config_check.py app-config.yaml bad-config.yaml; echo "exit code: $?"
python3 config_check.py missing.yaml; echo "exit code: $?"
python3 config_check.py; echo "exit code: $?"
```

Expected: `OK` and 0, then `FAIL` with three problems and 1, then 1 for the mixed run, then 2 for a missing file and 2 for no arguments.

Read the problems for `bad-config.yaml`. Fix the file until it passes. Then try your own mistakes: a tab in the YAML, `replicas: ten`, `env: qa`.

## Part C: run the tests

```bash
python3 -m unittest -v
```

Expected: 9 tests pass. Add a test of your own (for example `replicas=0`), see it pass, then break `validate` on purpose and see the test fail.

## Part D: check sites

```bash
python3 site_check.py https://example.com; echo "exit code: $?"
python3 site_check.py --file sites.json; echo "exit code: $?"
python3 site_check.py --file sites.json --json | head -n 20
python3 site_check.py https://example.invalid --timeout 3; echo "exit code: $?"
python3 site_check.py --help
```

Expected: `UP` for the first, `DOWN` with `HTTP 404` for the missing page (exit 1), and a DNS or connection error for `example.invalid`.

## Part E: use them like CI would

```bash
python3 config_check.py app-config.yaml && echo "deploy allowed" || echo "deploy blocked"
python3 config_check.py bad-config.yaml  && echo "deploy allowed" || echo "deploy blocked"
```

This is how a pipeline step blocks a bad config: a non-zero exit code fails the job.

## Part F: validate real YAML

Run the config checker idea on Kubernetes files. Write `k8s_check.py` (copy `config_check.py`) that loads every YAML file under `07-kubernetes/**/poc` with `yaml.safe_load_all`, and prints a table of `file, kind, name`. Skip Helm template files (they are not plain YAML).

## Verify

- Exit codes were 0, 1, and 2 as described.
- All 9 tests pass, and your added test also passes.
- You can explain why `safe_load`, timeouts, and exit codes matter.

## Cleanup

```bash
deactivate
```

Keep the venv for the next classes. It is ignored by Git.

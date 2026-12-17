# Interview questions: Class 37 (Python for ops)

## 🟢 Basic

<details>
<summary>1. How do you read a YAML or JSON file in Python?</summary>

`json.load(file)` for JSON, and `yaml.safe_load(file)` (PyYAML) for YAML. Use `with open(...)` and handle parse errors.
</details>

<details>
<summary>2. How do you handle errors in a script?</summary>

Catch specific exceptions, report them clearly on stderr, and exit with a non-zero code. Do not use a bare `except` that hides the problem.
</details>

<details>
<summary>3. What is a virtual environment and why use one?</summary>

An isolated Python environment per project, created with `python3 -m venv`, so package versions of different projects do not conflict. Record dependencies in `requirements.txt`.
</details>

<details>
<summary>4. How do you build a command-line tool?</summary>

Use `argparse` for arguments, options, and help text, return exit codes, read configuration from arguments or environment variables, and avoid prompts so it works in CI.
</details>

## 🟡 Practical

<details>
<summary>5. How do you call another program from Python?</summary>

`subprocess.run([...], capture_output=True, text=True, check=False)` with the command as a list, then check `returncode` and read `stdout` and `stderr`. Avoid `shell=True` with untrusted input.
</details>

<details>
<summary>6. How do you make HTTP calls safely?</summary>

Always set a timeout, check the status (`raise_for_status`), handle connection errors, and retry with backoff where it makes sense. Do not log secrets or tokens.
</details>

<details>
<summary>7. How do you test a small script?</summary>

Put the logic in functions that take inputs and return outputs, and test them with `unittest` or `pytest`. Use mocks (or moto for AWS) for external services. Keep a small `main` that parses arguments and calls the functions.
</details>

## 🔴 Scenario

<details>
<summary>8. A CI job needs to fail when a Kubernetes manifest has no resource limits. How do you build it?</summary>

Write a Python script that loads all YAML files with `yaml.safe_load_all`, checks the containers of each Deployment, prints the offending files, and exits 1 if any fail. Run it in the pipeline and add tests for the rule. (Or use an existing policy tool such as kubeconform, Kyverno, or Conftest.)

**Interviewer looks for:** a testable rule and the exit code.
</details>

<details>
<summary>9. Your script works on your laptop but fails in the pipeline. What do you check?</summary>

Python version, installed packages (a missing `requirements.txt` entry), environment variables, paths and the working directory, file permissions, network access and proxies, and timezone or encoding differences. Run it in a clean container to reproduce.

**Interviewer looks for:** reproducibility and pinning.
</details>

<details>
<summary>10. How do you avoid putting secrets in a Python script?</summary>

Read them from environment variables or a secrets manager (AWS Secrets Manager) at runtime, use IAM roles for AWS access instead of keys, keep `.env` files out of Git, and make sure logs never print secrets.

**Interviewer looks for:** roles over keys and no secrets in code.
</details>

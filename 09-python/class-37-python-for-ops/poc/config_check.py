#!/usr/bin/env python3
"""Validate an application config file (YAML or JSON).

Usage: python3 config_check.py FILE [FILE ...]

Rules: name (non-empty text), port (1-65535), replicas (1-20), env (dev, staging, or prod),
and when env is prod then replicas must be at least 2.

Exit codes: 0 all files valid, 1 at least one file invalid, 2 usage or read error.
"""
import json
import sys
from pathlib import Path

import yaml

VALID_ENVS = {"dev", "staging", "prod"}


def validate(config):
    """Return a list of problems. An empty list means the config is valid."""
    problems = []
    if not isinstance(config, dict):
        return ["the file must contain a mapping (key: value)"]

    name = config.get("name")
    if not isinstance(name, str) or not name.strip():
        problems.append("name must be a non-empty string")

    port = config.get("port")
    if not isinstance(port, int) or isinstance(port, bool) or not 1 <= port <= 65535:
        problems.append("port must be an integer from 1 to 65535")

    replicas = config.get("replicas")
    if not isinstance(replicas, int) or isinstance(replicas, bool) or not 1 <= replicas <= 20:
        problems.append("replicas must be an integer from 1 to 20")

    env = config.get("env")
    if env not in VALID_ENVS:
        problems.append(f"env must be one of {sorted(VALID_ENVS)}")
    elif env == "prod" and isinstance(replicas, int) and replicas < 2:
        problems.append("prod needs at least 2 replicas")

    return problems


def load(path):
    """Load a YAML or JSON file into Python data."""
    text = Path(path).read_text(encoding="utf-8")
    if str(path).lower().endswith(".json"):
        return json.loads(text)
    return yaml.safe_load(text)


def main(argv):
    if not argv:
        print("Usage: config_check.py FILE [FILE ...]", file=sys.stderr)
        return 2

    failed = 0
    for path in argv:
        try:
            config = load(path)
        except FileNotFoundError:
            print(f"{path}: file not found", file=sys.stderr)
            return 2
        except (yaml.YAMLError, json.JSONDecodeError) as error:
            print(f"{path}: cannot parse: {error}", file=sys.stderr)
            failed += 1
            continue

        problems = validate(config)
        if problems:
            failed += 1
            print(f"FAIL {path}")
            for problem in problems:
                print(f"  - {problem}")
        else:
            print(f"OK   {path}")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

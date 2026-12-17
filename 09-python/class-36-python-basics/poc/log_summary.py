#!/usr/bin/env python3
"""Summarize an application log.

Usage: python3 log_summary.py [logfile] [--max-errors N]

Prints the number of lines per level, the services with the most errors, and the most common
error messages. Exits with 1 when the number of ERROR lines is above --max-errors.
"""
import sys
from collections import Counter


def parse_line(line):
    """Return a dict for 'DATE TIME LEVEL SERVICE message', or None for a bad line."""
    parts = line.strip().split(" ", 4)
    if len(parts) < 5:
        return None
    _date, _time, level, service, message = parts
    return {"level": level, "service": service, "message": message}


def summarize(lines):
    """Return (levels, errors_by_service, error_messages) as Counters."""
    levels = Counter()
    errors_by_service = Counter()
    error_messages = Counter()
    for line in lines:
        record = parse_line(line)
        if record is None:
            continue
        levels[record["level"]] += 1
        if record["level"] == "ERROR":
            errors_by_service[record["service"]] += 1
            error_messages[record["message"]] += 1
    return levels, errors_by_service, error_messages


def main(argv):
    path = "sample.log"
    max_errors = None
    args = list(argv)
    while args:
        arg = args.pop(0)
        if arg == "--max-errors":
            max_errors = int(args.pop(0))
        else:
            path = arg

    with open(path, encoding="utf-8") as handle:
        levels, by_service, messages = summarize(handle)

    print(f"File: {path}")
    print("Lines per level:")
    for level, count in levels.most_common():
        print(f"  {level:<6} {count}")
    print("Errors per service:")
    for service, count in by_service.most_common():
        print(f"  {service:<8} {count}")
    print("Top error messages:")
    for message, count in messages.most_common(3):
        print(f"  {count}x {message}")

    errors = levels.get("ERROR", 0)
    if max_errors is not None and errors > max_errors:
        print(f"FAIL: {errors} errors is above the limit of {max_errors}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

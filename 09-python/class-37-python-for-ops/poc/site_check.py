#!/usr/bin/env python3
"""Check that websites answer with HTTP 200.

Usage:
  python3 site_check.py https://example.com https://github.com
  python3 site_check.py --file sites.json --json

Exit codes: 0 all sites are up, 1 at least one is down, 2 usage error.
"""
import argparse
import json
import logging
import sys
import time
import urllib.error
import urllib.request

log = logging.getLogger("site_check")


def check(url, timeout):
    """Return a dict with the result for one URL. It never raises for network problems."""
    started = time.monotonic()
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            status = response.status
        error = None
    except urllib.error.HTTPError as exc:
        status, error = exc.code, f"HTTP {exc.code}"
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        status, error = None, str(getattr(exc, "reason", exc))
    elapsed = round(time.monotonic() - started, 3)
    return {"url": url, "status": status, "ok": status == 200, "seconds": elapsed, "error": error}


def load_urls(path):
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, list) or not all(isinstance(item, str) for item in data):
        raise ValueError("the file must contain a JSON list of URL strings")
    return data


def parse_args(argv):
    parser = argparse.ArgumentParser(description="Check that websites return HTTP 200")
    parser.add_argument("urls", nargs="*", help="URLs to check")
    parser.add_argument("--file", help="a JSON file with a list of URLs")
    parser.add_argument("--timeout", type=float, default=5.0, help="seconds per request (default 5)")
    parser.add_argument("--json", action="store_true", dest="as_json", help="print the result as JSON")
    return parser.parse_args(argv)


def main(argv):
    args = parse_args(argv)
    urls = list(args.urls)
    if args.file:
        try:
            urls += load_urls(args.file)
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            print(f"cannot read {args.file}: {exc}", file=sys.stderr)
            return 2
    if not urls:
        print("give at least one URL or --file", file=sys.stderr)
        return 2

    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    results = []
    for url in urls:
        result = check(url, args.timeout)
        results.append(result)
        log.info("%s -> %s in %ss", url, result["status"] or result["error"], result["seconds"])

    if args.as_json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            mark = "UP  " if r["ok"] else "DOWN"
            detail = r["status"] if r["status"] else r["error"]
            print(f"{mark} {r['url']} ({detail}, {r['seconds']}s)")

    return 0 if all(r["ok"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

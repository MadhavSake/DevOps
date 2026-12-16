#!/usr/bin/env bash
# Usage: ./check-site.sh <https-url>
# Checks DNS, TCP 443, TLS certificate expiry, and the HTTP status code.
# Exit codes: 0 = all good, 1 = a check failed, 2 = usage error
set -euo pipefail

url="${1:-}"
if [ -z "$url" ]; then
  echo "Usage: $0 <https-url>" >&2
  exit 2
fi

host="${url#*://}"
host="${host%%/*}"
host="${host%%:*}"
failed=0

ok()   { echo "OK   $*"; }
fail() { echo "FAIL $*"; failed=$((failed + 1)); }

# 1. DNS
ip=$(getent hosts "$host" | awk '{print $1; exit}' || true)
if [ -n "$ip" ]; then ok "dns $host -> $ip"; else fail "dns could not resolve $host"; fi

# 2. TCP port 443
if timeout 5 bash -c ">/dev/tcp/$host/443" 2>/dev/null; then
  ok "tcp $host:443 is open"
else
  fail "tcp $host:443 is not reachable"
fi

# 3. TLS certificate expiry (warn below 14 days)
end=$(echo | timeout 8 openssl s_client -connect "$host:443" -servername "$host" 2>/dev/null \
      | openssl x509 -noout -enddate 2>/dev/null | cut -d= -f2 || true)
if [ -n "$end" ]; then
  days=$(( ( $(date -d "$end" +%s) - $(date +%s) ) / 86400 ))
  if [ "$days" -ge 14 ]; then ok "tls certificate valid for $days more days"; else fail "tls certificate expires in $days days"; fi
else
  fail "tls could not read the certificate"
fi

# 4. HTTP status
code=$(curl -s -o /dev/null -w '%{http_code}' --max-time 10 "$url" || true)
if [ "$code" = "200" ]; then ok "http status $code"; else fail "http status ${code:-none}"; fi

if [ "$failed" -gt 0 ]; then
  echo "$failed check(s) failed" >&2
  exit 1
fi
echo "All checks passed for $url"

# Hints: Class 12

- **Task 2:** `-s -o /dev/null -w "%{http_code}\n"`.
- **Task 5:** The trace goes root servers, then `.com` servers, then the authoritative name servers for the domain.
- **Task 6:** `curl -v https://example.com 2>&1 | grep -E "TLS|subject|^>|^<"`.
- **Task 8:** Compare `$(curl -s -o /dev/null -w "%{http_code}" URL)` with `200`.
- **Task 9:** One IP can serve many sites, and the `Host` header picks the site.
- **Task 10:** `openssl x509 -noout -enddate` prints `notAfter=...`. Convert with `date -d "..." +%s`.
- **Task 11:** Think TTL and resolver caching.
- **Task 12:** Backend not ready (readiness), app crashed or restarting, wrong target port.

# Solutions: Class 12

**1.** `dig +short github.com A` and `dig +short gmail.com MX`.

**2.** `curl -s -o /dev/null -w "%{http_code}\n" https://example.com`

**3.** Created 201, not found 404, forbidden 403, rate limited 429, bad gateway 502.

**4.** `+short` prints only the answer values, without headers and sections.

**5.** The trace starts at a root server, which refers to the `.com` servers, which refer to the authoritative name servers of the domain, which return the A record.

**6.** In the verbose output: lines like `TLSv1.3` and `subject: CN=...` appear in the handshake part, the request starts with `> GET / HTTP/...`, and the response starts with `< HTTP/... 200`.

**7.** The response echoes the JSON in the `data` and `json` fields.

**8.**
```bash
[ "$(curl -s -o /dev/null -w '%{http_code}' --max-time 5 https://example.com)" = "200" ] && echo UP || echo DOWN
```

**9.** One IP address often serves many sites. The server or load balancer chooses the site from the `Host` header. Sending the wrong `Host` returns another site or a default 404.

**10.**
```bash
#!/usr/bin/env bash
set -euo pipefail
host="${1:?usage: $0 <host>}"
end=$(echo | openssl s_client -connect "$host:443" -servername "$host" 2>/dev/null \
      | openssl x509 -noout -enddate | cut -d= -f2)
days=$(( ( $(date -d "$end" +%s) - $(date +%s) ) / 86400 ))
echo "$host certificate expires in $days days ($end)"
[ "$days" -ge 14 ] || exit 1
```

**11.** Resolvers cache the old answer until the TTL expires. Before the change, lower the TTL (for example to 60 seconds) a day ahead, wait for the old TTL to pass, then change the record, and raise the TTL again afterward.

**12.** (1) New pods are not ready or the readiness probe fails: `kubectl get pods`, `kubectl describe pod`. (2) The app crashed or restarts: logs and `--previous` logs. (3) The load balancer targets the wrong port: target group health and service port settings.

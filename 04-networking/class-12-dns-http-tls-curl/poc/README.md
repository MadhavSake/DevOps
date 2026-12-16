# POC 12: Debug a website from DNS to HTTP

**Goal:** Walk the "site is down" ladder on a real site and on a local service, and reproduce a TLS error.
**Time:** 30 min
**Track:** Local (Ubuntu in WSL). Needs internet access. Cost: free.

Install the tools if missing:

```bash
sudo apt install -y dnsutils curl openssl netcat-openbsd
```

## Part A: DNS

```bash
dig +short example.com
dig example.com A +noall +answer
dig example.com MX +short
dig @1.1.1.1 +short example.com
dig +short www.github.com CNAME
```

Write down the TTL from `dig example.com +noall +answer` (second column). Run it again after a few seconds and watch the TTL count down. That is the resolver cache at work.

## Part B: HTTP with curl

```bash
curl -I https://example.com
curl -s -o /dev/null -w "status=%{http_code} time=%{time_total}s\n" https://example.com
curl -sIL http://github.com | grep -iE "^(HTTP|location)"
curl -s -o /dev/null -w "%{http_code}\n" https://example.com/does-not-exist
```

Expected: `200`, a redirect chain from `http` to `https` for GitHub, and `404` for the missing page.

## Part C: a local service, with a header and a body

```bash
mkdir -p ~/devops/http-poc && cd ~/devops/http-poc
echo '{"status":"ok"}' > health.json
python3 -m http.server 8080 &
curl -s http://127.0.0.1:8080/health.json
curl -sv http://127.0.0.1:8080/health.json 2>&1 | grep -E "^(>|<)"
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8080/missing
```

Expected: JSON, the request and response headers, and `404`.

## Part D: `/etc/hosts` and `--resolve`

1. Point a made-up name at your local server, without touching DNS:

   ```bash
   curl -s --resolve myapp.local:8080:127.0.0.1 http://myapp.local:8080/health.json
   ```

2. Do the same with `/etc/hosts` (a machine-wide override):

   ```bash
   echo "127.0.0.1 myapp.local" | sudo tee -a /etc/hosts
   curl -s http://myapp.local:8080/health.json
   ```

3. Remove the entry again:

   ```bash
   sudo sed -i '/myapp.local/d' /etc/hosts
   grep myapp /etc/hosts || echo "removed"
   ```

## Part E: TLS

1. Read a real certificate:

   ```bash
   openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null \
     | openssl x509 -noout -subject -issuer -dates
   ```

2. Reproduce certificate errors on purpose. badssl.com hosts deliberately broken test sites:

   ```bash
   curl -sS https://expired.badssl.com/ -o /dev/null
   curl -sS https://wrong.host.badssl.com/ -o /dev/null
   curl -sS https://self-signed.badssl.com/ -o /dev/null
   ```

   Expected: three different errors (expired, hostname mismatch, untrusted issuer). Read each message.

3. See the same site work when verification is skipped, and say why that is dangerous:

   ```bash
   curl -sk https://expired.badssl.com/ -o /dev/null -w "%{http_code}\n"
   ```

## Part F: write the "site is down" checklist

Create `site-down-checklist.md` with the five steps from the class notes and one command for each. Test it on `https://example.com`.

## Verify

- You can name the record type and TTL for `example.com`.
- You got `200`, a redirect, and `404` from curl and explained each.
- You reproduced three certificate errors and know the cause of each.
- `/etc/hosts` is clean.

## Cleanup

```bash
pkill -f "http.server 8080" 2>/dev/null
sudo sed -i '/myapp.local/d' /etc/hosts
rm -r ~/devops/http-poc
```

If you are offline, do Parts C and D only. They need no internet.

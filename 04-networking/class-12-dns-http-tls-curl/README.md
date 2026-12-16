# Class 12: DNS, HTTP, TLS, and curl

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** [Class 11](../class-11-tcpip-ports-firewall/README.md)

When a website "does not work", it is usually DNS, a certificate, or an HTTP error. This class teaches you to read each one and test it with `dig`, `curl`, and `openssl`.

## 1. DNS: names to addresses

DNS turns `example.com` into an IP address.

```
Your machine -> resolver (ISP, 1.1.1.1, VPC DNS) -> root -> .com servers -> example.com's name server
                                                    <------------------- IP address -------------
```

| Record | Meaning | Example |
|--------|---------|---------|
| A | Name to IPv4 address | `example.com -> 93.184.216.34` |
| AAAA | Name to IPv6 address | |
| CNAME | Alias to another name | `www -> example.com` |
| MX | Mail servers | |
| TXT | Free text (verification, SPF) | |
| NS | Which servers are authoritative | |

- **TTL** (time to live): how long a resolver may cache an answer. A change can take up to the old TTL to appear.
- `/etc/hosts` overrides DNS on one machine. `/etc/resolv.conf` lists the resolver.

```bash
dig example.com                 # full answer
dig +short example.com          # only the IP
dig example.com MX              # a record type
dig @1.1.1.1 example.com        # ask a specific resolver
dig +trace example.com          # follow the delegation from the root
```

## 2. HTTP

A request and a response:

```
GET /index.html HTTP/1.1
Host: example.com
Accept: text/html

HTTP/1.1 200 OK
Content-Type: text/html
Content-Length: 1256
```

| Method | Use |
|--------|-----|
| GET | Read |
| POST | Create or send data |
| PUT / PATCH | Replace or update |
| DELETE | Remove |

| Status | Meaning | Think |
|--------|---------|-------|
| 200 / 201 | OK / Created | Works |
| 301 / 302 | Redirect | Follow the `Location` header |
| 400 | Bad request | Your request is wrong |
| 401 / 403 | Not authenticated / Not allowed | Credentials or permissions |
| 404 | Not found | Wrong path |
| 429 | Too many requests | Rate limit |
| 500 | Server error | The app failed |
| 502 | Bad gateway | A proxy got a bad answer from the app |
| 503 | Unavailable | No healthy backend, or overloaded |
| 504 | Gateway timeout | The app was too slow |

Useful headers: `Host`, `Content-Type`, `Authorization`, `User-Agent`, `Location`, `Cache-Control`.

## 3. TLS and HTTPS

HTTPS is HTTP over **TLS**: encryption plus proof of identity.

1. The client connects and says which name it wants (**SNI**).
2. The server sends its **certificate**, signed by a **certificate authority (CA)**.
3. The client checks the signature chain, the **hostname**, and the **expiry date**.
4. Both sides agree on keys and encrypt the traffic.

| Error | Likely cause |
|-------|--------------|
| `certificate has expired` | The certificate was not renewed |
| `hostname mismatch` | The certificate is for a different name |
| `unable to get local issuer certificate` | Missing intermediate or untrusted CA |
| `handshake failure` | TLS version or cipher mismatch |

```bash
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null \
  | openssl x509 -noout -subject -issuer -dates
```

## 4. curl

| Option | Use |
|--------|-----|
| `curl URL` | GET and print the body |
| `-I` | Headers only (HEAD request) |
| `-v` | Verbose: DNS, TLS, request, response |
| `-s` / `-S` | Silent / show errors when silent |
| `-L` | Follow redirects |
| `-o file` | Save to a file |
| `-X POST -H "Header: v" -d '{"a":1}'` | Method, header, body |
| `-w "%{http_code}\n" -o /dev/null` | Print only the status code |
| `--max-time 5` | Give up after 5 seconds |
| `--resolve name:443:IP` | Test a name against a specific IP |
| `-k` | Skip certificate checks. Only for testing, never in production |

## 5. Putting it together: "the site is down"

1. **DNS:** `dig +short name`. Is the IP what you expect?
2. **Port:** `nc -zv name 443`. Does TCP connect?
3. **TLS:** `curl -vI https://name`. Does the handshake succeed? Is the certificate valid?
4. **HTTP:** What status code comes back?
5. **App:** Read the application logs for that request time.

## Real projects

- DNS records for a new service (Route 53 in Week 7)
- Certificate expiry alerts and automated renewal
- Health checks that call an HTTP endpoint and check the status code
- Reading 502, 503, and 504 from a load balancer or Ingress

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Using `-k` to "fix" a certificate error | Fix the certificate or the trust chain |
| DNS change "does not work" | Wait for the TTL, test with `dig @resolver` |
| Testing a name that points to a CDN with the wrong `Host` header | Use `--resolve` or set `Host` correctly |
| Treating 502, 503, and 504 as the same | 502 bad reply, 503 unavailable, 504 timeout |
| Editing `/etc/hosts` and forgetting it | Remove test entries after use |

## Recap

- DNS maps names to IPs, and TTL controls caching. `dig` shows the truth.
- HTTP status codes tell you which side is at fault.
- TLS checks identity and expiry. `openssl s_client` and `curl -v` show it.
- Debug in order: DNS, port, TLS, HTTP, application.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)

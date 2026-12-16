# Practice: Class 12

## 🟢 Easy

1. Find the A record of `github.com` and the MX record of `gmail.com`.
2. Use curl to print only the HTTP status code of `https://example.com`.
3. Name the status code for: created, not found, forbidden, rate limited, bad gateway.
4. What does `dig +short` do compared with plain `dig`?

## 🟡 Medium

5. Use `dig +trace example.com` and describe, in your own words, each server your query visited.
6. Use `curl -v` on an HTTPS site. Find in the output: the TLS version, the certificate subject, the request line, and the response status.
7. Send a POST with a JSON body to `https://postman-echo.com/post` (or any echo service) and show the body in the answer:

   ```bash
   curl -s -X POST https://postman-echo.com/post -H "Content-Type: application/json" -d '{"name":"devops"}'
   ```

8. Write a one-line check that prints `UP` if a URL returns 200 and `DOWN` otherwise.

## 🔴 Hard

9. Break-and-fix: change the `Host` header with `curl -H "Host: other.example" http://127.0.0.1:8080/` and explain when this matters (virtual hosts, load balancers).
10. Write `cert-expiry.sh <host>` that prints the number of days until the certificate expires, using `openssl` and `date`. Exit 1 if fewer than 14 days remain.
11. Scenario: DNS for `app.example.com` was changed an hour ago. Some users still reach the old server. Explain why and what you would have done before the change.
12. Scenario: Users see 502 from the load balancer after a deployment. List three causes and the command or log you would check for each.

## Self-check

- I can debug in the order DNS, port, TLS, HTTP, application.
- I know why `-k` is a bad fix.
- I can read a status code and say which side is likely at fault.

Solutions: [solutions/README.md](solutions/README.md)

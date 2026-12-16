# Interview questions: Class 12 (DNS, HTTP, TLS, curl)

## 🟢 Basic

<details>
<summary>1. What happens when you type a URL in the browser?</summary>

The browser resolves the name through DNS, opens a TCP connection to the IP and port 443, completes a TLS handshake (certificate check), sends an HTTP request, receives the response, and renders it.

**Interviewer looks for:** the order DNS, TCP, TLS, HTTP.
</details>

<details>
<summary>2. What are A, CNAME, MX, and TXT records?</summary>

A maps a name to an IPv4 address. CNAME makes a name an alias of another name. MX lists mail servers. TXT holds free text, such as domain verification and email policy.
</details>

<details>
<summary>3. What do the status code classes mean?</summary>

2xx success, 3xx redirect, 4xx client error, 5xx server error.
</details>

<details>
<summary>4. What is TTL in DNS?</summary>

How long a resolver may cache a record. A change is visible everywhere only after the old TTL expires.
</details>

## 🟡 Practical

<details>
<summary>5. What is the difference between 502, 503, and 504?</summary>

502: the proxy or load balancer got an invalid response from the backend. 503: no healthy backend is available, or the service is overloaded. 504: the backend did not answer in time.
</details>

<details>
<summary>6. How do you check a certificate's expiry from the command line?</summary>

`echo | openssl s_client -connect host:443 -servername host 2>/dev/null | openssl x509 -noout -dates`.
</details>

<details>
<summary>7. How do you test a service on a specific IP, with the right host name?</summary>

`curl --resolve app.example.com:443:10.0.1.5 https://app.example.com/`, or send a `Host` header with `-H` for plain HTTP.
</details>

## 🔴 Scenario

<details>
<summary>8. A website is down. How do you find out where the problem is?</summary>

Test in order. DNS: `dig +short name`. Port: `nc -zv name 443`. TLS: `curl -vI https://name` for the handshake and certificate. HTTP: the status code. Application: the logs for that request. Each step tells you which layer is broken.

**Interviewer looks for:** a systematic path, not guessing.
</details>

<details>
<summary>9. Users get a certificate error after a weekend. What happened and what do you do?</summary>

Most likely the certificate expired or the renewal job failed. Check the dates with `openssl s_client`, renew or replace the certificate, and reload the server or load balancer. Prevent a repeat with automated renewal (for example ACM or Let's Encrypt) and an expiry alert, say 30 days ahead.

**Interviewer looks for:** monitoring expiry, not only fixing it.
</details>

<details>
<summary>10. You changed a DNS record, but some users still see the old site. Why?</summary>

Resolvers and clients cache the old record until its TTL expires. Plan changes by lowering the TTL ahead of time, wait for the old TTL to pass, then switch, and raise the TTL afterward. Keep the old server running during the transition.

**Interviewer looks for:** knowledge of TTL and a safe change plan.
</details>

# Practice: Class 11

## 🟢 Easy

1. Find your default gateway with `ip route`. Write its address.
2. List all listening TCP ports on your machine and name the program for each.
3. Which well-known ports do SSH, HTTPS, DNS, and PostgreSQL use?
4. How many addresses are in `/30`, `/26`, `/20`? (Use 2^(32 - prefix).)

## 🟡 Medium

5. Split `10.0.0.0/16` into four equal subnets. Write the four CIDRs and the first and last address of each. Check with Python's `ipaddress` module.
6. Start two web servers on ports 8081 and 8082. Use `ss` to prove both listen. Then try to start a third on 8081 and read the error.
7. Use `nc -zv` to scan ports 8080 to 8085 on localhost (`nc -zv 127.0.0.1 8080-8085`). Explain which are open.
8. Draw (on paper) the TCP handshake with the flags SYN, SYN-ACK, and ACK. Explain why UDP does not need it.

## 🔴 Hard

9. Break-and-fix: a server listens on `127.0.0.1:8080`. A second machine (or a Docker container: `docker run --rm curlimages/curl curl -m 3 http://host.docker.internal:8080`) cannot connect. Explain why and fix it.
10. Scenario: "I cannot SSH to my EC2 instance." Write the ordered checklist of ten things you would check, using the troubleshooting ladder.
11. Two networks, `10.0.0.0/16` and `10.0.5.0/24`, need to be peered. Explain the problem and how you would choose ranges to avoid it.
12. Use `tracepath` to a public host. Describe what each hop means and why some lines show `no reply`.

## Self-check

- I can tell `refused` from `timeout` and say what each suggests.
- I can read a CIDR and say the number of addresses.
- I never enable a firewall before allowing SSH.

Solutions: [solutions/README.md](solutions/README.md)

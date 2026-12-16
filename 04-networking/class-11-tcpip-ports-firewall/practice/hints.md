# Hints: Class 11

- **Task 1:** The line that starts with `default via`.
- **Task 4:** /30 = 2^2, /26 = 2^6, /20 = 2^12.
- **Task 5:** A /16 split into four equal parts needs two more prefix bits: four /18 networks.
- **Task 6:** The third server prints `Address already in use`.
- **Task 7:** `open` ports answer, the others say `refused`.
- **Task 9:** Look at the address in `ss -tulpn`. `127.0.0.1` accepts only local connections. Bind to `0.0.0.0`.
- **Task 10:** Instance state, public IP, route table and internet gateway, security group inbound 22, NACL, sshd running, key pair and file permissions, user name, host firewall.
- **Task 11:** `10.0.5.0/24` is inside `10.0.0.0/16`, so the ranges overlap.
- **Task 12:** Each hop is a router. Some routers drop the probe packets.

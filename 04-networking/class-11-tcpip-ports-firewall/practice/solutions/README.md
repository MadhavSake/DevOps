# Solutions: Class 11

**1.** `ip route | grep default` prints `default via <gateway> dev <interface>`.

**2.** `sudo ss -tlpn`. Each row shows the program in the last column.

**3.** SSH 22, HTTPS 443, DNS 53 (UDP and TCP), PostgreSQL 5432.

**4.** /30 = 4, /26 = 64, /20 = 4096.

**5.**
```
10.0.0.0/18    10.0.0.0   - 10.0.63.255
10.0.64.0/18   10.0.64.0  - 10.0.127.255
10.0.128.0/18  10.0.128.0 - 10.0.191.255
10.0.192.0/18  10.0.192.0 - 10.0.255.255
```
```python
import ipaddress
for n in ipaddress.ip_network("10.0.0.0/16").subnets(new_prefix=18):
    print(n, n[0], n[-1])
```

**6.** `python3 -m http.server 8081 &` and `... 8082 &`, then `ss -tlpn | grep -E "8081|8082"`. The third one fails with `OSError: [Errno 98] Address already in use`.

**7.** Open ports (8080 and so on, whichever you started) report `succeeded`. Others report `Connection refused`.

**8.** Client sends SYN, server replies SYN-ACK, client sends ACK, then data flows. UDP just sends datagrams with no connection setup and no delivery guarantee, so it is faster and lighter. DNS and video use it.

**9.** The server only accepts connections to `127.0.0.1`, which exist only inside that machine. A connection from another machine or container goes to a different address and gets refused. Start the server on `0.0.0.0` (`--bind 0.0.0.0`) and, if needed, allow the port in the firewall.

**10.** Example order: (1) instance is running and passed status checks, (2) it has a public IP or you use a bastion or SSM, (3) the subnet route table has a route to an internet gateway, (4) security group allows inbound 22 from your IP, (5) network ACL allows 22 and the ephemeral return ports, (6) sshd is running on the instance, (7) the host firewall allows 22, (8) correct key pair and `chmod 600` on the key, (9) correct user name (`ubuntu`, `ec2-user`), (10) your own network does not block outbound 22.

**11.** `10.0.5.0/24` is inside `10.0.0.0/16`, so routes would be ambiguous and peering is not allowed. Choose non-overlapping ranges up front, for example `10.0.0.0/16` and `10.1.0.0/16`, and keep a shared IP plan.

**12.** Each line is a router between you and the target. `no reply` means that router does not answer the probe, which is common and does not mean the path is broken.

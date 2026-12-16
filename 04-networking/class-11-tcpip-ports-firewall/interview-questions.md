# Interview questions: Class 11 (TCP/IP, ports, firewalls)

## 🟢 Basic

<details>
<summary>1. What is the difference between TCP and UDP?</summary>

TCP sets up a connection with a handshake and guarantees ordered, reliable delivery. UDP sends datagrams without a connection or guarantees, so it is faster and lighter. HTTP, SSH, and databases use TCP. DNS queries, streaming, and VPNs often use UDP.
</details>

<details>
<summary>2. What is a port?</summary>

A number from 0 to 65535 that identifies a program on a machine. IP address plus port identifies a service, for example `10.0.1.5:443`.
</details>

<details>
<summary>3. What does `10.0.1.0/24` mean?</summary>

The first 24 bits are the network and 8 bits are for hosts, so the block holds 256 addresses (`10.0.1.0` to `10.0.1.255`).
</details>

<details>
<summary>4. What are the private IPv4 ranges?</summary>

`10.0.0.0/8`, `172.16.0.0/12`, and `192.168.0.0/16`. They are not routable on the public internet.
</details>

## 🟡 Practical

<details>
<summary>5. What is the difference between "connection refused" and "connection timed out"?</summary>

Refused: the target machine replied that nothing listens on that port (or it is bound to a different address). Timed out: no reply at all, which often means a firewall or security group dropping packets, a wrong IP, or a missing route.

**Interviewer looks for:** that you can infer the cause from the error.
</details>

<details>
<summary>6. How do you check which process uses a port?</summary>

`sudo ss -tulpn | grep :<port>` or `sudo lsof -i :<port>`.
</details>

<details>
<summary>7. What is the difference between a security group and a network ACL in AWS?</summary>

A security group is attached to an instance or network interface, is stateful (return traffic is allowed automatically), and has allow rules only. A network ACL is attached to a subnet, is stateless (you must allow return traffic), and supports allow and deny rules.
</details>

## 🔴 Scenario

<details>
<summary>8. A web app on port 8080 works locally on the server but users cannot reach it. What do you check?</summary>

Check what address it listens on (`ss -tulpn`, `127.0.0.1` vs `0.0.0.0`). Check the host firewall, the security group and network ACL, the load balancer target and health check, and the route. Test from outside with `curl -v` and `nc -zv`.

**Interviewer looks for:** the localhost-only binding trap and a layered approach.
</details>

<details>
<summary>9. You cannot SSH to a new EC2 instance. Walk me through it.</summary>

Confirm the instance is running and healthy. Confirm it has a public IP and the subnet routes to an internet gateway. Check that the security group allows port 22 from your IP, and the network ACL allows it. Check the key pair, `chmod 600` on the key, and the user name. If you still cannot connect, use EC2 Instance Connect or SSM Session Manager and check `sshd`.

**Interviewer looks for:** network path first, then access details.
</details>

<details>
<summary>10. Two VPCs with overlapping CIDR blocks need to connect. What is the issue and what do you do?</summary>

Routing becomes ambiguous, and VPC peering cannot be created between overlapping ranges. Plan non-overlapping CIDRs from the start. If it already happened, re-address one network, or use NAT or a proxy-based approach such as PrivateLink for specific services.

**Interviewer looks for:** planning IP space early.
</details>

# Class 11: TCP/IP, Ports, and Firewalls

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** Classes 03 and 06

Almost every DevOps problem touches the network: "cannot connect", "timeout", "connection refused". This class gives you the model and the commands to find where a connection breaks. It also prepares you for VPCs and security groups in Week 7.

## 1. The layers (simplified)

| Layer | Job | Examples |
|-------|-----|----------|
| Application | What the program says | HTTP, DNS, SSH |
| Transport | Delivers data to the right program | TCP, UDP (with ports) |
| Internet | Finds the path between machines | IP, routing |
| Link | Moves frames on one network | Ethernet, Wi-Fi |

Each layer wraps the data of the one above it. When you troubleshoot, you go layer by layer.

## 2. IP addresses

- An IPv4 address has four numbers from 0 to 255, such as `10.0.1.25`.
- **Private ranges** (not routable on the internet):

| Range | CIDR |
|-------|------|
| 10.0.0.0 to 10.255.255.255 | `10.0.0.0/8` |
| 172.16.0.0 to 172.31.255.255 | `172.16.0.0/12` |
| 192.168.0.0 to 192.168.255.255 | `192.168.0.0/16` |

- `127.0.0.1` is **localhost**: this machine only.
- `0.0.0.0` means "all interfaces" when a server listens.

## 3. CIDR notation

`10.0.1.0/24` means the first 24 bits are the network and the last 8 bits are for hosts.

| CIDR | Addresses | Typical use |
|------|-----------|-------------|
| `/32` | 1 | A single host |
| `/24` | 256 | A small subnet |
| `/16` | 65,536 | A whole VPC |
| `/8` | 16,777,216 | A very large network |

Formula: addresses = 2^(32 - prefix). Cloud providers reserve a few addresses in each subnet (AWS reserves 5), so a `/24` subnet in AWS has 251 usable addresses.

## 4. Ports and TCP vs UDP

A port number picks the program on a machine. **IP address + port** = one service.

| Port | Service |
|------|---------|
| 22 | SSH |
| 53 | DNS |
| 80 | HTTP |
| 443 | HTTPS |
| 3306 | MySQL |
| 5432 | PostgreSQL |
| 6379 | Redis |

| | TCP | UDP |
|---|-----|-----|
| Connection | Yes (handshake) | No |
| Delivery | Reliable, ordered | Best effort |
| Used for | HTTP, SSH, databases | DNS queries, video, VPN |

**TCP three-way handshake:** client sends SYN, server replies SYN-ACK, client sends ACK. Then data flows.

## 5. Commands

| Command | Use |
|---------|-----|
| `ip addr` | Your IP addresses |
| `ip route` | Routes and the default gateway |
| `ping -c 3 host` | Is the host reachable? (ICMP) |
| `tracepath host` | The path of hops to a host |
| `ss -tulpn` | Listening ports and their programs |
| `nc -zv host 22` | Can I open a TCP connection to this port? |
| `curl -v http://host:8080` | Talk to a web service |

## 6. Reading failures

| Symptom | Meaning |
|---------|---------|
| `Connection refused` | The machine answered, but nothing listens on that port (or it is bound to another address) |
| `Connection timed out` | Packets get no answer: firewall drop, wrong IP, no route |
| `No route to host` | The network path is missing or blocked |
| `Name or service not known` | DNS problem (next class) |

## 7. Firewalls

A firewall allows or blocks traffic by address, port, and protocol.

- **Host firewall:** `ufw` (Ubuntu) or `iptables`/`nftables`.
- **Cloud firewall:** AWS **security groups** (attached to instances, stateful, allow rules only) and **network ACLs** (attached to subnets, stateless, allow and deny).
- **Stateful** means that return traffic for an allowed connection is allowed automatically.

```bash
sudo ufw allow 22/tcp          # allow SSH FIRST so you do not lock yourself out
sudo ufw allow 8080/tcp
sudo ufw enable
sudo ufw status numbered
```

## 8. The troubleshooting ladder

1. Is my own interface up and do I have an IP? (`ip addr`)
2. Can I reach the gateway and the target? (`ping`, `ip route`)
3. Does the name resolve? (Class 12)
4. Is the port open? (`nc -zv host port`)
5. Is the service listening on the right address? (`ss -tulpn` on the server)
6. Does a firewall or security group block it?
7. Does the application answer correctly? (`curl -v`)

## Real projects

- "I cannot reach my EC2 instance": usually a security group, route, or service not listening
- Kubernetes Services, Ingress, and network policies build on ports and CIDRs
- Designing a VPC starts with choosing CIDR blocks that do not overlap

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Server listens on `127.0.0.1` and is unreachable from outside | Bind to `0.0.0.0` (or the right interface) |
| Enabling `ufw` before allowing SSH | Allow 22 first |
| Using ping as proof a service works | ICMP may be blocked, and ping does not test the port |
| Overlapping CIDR ranges between networks | Plan ranges before you build |
| Opening `0.0.0.0/0` to a database port | Allow only the app's security group or subnet |

## Recap

- Think in layers. Troubleshoot from the bottom up.
- IP + port identifies a service. CIDR describes network size.
- `refused` means nothing is listening. `timeout` often means a firewall.
- Use `ss`, `nc`, `curl`, and `ip` to test each step.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)

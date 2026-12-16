# POC 11: Listen, connect, and break it on purpose

**Goal:** Start a web server, prove it is reachable, then reproduce "refused" and "timeout" and read CIDR ranges.
**Time:** 30 min
**Track:** Local (Ubuntu in WSL). Cost: free. Part D (AWS, optional) only reads data.

## Part A: look at your network

```bash
ip addr
ip route
ping -c 3 127.0.0.1
ping -c 3 1.1.1.1          # may fail if ICMP is blocked, that is a finding, not an error
```

Write down your IP address and your default gateway (`default via ...`).

## Part B: a service, a port, and a connection

1. Start a simple web server on port 8080 in the background:

   ```bash
   mkdir -p ~/devops/net-poc && cd ~/devops/net-poc
   echo "hello from port 8080" > index.html
   python3 -m http.server 8080 &
   ```

2. See that it listens, and which program owns the port:

   ```bash
   ss -tulpn | grep 8080
   ```

   Expected: `LISTEN` on `0.0.0.0:8080` (or `*:8080`) with `python3`.

3. Connect in three ways:

   ```bash
   curl -s http://127.0.0.1:8080
   nc -zv 127.0.0.1 8080
   curl -sI http://127.0.0.1:8080 | head -n 1
   ```

   Expected: the page text, `succeeded`, and `HTTP/1.0 200 OK`.

4. Reproduce **connection refused** (nothing listens on that port):

   ```bash
   curl -sv http://127.0.0.1:9999 2>&1 | grep -iE "refused|connect"
   nc -zv 127.0.0.1 9999
   ```

5. Bind only to localhost and see the difference:

   ```bash
   kill %1
   python3 -m http.server 8080 --bind 127.0.0.1 &
   ss -tulpn | grep 8080
   ```

   Expected: `127.0.0.1:8080`. The service is now reachable only from this machine. Stop it again with `kill %1`.

## Part C: a firewall rule (careful, optional)

`ufw` may not be active inside WSL. If it is not available, read the commands and skip.

```bash
sudo ufw status
# Allow SSH first, otherwise you can lock yourself out of a remote machine
sudo ufw allow 22/tcp
sudo ufw allow 8080/tcp
sudo ufw status numbered
```

Do not run `sudo ufw enable` on a remote server without an allow rule for SSH. To clean up:

```bash
sudo ufw delete allow 8080/tcp
```

## Part D: CIDR practice (no installs)

```bash
python3 - <<'PY'
import ipaddress
for cidr in ["10.0.0.0/16", "10.0.1.0/24", "10.0.1.0/28", "192.168.1.0/24"]:
    n = ipaddress.ip_network(cidr)
    print(f"{cidr:16} addresses={n.num_addresses:>6}  first={n[0]}  last={n[-1]}")
PY
```

Then answer: does `10.0.1.50` belong to `10.0.1.0/24`? Does `10.0.2.5`?

```bash
python3 -c "import ipaddress as i; print(i.ip_address('10.0.1.50') in i.ip_network('10.0.1.0/24'))"
python3 -c "import ipaddress as i; print(i.ip_address('10.0.2.5') in i.ip_network('10.0.1.0/24'))"
```

## Part E (optional, AWS): read your security groups

This only reads data. It creates and changes nothing.

```bash
aws ec2 describe-security-groups --query "SecurityGroups[].{Name:GroupName,Id:GroupId,Inbound:IpPermissions[].[FromPort,IpProtocol]}" --output json | head -n 30
```

Look for any group that allows `0.0.0.0/0`. Do not change anything now. We will design them in Week 7.

## Verify

- You can name the port, program, and address from the output of `ss -tulpn`.
- You reproduced `connection refused`.
- You can say how many addresses `/24`, `/28`, and `/16` contain.

## Cleanup

```bash
kill %1 2>/dev/null; pkill -f "http.server 8080" 2>/dev/null
rm -r ~/devops/net-poc
```

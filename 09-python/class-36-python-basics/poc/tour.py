#!/usr/bin/env python3
"""A short tour of the basics. Run it, then change values and run it again."""

# variables and f-strings
name = "web-1"
replicas = 3
cpu = 0.75
print(f"{name} runs {replicas} replicas, cpu {cpu:.0%}")

# strings
line = "2027-01-15 10:00:01 ERROR payment timeout calling downstream"
date, time, level, service, message = line.split(" ", 4)
print(level, service, "|", message)

# lists and dicts
servers = ["web-1", "web-2", "db-1"]
servers.append("cache-1")
print(servers[0], servers[-1], servers[1:3])

server = {"name": "web-1", "port": 8080}
server["env"] = "prod"
for key, value in server.items():
    print(f"  {key} = {value}")
print(server.get("region", "unknown"))


# a function and a decision
def disk_status(used_percent, limit=80):
    return "WARN" if used_percent >= limit else "OK"


for used in (42, 80, 91):
    print(used, disk_status(used))

# a list comprehension
print([n * n for n in range(5)])

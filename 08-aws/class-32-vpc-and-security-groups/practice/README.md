# Practice: Class 32

## 🟢 Easy

1. What makes a subnet "public"? What makes one "private"?
2. How many usable addresses does a /24 subnet have in AWS, and why?
3. Why is a security group called stateful?
4. Name two costs in a VPC setup that people forget.

## 🟡 Medium

5. Plan the CIDRs for a VPC `10.20.0.0/16` with three tiers in three AZs (public, app, data). Write the nine subnet CIDRs. Check with Python's `ipaddress`.
6. Add a **gateway endpoint** for S3 to your VPC and attach it to the private route table. Explain why this is free and what it saves.
7. Write the security group rules for a three-tier app that also needs an admin path. Use Session Manager, so the app SG needs **no** inbound SSH. What outbound access does Session Manager need?
8. Turn on VPC Flow Logs to a CloudWatch log group (or S3) and find a rejected packet. (Use a short retention. Delete afterward.)
9. Explain the difference between a security group rule that allows `10.0.0.0/16` and one that allows the app security group.

## 🔴 Hard

10. Break-and-fix: an instance in a public subnet cannot reach the internet. List the checks in order: public IP, route table, IGW attachment, security group outbound, NACL.
11. Break-and-fix: an instance in a private subnet cannot reach the internet. Explain what is missing (NAT gateway or endpoint) and the cost trade-off of one NAT per AZ vs one for the whole VPC.
12. Scenario: your NAT gateway costs more than your servers. Describe how you find what generates the traffic (Flow Logs, Cost Explorer) and three ways to reduce it (endpoints, caching, moving the workload, compression).
13. Rewrite `create-vpc.sh` as a Terraform file in your head (or on paper): which resources would you declare, and which would be implicit? (You will do it for real in Week 9.)

## Self-check

- I can draw a three-tier VPC and explain each route.
- I use source security groups, and I never open SSH or a database port to the world.
- I know where a NAT gateway adds cost.

Solutions: [solutions/README.md](solutions/README.md)

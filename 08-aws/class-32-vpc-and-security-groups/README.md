# Class 32: VPC, Subnets, and Security Groups

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** [Class 11](../../04-networking/class-11-tcpip-ports-firewall/README.md) (CIDR, ports, firewalls) and [Class 31](../class-31-iam-and-least-privilege/README.md)

A **VPC** (Virtual Private Cloud) is your private network inside AWS. Everything you run (EC2, RDS, EKS) lives in one. Good VPC design is the base of a secure, reliable system, and Terraform (Week 9) and EKS (Week 10) build on it.

## 1. The pieces

```
Region
 `- VPC 10.0.0.0/16
     |- Availability Zone A
     |    |- Public subnet  10.0.1.0/24   (route to the internet gateway)
     |    `- Private subnet 10.0.11.0/24  (no direct internet route)
     `- Availability Zone B
          |- Public subnet  10.0.2.0/24
          `- Private subnet 10.0.12.0/24
```

| Component | What it does |
|-----------|--------------|
| **VPC** | Your isolated network with a CIDR range (for example `10.0.0.0/16`) |
| **Subnet** | A slice of the VPC in **one** Availability Zone |
| **Route table** | Rules that say where traffic for each destination goes |
| **Internet gateway (IGW)** | The door between the VPC and the internet |
| **NAT gateway** | Lets private subnets start connections to the internet, without being reachable from it. **Costs money per hour and per GB** |
| **Security group (SG)** | A stateful firewall on an instance or network interface. Allow rules only |
| **Network ACL (NACL)** | A stateless firewall on a subnet. Allow and deny rules |
| **VPC endpoint** | A private path to AWS services (S3, DynamoDB, ECR...) without the internet |
| **Elastic IP** | A fixed public IPv4 address |

**Public subnet** = its route table has `0.0.0.0/0 -> internet gateway`. **Private subnet** = it does not.

Public IPv4 addresses have a cost, so do not give them to workloads that do not need them.

## 2. A standard three-tier design

```
Internet --> ALB (public subnets, alb-sg: 80/443 from anywhere)
                |
                v
             App servers / Pods (private subnets, app-sg: 80 from alb-sg only)
                |
                v
             Database (private subnets, db-sg: 5432 from app-sg only)
```

Security groups can reference **other security groups** as the source. That means "only the app tier may reach the database", without caring about IP addresses.

## 3. Security groups vs network ACLs

| | Security group | Network ACL |
|---|----------------|-------------|
| Level | Instance or ENI | Subnet |
| State | **Stateful** (replies are allowed automatically) | **Stateless** (allow the return traffic too) |
| Rules | Allow only | Allow and deny |
| Evaluation | All rules together | In number order, first match wins |
| Default | Deny all inbound, allow all outbound | Default NACL allows all |

Use security groups for almost everything. Use NACLs rarely, as an extra layer.

## 4. Getting out of a private subnet

| Need | Option | Cost note |
|------|--------|-----------|
| Reach S3 or DynamoDB | **Gateway endpoint** | Free |
| Reach ECR, SSM, Secrets Manager | **Interface endpoints** (PrivateLink) | Hourly per endpoint per AZ plus data |
| Reach the public internet (updates, external APIs) | **NAT gateway** | Hourly plus per GB, and a common surprise on bills |

Many teams use one NAT gateway per AZ in production, or one shared NAT to save money in dev.

## 5. Connecting to private instances

Do not open SSH to the world. Use **AWS Systems Manager Session Manager**: no inbound ports, no key pairs, access is controlled by IAM and logged. A bastion host is the older pattern.

## 6. Other VPC features to know

| Feature | Use |
|---------|-----|
| **VPC Flow Logs** | Record accepted and rejected traffic, for troubleshooting and audit |
| **VPC peering, Transit Gateway** | Connect VPCs (non-overlapping CIDRs required) |
| **DNS in the VPC** | Enable DNS hostnames. Private hosted zones in Route 53 |
| **Reserved addresses** | AWS keeps the first four and the last IP of each subnet, so a /24 has 251 usable addresses |
| **Default VPC** | Each region has one. Fine for tests, not for production |

## Real projects

- Every EKS cluster, RDS database, and load balancer is placed in subnets you define
- Subnet tags (`kubernetes.io/role/elb`) tell the AWS Load Balancer Controller where to create load balancers
- A security review always asks: which ports are open to `0.0.0.0/0`?
- Network cost surprises: NAT gateway data, cross-AZ and internet egress

## Common mistakes

| Mistake | Fix |
|---------|-----|
| SSH (22) or a database port open to `0.0.0.0/0` | Restrict to a source SG or your IP. Use Session Manager |
| Everything in public subnets | Put apps and databases in private subnets |
| Overlapping CIDR ranges | Plan ranges before you build (Class 11) |
| Subnets too small | Leave room for growth. EKS needs many IPs |
| Forgetting a route table association | A new subnet uses the main route table by default |
| A NAT gateway left running | Delete it after labs. It bills every hour |
| One AZ only | Spread across at least two AZs |

## Recap

- A VPC has subnets in AZs, route tables, an internet gateway, and optional NAT.
- Public subnets route to the IGW. Private ones do not.
- Security groups are stateful and can reference each other. Use them for the tiers.
- Watch the costs of NAT gateways, public IPs, and endpoints.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)

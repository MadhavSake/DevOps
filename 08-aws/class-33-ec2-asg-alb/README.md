# Class 33: EC2, Auto Scaling, and the Application Load Balancer

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** [Class 31](../class-31-iam-and-least-privilege/README.md) and [Class 32](../class-32-vpc-and-security-groups/README.md)

EC2 gives you virtual servers. An **Auto Scaling group** keeps the right number of them running and replaces failed ones. An **Application Load Balancer** spreads traffic across them and checks their health. Together they are the classic scalable web tier, and the same ideas sit under EKS worker nodes.

## 1. EC2 basics

| Term | Meaning |
|------|---------|
| **Instance** | A virtual server |
| **AMI** | The image an instance starts from (OS plus software) |
| **Instance type** | CPU, memory, network, for example `t3.micro`, `m7g.large` |
| **EBS** | Block storage volumes. Root volume persists unless deleted on termination |
| **Instance store** | Fast local disk that is lost when the instance stops |
| **Key pair** | An SSH key. Prefer Session Manager |
| **User data** | A script that runs at first boot |
| **Instance profile** | Gives the instance an IAM role |
| **IMDS** | The instance metadata service at `169.254.169.254`. Use **IMDSv2** (token-based) |

### Choosing an instance type

| Family | Good for |
|--------|----------|
| `t3`, `t4g` (burstable) | Small apps, dev, low steady load. CPU credits |
| `m`, `m7g` (general purpose) | Balanced web and app servers |
| `c` (compute) | CPU-heavy work |
| `r` (memory) | Databases, caches |
| `g`, `p` (GPU) | ML training and inference |
| `...g` suffix (Graviton, Arm) | Often cheaper for the same performance, if your software supports Arm |

### Purchase options

| Option | Notes |
|--------|-------|
| **On-demand** | Pay by the second. Flexible, highest price |
| **Savings Plans / Reserved** | A one or three year commitment for a discount |
| **Spot** | Spare capacity, big discount, can be interrupted with a two-minute warning. Good for stateless and batch work |

## 2. Launch templates

A **launch template** stores the settings to launch instances: AMI, type, security groups, user data, IAM profile, metadata options. Auto Scaling groups use a template, and you can version it.

Best practices: require IMDSv2 (`HttpTokens: required`), use an instance profile, do not put secrets in user data, and tag everything.

## 3. Auto Scaling group (ASG)

| Setting | Meaning |
|---------|---------|
| **Min / desired / max** | The smallest, the target, and the largest number of instances |
| **Subnets** | Spread across AZs for availability |
| **Health checks** | `EC2` (instance status) or `ELB` (the load balancer's health check). Use ELB when you have a load balancer |
| **Health check grace period** | Time for a new instance to boot before checks count |
| **Scaling policy** | **Target tracking** (keep average CPU at 50 percent) is the simplest |
| **Instance refresh** | Rolling replacement when you change the launch template |
| **Lifecycle hooks, warm pools** | Run steps at launch or terminate, or keep pre-initialized instances |

An ASG replaces an unhealthy instance by itself. That is **self-healing at the VM level**, the same idea as a Deployment in Kubernetes.

## 4. Application Load Balancer (ALB)

| Part | Meaning |
|------|---------|
| **Listener** | A port and protocol (HTTP 80, HTTPS 443) |
| **Rules** | Route by host, path, header, or query |
| **Target group** | The set of targets (instances, IPs, Lambda) and the health check |
| **Health check** | A path and expected code. Unhealthy targets get no traffic |
| **Deregistration delay** | Time to finish in-flight requests before a target is removed |

```
Internet -> ALB (public subnets, alb-sg) -> listener :80 -> target group -> instances (app-sg)
```

Other load balancers: **NLB** (layer 4, very fast, static IPs), **GWLB** (security appliances). For HTTP apps use an ALB. In EKS, the AWS Load Balancer Controller creates ALBs from Ingress objects (Week 10).

HTTPS: attach an **ACM** certificate to the listener, and redirect HTTP to HTTPS.

## 5. Putting it together

```
ALB (2 public subnets)
  -> target group (health check /)
      -> ASG (min 2, max 4) across 2 AZs
          -> instances from a launch template (user data starts the app, IAM role, IMDSv2)
```

If an instance dies, the ALB stops sending traffic to it (health check), and the ASG launches a replacement (ELB health check type).

## Real projects

- Web tiers on EC2 for legacy or special workloads, and node groups for EKS
- Blue/green or rolling deployments with instance refresh
- Cost control: right-size, Graviton, Spot for stateless parts, schedule dev environments off
- Incidents: unhealthy targets, a bad AMI, security group mistakes

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Health check path returns 404 or needs login | Use a simple open path such as `/health` |
| ASG with `EC2` health checks behind an ALB | Use `ELB` health checks |
| Grace period too short | The ASG kills instances that are still booting. Raise it |
| Instances in one AZ only | Use two or more AZs |
| Secrets in user data | Use IAM roles and Secrets Manager |
| IMDSv1 allowed | Require IMDSv2 |
| Forgetting to delete the ALB and instances | They bill hourly. Run the cleanup |
| App SG allows the world | Allow only the ALB's security group |

## Recap

- EC2 is a VM. A launch template defines it. An ASG keeps N healthy copies across AZs.
- An ALB routes HTTP traffic and runs health checks. Use ELB health checks in the ASG.
- IAM roles, IMDSv2, and security group chaining keep it secure.
- It costs money per hour, so create, test, and delete.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)

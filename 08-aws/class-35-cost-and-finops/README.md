# Class 35: Cost, Budgets, and FinOps (Week 7 Wrap-Up)

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** Classes 31 to 34

Cloud cost is an engineering problem. Interviewers ask about it ("a 40 percent cost jump, what do you do?"), and every team is judged on it. This class covers where the money goes, how to see it, how to cap it, and how to cut it. It also closes Week 7 with a written architecture and a cost estimate.

## 1. How AWS bills you

You pay for what you **use** (per second, per hour, per GB, per request), not for what you plan. Four main meters:

| Meter | Examples |
|-------|----------|
| **Compute** | EC2 hours, Fargate, Lambda duration, EKS control plane |
| **Storage** | S3 GB-months, EBS volumes and snapshots, RDS storage |
| **Network** | Internet egress, cross-AZ and cross-region traffic, NAT gateway data, load balancer hours and LCUs |
| **Requests and features** | S3 requests, KMS calls, CloudWatch logs ingestion, API calls |

Some charges are hourly **even when idle**: NAT gateways, load balancers, public IPv4 addresses, interface endpoints, idle RDS instances, unattached Elastic IPs, and EBS volumes you forgot.

## 2. Seeing cost

| Tool | Use |
|------|-----|
| **Billing console** | The bill by service and month |
| **Cost Explorer** | Charts and filters: by service, account, region, usage type, and tag |
| **Budgets** | Alerts when actual or forecast cost passes a threshold. Can trigger actions |
| **Cost Anomaly Detection** | Machine-learning alerts for unusual spend |
| **Cost and Usage Report (CUR)** | The most detailed data, queried with Athena |
| **Cost allocation tags** | Make cost visible per project, team, or environment (activate the tags first) |
| **Pricing Calculator** | Estimate a design before you build it |
| **Compute Optimizer, Trusted Advisor** | Rightsizing and idle-resource recommendations |
| **Free Tier dashboard** | Usage against free allowances |

## 3. Tagging strategy

Tags such as `Project`, `Environment`, `Owner`, and `CostCenter` let you answer "who spends what". Rules:

- Decide the standard set, and write it down.
- Enforce at creation (Terraform `default_tags`, tag policies, SCPs, Config rules).
- Activate them as **cost allocation tags** in the billing console.
- Review untagged spend every month.

## 4. Saving money (FinOps levers)

| Lever | What to do |
|-------|-----------|
| **Delete idle** | Unattached EBS, old snapshots, unused load balancers and IPs, stopped instances with big disks, test stacks |
| **Right-size** | Use CPU and memory metrics. Move to smaller or newer instance types. Compute Optimizer helps |
| **Schedule** | Turn dev and test off at night and on weekends |
| **Commit** | Savings Plans or Reserved Instances for the steady base (one or three years) |
| **Spot** | Stateless, fault-tolerant workloads at large discounts |
| **Graviton** | Often better price and performance on Arm |
| **Storage tiers** | S3 lifecycle, Intelligent-Tiering, gp3 over gp2, delete old versions |
| **Network** | Gateway endpoints for S3 and DynamoDB, fewer NAT gateways, keep traffic in one AZ when safe, use CloudFront |
| **Logs and metrics** | Short retention, sample debug logs, avoid high-cardinality metrics |
| **Architecture** | Serverless for spiky loads, managed services where they save operations work |

FinOps is the practice of bringing finance, engineering, and business together: **inform** (make cost visible), **optimize** (reduce waste), **operate** (set budgets and review on a rhythm).

## 5. Investigating a cost spike

1. **Detect:** budget alert or anomaly detection.
2. **Attribute:** Cost Explorer grouped by service, then usage type, then account and tag.
3. **Locate:** the resource, using resource-level data, tags, and CloudTrail ("who created it, when?").
4. **Correlate:** deployments, scaling events, traffic, or a new feature.
5. **Act:** stop or right-size, but check first that the resource is not serving production.
6. **Prevent:** budgets, anomaly alerts, tag rules, and guardrails.

## 6. Guardrails for learners

- A budget with email alerts at 50, 80, and 100 percent.
- A short list of resources that bill while idle (above), checked weekly.
- Tag every lab resource and delete by tag.
- Never leave a lab running overnight.

## Real projects

- Monthly cost reviews per team with a tagged breakdown
- Dashboards that show cost per environment and per service
- Pipelines that estimate cost changes in pull requests (Infracost with Terraform)
- Savings Plans for the baseline and Spot for the burst

## Common mistakes

| Mistake | Fix |
|---------|-----|
| No budget or alerts | Create them on day one |
| Untagged resources | Enforce tags at creation |
| NAT gateways and idle load balancers forgotten | Weekly idle-resource review |
| Oversized instances "to be safe" | Measure and right-size |
| Buying a Savings Plan before measuring | Commit only for the steady base |
| Keeping all logs forever | Retention and lifecycle rules |
| Ignoring data transfer | Check network lines in the bill |

## Recap

- Cost comes from compute, storage, network, and requests. Idle resources still bill.
- See it with Cost Explorer, budgets, tags, and anomaly detection.
- Save by deleting idle, right-sizing, scheduling, committing for the base, and fixing network paths.
- When cost jumps: detect, attribute, locate, correlate, act, prevent.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)

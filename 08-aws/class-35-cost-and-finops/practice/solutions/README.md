# Solutions: Class 35

**1.** Compute (EC2 hours, Lambda duration), storage (S3 GB-months, EBS volumes), network (internet egress, NAT gateway data, cross-AZ traffic), and requests or features (S3 requests, KMS calls, CloudWatch log ingestion).

**2.** NAT gateways, load balancers, public IPv4 addresses, interface VPC endpoints, RDS instances (even idle), unattached EBS volumes, Elastic IPs not in use, stopped instances' volumes, and old snapshots.

**3.** A tag that you mark as a cost allocation tag so it appears as a dimension in Cost Explorer and the Cost and Usage Report. It must be activated in the billing console, and it applies only to usage after activation, so activate your standard tags early.

**4.** A Savings Plan is a commitment to spend a certain amount per hour for one or three years in return for a discount, flexible across instance families (Compute Savings Plans). A Reserved Instance commits to a specific instance configuration. Spot uses spare capacity with a large discount and no commitment, but instances can be interrupted.

**5.** A forecast alert uses the trend of your spending to predict the end-of-month total, so you may get the alert early in the month, while an actual alert fires only after the real spend reaches the threshold.

**6.** In Cost Explorer: group by Service, find the biggest, then group by Usage Type (for example `NatGateway-Bytes`, `BoxUsage:t3.micro`, `DataTransfer-Out-Bytes`). Note the biggest line and what resource it belongs to.

**7.**
```bash
aws ce get-cost-and-usage --time-period Start=2027-01-01,End=2027-01-08 \
  --granularity DAILY --metrics UnblendedCost --group-by Type=DIMENSION,Key=SERVICE \
  --query 'ResultsByTime[].Groups[].[Keys[0],Metrics.UnblendedCost.Amount]' --output text
```
Each Cost Explorer API request has a small charge (about one cent), so use the console for exploring.

**8.** Example standard: `Project` (required, free text), `Environment` (`dev`, `staging`, `prod`), `Owner` (an email or team name), and `CostCenter` (a code). Enforce with Terraform `default_tags`, an AWS Organizations tag policy, and an AWS Config rule `required-tags` that flags resources without these keys.

**9.** Working hours are 50 of 168 hours per week (about 30 percent), so scheduling the compute off outside those hours saves roughly 70 percent of the compute cost. EBS storage and Elastic IPs still bill, so total savings are a bit lower.

**10.** (1) Confirm the size and timing in Cost Explorer: daily view, group by service. (2) Group by usage type and by linked account, and by tag. (3) Compare with the previous month. (4) Identify the resource (resource-level data, tags, `aws ec2 describe-*`). (5) Check CloudTrail for who created it and when. (6) Typical causes: NAT gateway data, a new service, growing logs or snapshots, autoscaling that did not scale in, a forgotten load balancer or database, data transfer, or a compromised key mining crypto in another region. (7) Act (stop, resize, delete after checking), then add budgets, anomaly alerts, and tag rules.

**11.** Turn on VPC Flow Logs (to S3 or CloudWatch) for the NAT's subnets, look at the top destinations and sources, and check the NAT gateway CloudWatch metrics. Typical fixes: gateway endpoints for S3 and DynamoDB, interface endpoints for ECR and others that are heavy, caching or mirroring package downloads, compressing, moving a chatty workload to the same AZ or VPC, and avoiding NAT traffic across AZs.

**12.** Use one AWS account per team and environment (Organizations), a mandatory `Team` tag activated as a cost allocation tag, Cost Categories to group spend by team, and a monthly report from Cost Explorer or CUR (with Athena or QuickSight) showing cost per team, per service, and per environment, plus anomalies. Review it with each team on a regular rhythm.

**13.** On-demand: most flexible, highest price. Savings Plan for the steady base: a discount of roughly a third to a half (depends on term and type), with a financial commitment, so size it from measured baseline usage. Mixed with Spot: biggest savings for stateless tiers, but with interruption risk, so use several instance types and AZs, handle the two-minute notice, and keep an on-demand base. Recommendation: Savings Plan for the baseline, on-demand for peaks that are not Spot-safe, Spot for the flexible part.

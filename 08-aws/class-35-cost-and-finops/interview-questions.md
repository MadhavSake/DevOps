# Interview questions: Class 35 (Cost and FinOps)

## 🟢 Basic

<details>
<summary>1. What is FinOps?</summary>

A practice that brings engineering, finance, and business together to manage cloud cost: make spend visible, optimize it, and operate with budgets and regular reviews. It is cultural as well as technical.
</details>

<details>
<summary>2. How do you see and control AWS cost?</summary>

Cost Explorer for analysis, Budgets for alerts and limits, Cost Anomaly Detection, cost allocation tags, the Cost and Usage Report for detail, and the Pricing Calculator for estimates before building.
</details>

<details>
<summary>3. Name three common sources of waste.</summary>

Idle or oversized instances, unattached EBS volumes and old snapshots, forgotten load balancers and NAT gateways, unused Elastic IPs and public IPv4 addresses, and logs kept forever.
</details>

<details>
<summary>4. What are Savings Plans, Reserved Instances, and Spot?</summary>

Savings Plans and Reserved Instances are commitments for a discount (one or three years). Spot is spare capacity at a large discount that can be interrupted.
</details>

## 🟡 Practical

<details>
<summary>5. How do you right-size EC2 instances?</summary>

Look at CPU, memory, and network metrics over a few weeks (CloudWatch, Compute Optimizer), choose a smaller or newer type (or Graviton) that fits with headroom, test, and roll out gradually. Re-check after releases.
</details>

<details>
<summary>6. Why are tags important for cost?</summary>

They attribute spend to teams, projects, and environments. Activated cost allocation tags show up in Cost Explorer and the CUR, so you can answer who spends what and find owners of waste.
</details>

<details>
<summary>7. How do you reduce NAT gateway costs?</summary>

Use gateway endpoints for S3 and DynamoDB and interface endpoints for heavy AWS services, cache or mirror downloads, keep traffic in the same AZ, reduce chatty traffic, and consider one NAT per AZ only where availability requires it.
</details>

## 🔴 Scenario

<details>
<summary>8. "Our AWS cost jumped 40 percent in one month." What do you do?</summary>

Detect and size it in Cost Explorer. Attribute by service, usage type, account, region, and tag. Locate the resource and the creator (CloudTrail). Correlate with deployments, scaling, or traffic. Check for abuse, such as a leaked key running instances in an unused region. Act safely (do not delete something that serves production), then add budgets, anomaly alerts, tag enforcement, and a review process.

**Interviewer looks for:** a structured approach that ends with prevention.
</details>

<details>
<summary>9. How would you reduce the cost of a dev and test environment by half?</summary>

Schedule instances and databases off outside working hours, use smaller instance types, Spot for stateless parts, shared clusters with namespaces, short log retention, auto-delete of ephemeral environments after a pull request closes, and a budget with alerts per environment.
</details>

<details>
<summary>10. When is a Savings Plan a bad idea?</summary>

When usage is not yet measured or is likely to drop (a new product, a migration, an architecture change), because the commitment keeps billing. Commit only to the steady, measured baseline, and keep the flexible part on on-demand or Spot.

**Interviewer looks for:** risk awareness and using data.
</details>

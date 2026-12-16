# Interview questions: Class 33 (EC2, Auto Scaling, ALB)

## 🟢 Basic

<details>
<summary>1. What is an Auto Scaling group?</summary>

A group of EC2 instances launched from a template that AWS keeps between a minimum and maximum size, spread across AZs, replaces when unhealthy, and scales with policies.
</details>

<details>
<summary>2. What does an Application Load Balancer do?</summary>

It receives HTTP or HTTPS traffic at layer 7, routes it by host, path, or header to target groups, runs health checks, and sends traffic only to healthy targets.
</details>

<details>
<summary>3. ALB vs NLB?</summary>

ALB works at layer 7 with content-based routing for HTTP apps. NLB works at layer 4, handles very high throughput with low latency, and offers static IPs, which suits TCP and UDP services.
</details>

<details>
<summary>4. What is user data?</summary>

A script or cloud-init data that an instance runs at first boot, for installing and starting software. Do not put secrets in it.
</details>

## 🟡 Practical

<details>
<summary>5. How do you deploy a new version to an ASG without downtime?</summary>

Create a new launch template version (new AMI or user data) and run an instance refresh with a minimum healthy percentage, or do blue/green with a second ASG and target group. Health checks make sure new instances are ready before old ones leave.
</details>

<details>
<summary>6. How does an ASG scale automatically?</summary>

Policies react to metrics. Target tracking keeps a metric (average CPU, requests per target) near a target value. Step scaling reacts to alarm thresholds, scheduled scaling follows a calendar, and predictive scaling forecasts load.
</details>

<details>
<summary>7. Why require IMDSv2?</summary>

IMDSv2 uses a session token, which protects against SSRF attacks that steal the instance's role credentials through the metadata endpoint. Set `HttpTokens: required` in the launch template.
</details>

## 🔴 Scenario

<details>
<summary>8. Targets in the target group are unhealthy. How do you troubleshoot?</summary>

Read the reason in `describe-target-health`. Check the health check path, port, and expected status code, the security group between the ALB and the instance, whether the app is actually running (`curl localhost`, logs, console output), the grace period, and that the ALB is in subnets in the instance's AZ.

**Interviewer looks for:** reason codes, then security groups, then the app.
</details>

<details>
<summary>9. An instance dies in the middle of a request. What does the user see and how does the system recover?</summary>

That request may fail. The ALB marks the target unhealthy after the health check threshold and sends new requests to the others. The ASG (with ELB health checks) terminates the instance and launches a replacement, which registers after it passes health checks. Retries and idempotent requests reduce the visible impact.

**Interviewer looks for:** redundancy across instances and AZs.
</details>

<details>
<summary>10. How would you cut the cost of a web tier running on EC2?</summary>

Right-size instances using metrics, move to Graviton where possible, use Savings Plans for the steady base and Spot for the flexible part, scale in at night or schedule dev environments off, remove idle resources, and review data transfer and NAT use.
</details>

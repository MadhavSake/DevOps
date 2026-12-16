# Interview questions: Class 32 (VPC and security groups)

## 🟢 Basic

<details>
<summary>1. What is a VPC?</summary>

A logically isolated virtual network in AWS, with its own CIDR range, subnets, route tables, gateways, and firewalls. You launch resources such as EC2, RDS, and EKS into it.
</details>

<details>
<summary>2. What is the difference between a public and a private subnet?</summary>

A public subnet's route table sends internet traffic to an internet gateway, so instances with public IPs can be reached. A private subnet has no route to an internet gateway, so it is not directly reachable from the internet.
</details>

<details>
<summary>3. What is a NAT gateway?</summary>

A managed service in a public subnet that lets instances in private subnets start outbound connections to the internet while staying unreachable from outside. It charges by the hour and by data processed.
</details>

<details>
<summary>4. Security group vs network ACL?</summary>

A security group is stateful, attached to a network interface, and has allow rules only. A NACL is stateless, attached to a subnet, and supports allow and deny rules in numbered order.
</details>

## 🟡 Practical

<details>
<summary>5. How would you design a VPC for a web app with a database?</summary>

At least two AZs. Public subnets for the load balancer, private subnets for the app tier, and private (data) subnets for the database. Security groups chain: ALB from the internet, app from the ALB, database from the app. A NAT gateway or endpoints for outbound access, and Session Manager for admin access.

**Interviewer looks for:** multi-AZ, tiers, and SG references.
</details>

<details>
<summary>6. How can private instances reach S3 without a NAT gateway?</summary>

With an S3 gateway endpoint attached to the route table. It is free and keeps the traffic on the AWS network.
</details>

<details>
<summary>7. Why reference a security group instead of a CIDR in a rule?</summary>

The rule follows the instances that carry the group, regardless of their IPs, and it cannot accidentally allow other hosts in the range.
</details>

## 🔴 Scenario

<details>
<summary>8. An EC2 instance in a public subnet cannot reach the internet. What do you check?</summary>

It has a public or Elastic IP, the subnet's route table has `0.0.0.0/0` to the internet gateway, the IGW is attached, the security group allows outbound traffic, and the network ACL allows both directions.

**Interviewer looks for:** a systematic order.
</details>

<details>
<summary>9. The NAT gateway bill is very high. How do you reduce it?</summary>

Find the top talkers with Flow Logs and NAT metrics. Use gateway endpoints for S3 and DynamoDB, interface endpoints for heavy services such as ECR, cache or mirror package downloads, avoid cross-AZ NAT traffic, and review chatty or misconfigured workloads.

**Interviewer looks for:** diagnosis before optimization.
</details>

<details>
<summary>10. How do you give admins shell access to private instances securely?</summary>

Use Systems Manager Session Manager: no inbound ports, no key pairs, access controlled by IAM, and sessions logged to CloudWatch or S3. It needs an instance role and outbound access to the SSM endpoints.

**Interviewer looks for:** no open SSH, and auditability.
</details>

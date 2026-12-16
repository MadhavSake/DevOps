# Practice: Class 33

## 🟢 Easy

1. Explain AMI, instance type, launch template, and user data in one sentence each.
2. What do min, desired, and max mean in an Auto Scaling group?
3. Why use ELB health checks in an ASG that sits behind a load balancer?
4. What are on-demand, Savings Plans, and Spot, and when is Spot a good fit?

## 🟡 Medium

5. Describe the full path of a request from the browser to the instance (DNS, ALB, listener, rule, target group, instance, security groups).
6. Add a listener rule to the ALB that forwards `/api/*` to a second target group. Write the CLI command (`aws elbv2 create-rule`).
7. Change the launch template (new user-data text), create a new version, and start an **instance refresh** on the ASG. How does the refresh keep the app available?
8. Use a **mixed instances policy** with Spot and On-Demand in the ASG. Which workloads accept it and which do not?
9. Estimate the monthly cost of the stack (2 x `t3.micro`, 1 ALB, light traffic) with the AWS Pricing Calculator. Write the number and the assumptions.

## 🔴 Hard

10. Break-and-fix: the target group shows `unhealthy`. List five causes (health check path or port, security group, app not started, grace period, wrong subnet or AZ) and the command that checks each.
11. Break-and-fix: the ASG keeps launching and terminating instances in a loop. Why (health check fails before the app is ready) and how to fix it (grace period, health endpoint, user data errors).
12. Scenario: a new AMI has a bug and is already running on all instances. Describe a rollback with the launch template version and an instance refresh.
13. Scenario: traffic doubles every day at noon. Compare target tracking, scheduled scaling, and predictive scaling, and say which you pick for this pattern.

## Self-check

- I can draw ALB, target group, ASG, and security groups for a web tier.
- I always delete the stack after a lab.
- I know why health checks and the grace period matter.

Solutions: [solutions/README.md](solutions/README.md)

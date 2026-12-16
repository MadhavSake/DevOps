# Solutions: Class 33

**1.** An AMI is the image an instance boots from. An instance type sets CPU, memory, and network capacity. A launch template stores the settings used to launch instances (AMI, type, security groups, user data, role). User data is a script that runs at first boot.

**2.** Min is the lowest number of instances the group keeps. Max is the highest it may scale to. Desired is the target number right now, which scaling policies change within min and max.

**3.** EC2 checks only see whether the VM is running. ELB checks use the load balancer's health check, so an instance whose application is dead or stuck is replaced.

**4.** On-demand: pay per second, no commitment. Savings Plans (or Reserved): commit for one or three years for a discount. Spot: spare capacity at a large discount that AWS can reclaim with a two-minute warning. Spot fits stateless, fault-tolerant work such as web workers behind a load balancer, CI runners, and batch jobs.

**5.** DNS resolves the ALB name to IPs in its subnets. The browser connects to the ALB on 80 or 443 (alb-sg allows it). The listener evaluates rules and forwards to a target group. The ALB picks a healthy target and connects to the instance on port 80 (app-sg allows traffic from alb-sg). The instance replies, and the ALB returns the response.

**6.**
```bash
aws elbv2 create-rule --listener-arn $LISTENER_ARN --priority 10 \
  --conditions Field=path-pattern,Values='/api/*' \
  --actions Type=forward,TargetGroupArn=$API_TG_ARN
```

**7.** Create a new template version (`aws ec2 create-launch-template-version --launch-template-id $LT_ID --source-version 1 --launch-template-data '{"UserData":"..."}'`), then:
```bash
aws autoscaling start-instance-refresh --auto-scaling-group-name course-asg \
  --preferences '{"MinHealthyPercentage":50,"InstanceWarmup":120}'
```
The refresh replaces instances in batches, keeping at least 50 percent healthy, and waits for health checks before it continues, so the app stays available.

**8.** Use a `MixedInstancesPolicy` with an on-demand base capacity and a percentage above it on Spot, with several instance types for better Spot availability. It suits stateless services that handle interruptions. It is a poor fit for databases and singletons.

**9.** Example (us-east-1 style numbers, check the calculator for yours): 2 x `t3.micro` on-demand for 730 hours, one ALB with a few LCUs, 16 GB of gp3 volumes, and some data transfer. Write each line item and the total, and the assumptions (region, hours, traffic).

**10.** (1) Wrong path or port: `describe-target-group` for the health check settings. (2) Security group: does `app-sg` allow the ALB's SG on the port? (3) App not started: read the console output (`aws ec2 get-console-output`) or Session Manager and `curl localhost`. (4) Grace period too short: check the scaling activity history. (5) Wrong subnet or AZ not enabled on the load balancer: confirm the ALB has subnets in the AZ of the instance. `describe-target-health` shows a reason code.

**11.** The ASG marks an instance unhealthy before the app is ready (grace period too short) or the app never starts (an error in user data), so it terminates and launches it again. Raise the grace period, make sure the health path exists and answers fast, and test the user data on a single instance first.

**12.** Set the ASG to use the previous launch template version (update the group's `LaunchTemplate` version), then start an instance refresh so instances are replaced with the good AMI. Keep old AMIs and template versions until the new one is proven.

**13.** Target tracking reacts after the load rises, so users may see slowness during the first minutes. Scheduled scaling raises capacity just before the known noon peak. Predictive scaling learns repeating daily patterns and pre-scales. For a regular noon spike, combine scheduled or predictive scaling with target tracking as a safety net.

# POC 33: A load-balanced, self-healing web tier

**Goal:** Run two EC2 instances behind an Application Load Balancer in an Auto Scaling group, watch the load balancer spread traffic, kill an instance, and watch the group replace it.
**Time:** 30 min (plus about 5 minutes of waiting for resources)
**Track:**
- **AWS (needed for this lab):** your own account. **COST:** about 2 x `t3.micro` plus 1 ALB, roughly 5 to 10 US cents per hour in most regions (check [EC2](https://aws.amazon.com/ec2/pricing/on-demand/) and [ELB](https://aws.amazon.com/elasticloadbalancing/pricing/) pricing for your region). If you do the lab in under an hour and clean up, the bill is cents. A forgotten stack costs a few dollars a day. Check your budget alert first.
- **Local (free):** read the scripts, and run the same architecture on Docker with Compose and an nginx load balancer as a thought experiment. Moto does not run real servers, so the load balancing behavior cannot be shown locally.

Files: [user-data.sh](user-data.sh), [create-stack.sh](create-stack.sh), [delete-stack.sh](delete-stack.sh).

## Part A: prepare

```bash
aws sts get-caller-identity               # not root
export AWS_REGION=<your-region>
# the VPC from Class 32 (run create-vpc.sh if you deleted it)
ls ~/.devops-course/vpc.env || (cd ../../class-32-vpc-and-security-groups/poc && ./create-vpc.sh)
```

Read `create-stack.sh` and answer: why is the health check type `ELB`? Why `HttpTokens: required`? Which security group do the instances use, and which port does it allow?

## Part B: create the stack

```bash
chmod +x create-stack.sh delete-stack.sh
./create-stack.sh
```

Wait two to three minutes, then check:

```bash
source ~/.devops-course/app.env
aws elbv2 describe-target-health --region $AWS_REGION --target-group-arn $TG_ARN \
  --query 'TargetHealthDescriptions[].[Target.Id,TargetHealth.State]' --output table
curl -s http://$ALB_DNS/
```

Expected: two targets `healthy`, and the page shows an instance ID and an AZ.

## Part C: see the load balancing

```bash
for i in $(seq 1 10); do curl -s http://$ALB_DNS/ | grep "Instance"; done
```

Expected: both instance IDs appear.

## Part D: self-healing

1. Terminate one instance on purpose:

   ```bash
   ID=$(aws ec2 describe-instances --region $AWS_REGION \
     --filters Name=tag:Name,Values=course-web Name=instance-state-name,Values=running \
     --query 'Reservations[0].Instances[0].InstanceId' --output text)
   aws ec2 terminate-instances --region $AWS_REGION --instance-ids $ID
   ```

2. Watch the load balancer and the group:

   ```bash
   watch -n 10 "aws elbv2 describe-target-health --region $AWS_REGION --target-group-arn $TG_ARN --query 'TargetHealthDescriptions[].[Target.Id,TargetHealth.State]' --output text; echo; aws autoscaling describe-auto-scaling-groups --region $AWS_REGION --auto-scaling-group-names course-asg --query 'AutoScalingGroups[0].Instances[].[InstanceId,LifecycleState,HealthStatus]' --output text"
   ```

   Expected: the terminated instance goes `draining`, a new instance starts, and the group returns to two healthy targets. `curl` keeps working during the swap, because the other instance serves traffic.

3. Read the activity log:

   ```bash
   aws autoscaling describe-scaling-activities --region $AWS_REGION --auto-scaling-group-name course-asg \
     --max-items 5 --query 'Activities[].[StatusCode,Description]' --output text
   ```

## Part E: look at the security design

```bash
INSTANCE_IP=$(aws ec2 describe-instances --region $AWS_REGION --filters Name=tag:Name,Values=course-web Name=instance-state-name,Values=running \
  --query 'Reservations[0].Instances[0].PublicIpAddress' --output text)
curl -s -m 5 -o /dev/null -w "direct to the instance: %{http_code}\n" http://$INSTANCE_IP/ || echo "direct access blocked (expected)"
```

Expected: the direct request times out, because `app-sg` only allows the ALB's security group. Traffic must come through the load balancer.

## Part F: scaling (optional, short)

Look at the policy and the metric:

```bash
aws autoscaling describe-policies --region $AWS_REGION --auto-scaling-group-name course-asg \
  --query 'ScalingPolicies[].[PolicyName,PolicyType]' --output text
```

Raise `--desired-capacity` to 3 and back:

```bash
aws autoscaling set-desired-capacity --region $AWS_REGION --auto-scaling-group-name course-asg --desired-capacity 3
sleep 120
aws autoscaling set-desired-capacity --region $AWS_REGION --auto-scaling-group-name course-asg --desired-capacity 2
```

## Verify

- Both targets were healthy and the page alternated between two instance IDs.
- A terminated instance was replaced without downtime.
- Direct access to an instance was blocked, but the ALB URL worked.

## Cleanup (do it now)

```bash
./delete-stack.sh
cd ../../class-32-vpc-and-security-groups/poc && ./delete-vpc.sh
aws ec2 describe-instances --region $AWS_REGION \
  --filters Name=tag:Project,Values=devops-course Name=instance-state-name,Values=pending,running,stopping,stopped \
  --query 'Reservations[].Instances[].InstanceId' --output text     # should print nothing
aws elbv2 describe-load-balancers --region $AWS_REGION --query 'LoadBalancers[].LoadBalancerName' --output text
```

Wait until the instance check prints nothing before you close the terminal. In the AWS console, also look at EC2 Load Balancers and Target Groups for leftovers.

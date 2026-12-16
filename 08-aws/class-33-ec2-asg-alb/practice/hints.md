# Hints: Class 33

- **Task 3:** With EC2 health checks only, an instance whose app is dead but whose VM is fine stays in service. ELB checks see the app failure.
- **Task 5:** Remember both security groups: internet to ALB, and ALB to instances.
- **Task 6:** `aws elbv2 create-rule --listener-arn ... --priority 10 --conditions Field=path-pattern,Values='/api/*' --actions Type=forward,TargetGroupArn=...`.
- **Task 7:** `aws ec2 create-launch-template-version` and `aws autoscaling start-instance-refresh` with `MinHealthyPercentage`.
- **Task 8:** Stateless web workers and batch jobs fit Spot. Databases and single instances do not.
- **Task 10:** `describe-target-health` gives a reason code (`Target.FailedHealthChecks`, `Target.Timeout`). Check the path, port, SG, `curl` from inside, and the app log.
- **Task 11:** Use `aws autoscaling describe-scaling-activities` to read the reasons.
- **Task 12:** Point the ASG at the previous template version, then refresh.
- **Task 13:** Predictive scaling and scheduled scaling prepare capacity before the spike, target tracking reacts after.

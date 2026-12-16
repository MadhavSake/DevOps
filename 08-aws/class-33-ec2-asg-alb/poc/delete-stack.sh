#!/usr/bin/env bash
# Deletes what create-stack.sh made: the Auto Scaling group (and its instances), the ALB,
# the target group, and the launch template. Then delete the VPC with the Class 32 delete-vpc.sh.
set -euo pipefail

VPC_STATE="$HOME/.devops-course/vpc.env"
APP_STATE="$HOME/.devops-course/app.env"

if [ ! -f "$APP_STATE" ]; then
  echo "No $APP_STATE. Nothing to delete." >&2
  exit 1
fi

# shellcheck disable=SC1090
source "$VPC_STATE"
# shellcheck disable=SC1090
source "$APP_STATE"
awsr() { aws --region "$REGION" "$@"; }

echo "Deleting the Auto Scaling group (this terminates the instances) ..."
awsr autoscaling delete-auto-scaling-group --auto-scaling-group-name course-asg --force-delete || true

for _ in $(seq 1 40); do
  remaining=$(awsr autoscaling describe-auto-scaling-groups --auto-scaling-group-names course-asg \
    --query 'length(AutoScalingGroups)' --output text)
  [ "$remaining" = "0" ] && break
  echo "  waiting for the group to disappear ..."
  sleep 15
done

echo "Deleting the load balancer ..."
awsr elbv2 delete-load-balancer --load-balancer-arn "$LB_ARN" || true
awsr elbv2 wait load-balancers-deleted --load-balancer-arns "$LB_ARN" || true

echo "Deleting the target group ..."
for _ in $(seq 1 12); do
  if awsr elbv2 delete-target-group --target-group-arn "$TG_ARN" 2>/dev/null; then
    break
  fi
  echo "  target group still in use, retrying ..."
  sleep 10
done

echo "Deleting the launch template ..."
awsr ec2 delete-launch-template --launch-template-id "$LT_ID" > /dev/null || true

rm -f "$APP_STATE"
echo "Done. Now run the Class 32 delete-vpc.sh, then check nothing is left:"
echo "  aws ec2 describe-instances --region $REGION --filters Name=tag:Project,Values=devops-course Name=instance-state-name,Values=pending,running,stopping,stopped --query 'Reservations[].Instances[].InstanceId'"

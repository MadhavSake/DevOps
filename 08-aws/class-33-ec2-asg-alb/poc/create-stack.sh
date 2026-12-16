#!/usr/bin/env bash
# Creates a launch template, an Application Load Balancer, a target group, and an Auto Scaling group
# in the VPC from Class 32 (create-vpc.sh must have run first).
# COST: 2 x t3.micro instances plus 1 ALB bill by the hour. Run delete-stack.sh when you finish.
set -euo pipefail

VPC_STATE="$HOME/.devops-course/vpc.env"
APP_STATE="$HOME/.devops-course/app.env"
HERE="$(cd "$(dirname "$0")" && pwd)"

if [ ! -f "$VPC_STATE" ]; then
  echo "Run the Class 32 create-vpc.sh first." >&2
  exit 1
fi
if [ -f "$APP_STATE" ]; then
  echo "$APP_STATE exists. Run delete-stack.sh first." >&2
  exit 1
fi

# shellcheck disable=SC1090
source "$VPC_STATE"
awsr() { aws --region "$REGION" "$@"; }

echo "Account: $(aws sts get-caller-identity --query Account --output text)   Region: $REGION"

# latest Amazon Linux 2023 AMI from the public SSM parameter
AMI=$(awsr ssm get-parameters \
  --names /aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64 \
  --query 'Parameters[0].Value' --output text)
echo "AMI: $AMI"

USER_DATA=$(base64 -w0 "$HERE/user-data.sh")
LT_DATA=$(cat <<EOF
{
  "ImageId": "$AMI",
  "InstanceType": "t3.micro",
  "SecurityGroupIds": ["$APP_SG"],
  "UserData": "$USER_DATA",
  "MetadataOptions": { "HttpTokens": "required", "HttpEndpoint": "enabled" },
  "TagSpecifications": [
    { "ResourceType": "instance",
      "Tags": [ { "Key": "Name", "Value": "course-web" }, { "Key": "Project", "Value": "devops-course" } ] }
  ]
}
EOF
)

LT_ID=$(awsr ec2 create-launch-template --launch-template-name course-lt \
  --launch-template-data "$LT_DATA" \
  --tag-specifications 'ResourceType=launch-template,Tags=[{Key=Project,Value=devops-course}]' \
  --query LaunchTemplate.LaunchTemplateId --output text)
echo "Launch template: $LT_ID"

TG_ARN=$(awsr elbv2 create-target-group --name course-tg --protocol HTTP --port 80 \
  --vpc-id "$VPC_ID" --health-check-path / --health-check-interval-seconds 15 \
  --healthy-threshold-count 2 --unhealthy-threshold-count 2 \
  --tags Key=Project,Value=devops-course \
  --query 'TargetGroups[0].TargetGroupArn' --output text)
echo "Target group: $TG_ARN"

LB_ARN=$(awsr elbv2 create-load-balancer --name course-alb --type application --scheme internet-facing \
  --subnets "$PUB1" "$PUB2" --security-groups "$ALB_SG" \
  --tags Key=Project,Value=devops-course \
  --query 'LoadBalancers[0].LoadBalancerArn' --output text)
echo "Load balancer: $LB_ARN (waiting until it is active)"
awsr elbv2 wait load-balancer-available --load-balancer-arns "$LB_ARN"

awsr elbv2 create-listener --load-balancer-arn "$LB_ARN" --protocol HTTP --port 80 \
  --default-actions "Type=forward,TargetGroupArn=$TG_ARN" > /dev/null

DNS=$(awsr elbv2 describe-load-balancers --load-balancer-arns "$LB_ARN" \
  --query 'LoadBalancers[0].DNSName' --output text)

awsr autoscaling create-auto-scaling-group --auto-scaling-group-name course-asg \
  --launch-template 'LaunchTemplateName=course-lt,Version=$Latest' \
  --min-size 2 --max-size 4 --desired-capacity 2 \
  --vpc-zone-identifier "$PUB1,$PUB2" \
  --target-group-arns "$TG_ARN" \
  --health-check-type ELB --health-check-grace-period 120 \
  --tags "Key=Name,Value=course-web,PropagateAtLaunch=true" \
         "Key=Project,Value=devops-course,PropagateAtLaunch=true"

awsr autoscaling put-scaling-policy --auto-scaling-group-name course-asg \
  --policy-name cpu-50 --policy-type TargetTrackingScaling \
  --target-tracking-configuration '{"PredefinedMetricSpecification":{"PredefinedMetricType":"ASGAverageCPUUtilization"},"TargetValue":50.0}' \
  > /dev/null

cat > "$APP_STATE" <<EOF
LT_ID=$LT_ID
TG_ARN=$TG_ARN
LB_ARN=$LB_ARN
ALB_DNS=$DNS
EOF

echo
echo "Created. The instances need about 2 to 3 minutes to boot and pass health checks."
echo "Open:  http://$DNS/"

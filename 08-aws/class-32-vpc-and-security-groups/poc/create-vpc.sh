#!/usr/bin/env bash
# Creates a VPC with 2 public and 2 private subnets, an internet gateway, route tables,
# and three security groups (alb-sg, app-sg, db-sg).
# No NAT gateway, because it costs money by the hour. Everything is tagged Project=devops-course.
# The IDs are saved in ~/.devops-course/vpc.env, which delete-vpc.sh and Class 33 use.
set -euo pipefail

STATE_DIR="$HOME/.devops-course"
STATE_FILE="$STATE_DIR/vpc.env"
mkdir -p "$STATE_DIR"

if [ -f "$STATE_FILE" ]; then
  echo "State file $STATE_FILE already exists. Run delete-vpc.sh first." >&2
  exit 1
fi

REGION="${AWS_REGION:-${AWS_DEFAULT_REGION:-$(aws configure get region || true)}}"
if [ -z "$REGION" ]; then
  echo "Set AWS_REGION (for example: export AWS_REGION=ap-south-1)" >&2
  exit 1
fi

awsr() { aws --region "$REGION" "$@"; }
tag() { echo "ResourceType=$1,Tags=[{Key=Name,Value=$2},{Key=Project,Value=devops-course}]"; }

echo "Account: $(aws sts get-caller-identity --query Account --output text)   Region: $REGION"

VPC_ID=$(awsr ec2 create-vpc --cidr-block 10.0.0.0/16 \
  --tag-specifications "$(tag vpc course-vpc)" --query Vpc.VpcId --output text)
awsr ec2 modify-vpc-attribute --vpc-id "$VPC_ID" --enable-dns-hostnames '{"Value":true}'
echo "VPC: $VPC_ID"

read -r AZ1 AZ2 <<< "$(awsr ec2 describe-availability-zones \
  --filters Name=state,Values=available --query 'AvailabilityZones[0:2].ZoneName' --output text)"
echo "Availability zones: $AZ1 $AZ2"

mk_subnet() {
  awsr ec2 create-subnet --vpc-id "$VPC_ID" --cidr-block "$1" --availability-zone "$2" \
    --tag-specifications "$(tag subnet "$3")" --query Subnet.SubnetId --output text
}
PUB1=$(mk_subnet 10.0.1.0/24 "$AZ1" course-public-1)
PUB2=$(mk_subnet 10.0.2.0/24 "$AZ2" course-public-2)
PRIV1=$(mk_subnet 10.0.11.0/24 "$AZ1" course-private-1)
PRIV2=$(mk_subnet 10.0.12.0/24 "$AZ2" course-private-2)
awsr ec2 modify-subnet-attribute --subnet-id "$PUB1" --map-public-ip-on-launch
awsr ec2 modify-subnet-attribute --subnet-id "$PUB2" --map-public-ip-on-launch

IGW_ID=$(awsr ec2 create-internet-gateway --tag-specifications "$(tag internet-gateway course-igw)" \
  --query InternetGateway.InternetGatewayId --output text)
awsr ec2 attach-internet-gateway --vpc-id "$VPC_ID" --internet-gateway-id "$IGW_ID"

RT_PUB=$(awsr ec2 create-route-table --vpc-id "$VPC_ID" \
  --tag-specifications "$(tag route-table course-public-rt)" --query RouteTable.RouteTableId --output text)
awsr ec2 create-route --route-table-id "$RT_PUB" --destination-cidr-block 0.0.0.0/0 \
  --gateway-id "$IGW_ID" > /dev/null
RTA_PUB1=$(awsr ec2 associate-route-table --route-table-id "$RT_PUB" --subnet-id "$PUB1" \
  --query AssociationId --output text)
RTA_PUB2=$(awsr ec2 associate-route-table --route-table-id "$RT_PUB" --subnet-id "$PUB2" \
  --query AssociationId --output text)

RT_PRIV=$(awsr ec2 create-route-table --vpc-id "$VPC_ID" \
  --tag-specifications "$(tag route-table course-private-rt)" --query RouteTable.RouteTableId --output text)
RTA_PRIV1=$(awsr ec2 associate-route-table --route-table-id "$RT_PRIV" --subnet-id "$PRIV1" \
  --query AssociationId --output text)
RTA_PRIV2=$(awsr ec2 associate-route-table --route-table-id "$RT_PRIV" --subnet-id "$PRIV2" \
  --query AssociationId --output text)

mk_sg() {
  awsr ec2 create-security-group --group-name "$1" --description "$2" --vpc-id "$VPC_ID" \
    --tag-specifications "$(tag security-group "$1")" --query GroupId --output text
}
ALB_SG=$(mk_sg course-alb-sg "ALB: HTTP from the internet")
APP_SG=$(mk_sg course-app-sg "App tier: HTTP from the ALB only")
DB_SG=$(mk_sg course-db-sg "Database: PostgreSQL from the app tier only")

awsr ec2 authorize-security-group-ingress --group-id "$ALB_SG" --protocol tcp --port 80 \
  --cidr 0.0.0.0/0 > /dev/null
awsr ec2 authorize-security-group-ingress --group-id "$APP_SG" --protocol tcp --port 80 \
  --source-group "$ALB_SG" > /dev/null
awsr ec2 authorize-security-group-ingress --group-id "$DB_SG" --protocol tcp --port 5432 \
  --source-group "$APP_SG" > /dev/null

cat > "$STATE_FILE" <<EOF
REGION=$REGION
VPC_ID=$VPC_ID
IGW_ID=$IGW_ID
PUB1=$PUB1
PUB2=$PUB2
PRIV1=$PRIV1
PRIV2=$PRIV2
RT_PUB=$RT_PUB
RT_PRIV=$RT_PRIV
RTA_PUB1=$RTA_PUB1
RTA_PUB2=$RTA_PUB2
RTA_PRIV1=$RTA_PRIV1
RTA_PRIV2=$RTA_PRIV2
ALB_SG=$ALB_SG
APP_SG=$APP_SG
DB_SG=$DB_SG
EOF

echo
echo "Done. IDs saved in $STATE_FILE"
cat "$STATE_FILE"

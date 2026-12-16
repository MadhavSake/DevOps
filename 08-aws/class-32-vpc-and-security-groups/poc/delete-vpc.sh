#!/usr/bin/env bash
# Deletes everything that create-vpc.sh made, in the right order.
# Delete anything built on top of the VPC first (Class 33 stack, RDS), or this will fail.
set -euo pipefail

STATE_FILE="$HOME/.devops-course/vpc.env"
if [ ! -f "$STATE_FILE" ]; then
  echo "No state file at $STATE_FILE. Nothing to delete." >&2
  exit 1
fi

# shellcheck disable=SC1090
source "$STATE_FILE"
awsr() { aws --region "$REGION" "$@"; }
try() { "$@" || echo "  (skipped: $*)" >&2; }

echo "Deleting VPC $VPC_ID in $REGION ..."

# security groups: the database group refers to the app group, which refers to the ALB group
try awsr ec2 delete-security-group --group-id "$DB_SG"
try awsr ec2 delete-security-group --group-id "$APP_SG"
try awsr ec2 delete-security-group --group-id "$ALB_SG"

# route table associations, then route tables
for assoc in "$RTA_PUB1" "$RTA_PUB2" "$RTA_PRIV1" "$RTA_PRIV2"; do
  try awsr ec2 disassociate-route-table --association-id "$assoc"
done
try awsr ec2 delete-route-table --route-table-id "$RT_PUB"
try awsr ec2 delete-route-table --route-table-id "$RT_PRIV"

# subnets
for subnet in "$PUB1" "$PUB2" "$PRIV1" "$PRIV2"; do
  try awsr ec2 delete-subnet --subnet-id "$subnet"
done

# internet gateway, then the VPC
try awsr ec2 detach-internet-gateway --internet-gateway-id "$IGW_ID" --vpc-id "$VPC_ID"
try awsr ec2 delete-internet-gateway --internet-gateway-id "$IGW_ID"
try awsr ec2 delete-vpc --vpc-id "$VPC_ID"

rm -f "$STATE_FILE"
echo "Done. Check for leftovers:"
echo "  aws ec2 describe-vpcs --region $REGION --filters Name=tag:Project,Values=devops-course"

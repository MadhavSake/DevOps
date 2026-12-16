#!/usr/bin/env bash
# Usage: ./find-waste.sh [region ...]
# A read-only scan for common idle or forgotten resources. It changes nothing.
# Default region: AWS_REGION or your profile's region.
set -euo pipefail

if [ "$#" -gt 0 ]; then
  regions=("$@")
else
  regions=("${AWS_REGION:-${AWS_DEFAULT_REGION:-$(aws configure get region)}}")
fi

echo "Account: $(aws sts get-caller-identity --query Account --output text)"

for region in "${regions[@]}"; do
  echo
  echo "================ $region ================"
  awsr() { aws --region "$region" "$@"; }

  echo "-- Unattached EBS volumes (billing for storage, nothing uses them)"
  awsr ec2 describe-volumes --filters Name=status,Values=available \
    --query 'Volumes[].[VolumeId,Size,VolumeType,CreateTime]' --output text

  echo "-- Elastic IPs not associated with anything (billed)"
  awsr ec2 describe-addresses \
    --query 'Addresses[?AssociationId==`null`].[PublicIp,AllocationId]' --output text

  echo "-- NAT gateways (billed by the hour)"
  awsr ec2 describe-nat-gateways --filter Name=state,Values=available \
    --query 'NatGateways[].[NatGatewayId,VpcId,CreateTime]' --output text

  echo "-- Load balancers (billed by the hour)"
  awsr elbv2 describe-load-balancers \
    --query 'LoadBalancers[].[LoadBalancerName,Type,CreatedTime]' --output text

  echo "-- Running instances (name, type, launch time)"
  awsr ec2 describe-instances --filters Name=instance-state-name,Values=running \
    --query 'Reservations[].Instances[].[InstanceId,InstanceType,LaunchTime,Tags[?Key==`Name`]|[0].Value]' --output text

  echo "-- Stopped instances (their disks still bill)"
  awsr ec2 describe-instances --filters Name=instance-state-name,Values=stopped \
    --query 'Reservations[].Instances[].[InstanceId,InstanceType,Tags[?Key==`Name`]|[0].Value]' --output text

  echo "-- RDS instances"
  awsr rds describe-db-instances \
    --query 'DBInstances[].[DBInstanceIdentifier,DBInstanceClass,DBInstanceStatus,MultiAZ]' --output text

  echo "-- Snapshots you own (count by type)"
  awsr ec2 describe-snapshots --owner-ids self --query 'length(Snapshots)' --output text

  echo "-- Resources tagged Project=devops-course (should be empty after labs)"
  awsr resourcegroupstaggingapi get-resources --tag-filters Key=Project,Values=devops-course \
    --query 'ResourceTagMappingList[].ResourceARN' --output text
done

echo
echo "Done. Review each line. Delete only what you are sure you own and no longer need."

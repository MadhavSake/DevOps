#!/usr/bin/env bash
# Usage: ./assume-role.sh <role-arn> <command...>
# Runs a command with the temporary credentials of a role. Your own credentials stay unchanged.
# Example: ./assume-role.sh arn:aws:iam::123456789012:role/course-s3-reader aws s3 ls s3://my-bucket
set -euo pipefail

role_arn="${1:?usage: $0 <role-arn> <command...>}"
shift
if [ "$#" -eq 0 ]; then
  echo "usage: $0 <role-arn> <command...>" >&2
  exit 2
fi

read -r key secret token < <(aws sts assume-role \
  --role-arn "$role_arn" \
  --role-session-name "course-lab" \
  --duration-seconds 900 \
  --query 'Credentials.[AccessKeyId,SecretAccessKey,SessionToken]' \
  --output text)

AWS_ACCESS_KEY_ID="$key" AWS_SECRET_ACCESS_KEY="$secret" AWS_SESSION_TOKEN="$token" "$@"

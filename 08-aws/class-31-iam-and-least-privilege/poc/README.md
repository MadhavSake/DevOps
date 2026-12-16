# POC 31: A least-privilege role, assumed with temporary credentials

**Goal:** Create a role that can read one S3 bucket and nothing else, assume it, prove what it can and cannot do, and lint a bad policy.
**Time:** 30 min
**Track:**
- **AWS (recommended):** your own account. Cost: effectively free (IAM is free, a tiny bucket costs fractions of a cent). Run the cleanup.
- **Local (free):** Part E (policy linting) and the reading exercises. IAM enforcement is not real in mocks.

Files: [trust-policy.json](trust-policy.json), [s3-read-policy.json](s3-read-policy.json), [bad-policy.json](bad-policy.json), [assume-role.sh](assume-role.sh).

## Part A: prepare

```bash
aws sts get-caller-identity          # must not be the root user
export ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
export BUCKET=course-iam-lab-$ACCOUNT_ID
export REGION=<your-region>
echo "$ACCOUNT_ID $BUCKET $REGION"
```

Create a bucket and two objects (for `us-east-1` leave out the `--create-bucket-configuration` part):

```bash
aws s3api create-bucket --bucket $BUCKET --region $REGION \
  --create-bucket-configuration LocationConstraint=$REGION
echo "hello" > hello.txt
aws s3 cp hello.txt s3://$BUCKET/hello.txt
aws s3 cp hello.txt s3://$BUCKET/other/secret.txt
```

## Part B: create the role

1. Fill in the placeholders in copies of the JSON files:

   ```bash
   sed "s/ACCOUNT_ID/$ACCOUNT_ID/" trust-policy.json > trust.json
   sed "s/BUCKET_NAME/$BUCKET/g" s3-read-policy.json > permissions.json
   ```

2. Create the role and attach the policy as an inline policy:

   ```bash
   aws iam create-role --role-name course-s3-reader \
     --assume-role-policy-document file://trust.json \
     --tags Key=Project,Value=devops-course
   aws iam put-role-policy --role-name course-s3-reader \
     --policy-name read-one-bucket --policy-document file://permissions.json
   ROLE_ARN=$(aws iam get-role --role-name course-s3-reader --query Role.Arn --output text)
   echo $ROLE_ARN
   ```

   IAM changes can take a few seconds to take effect.

## Part C: assume the role and test it

```bash
chmod +x assume-role.sh
./assume-role.sh $ROLE_ARN aws sts get-caller-identity       # shows assumed-role/course-s3-reader
./assume-role.sh $ROLE_ARN aws s3 ls s3://$BUCKET/           # works
./assume-role.sh $ROLE_ARN aws s3 cp s3://$BUCKET/hello.txt - # works
./assume-role.sh $ROLE_ARN aws s3 cp hello.txt s3://$BUCKET/new.txt   # AccessDenied: no PutObject
./assume-role.sh $ROLE_ARN aws s3 ls                          # AccessDenied: no ListAllMyBuckets
./assume-role.sh $ROLE_ARN aws ec2 describe-instances         # AccessDenied: no EC2 permissions
```

Read each error. The message names the principal, the action, and the resource.

## Part D: use the policy simulator

```bash
aws iam simulate-principal-policy --policy-source-arn $ROLE_ARN \
  --action-names s3:GetObject s3:PutObject s3:DeleteObject \
  --resource-arns arn:aws:s3:::$BUCKET/hello.txt \
  --query 'EvaluationResults[].[EvalActionName,EvalDecision]' --output table
```

Expected: `GetObject` is `allowed`, `PutObject` and `DeleteObject` are `implicitDeny`.

## Part E: lint a bad policy (works locally too)

```bash
pip install parliament
parliament --file bad-policy.json
parliament --file permissions.json
```

Read the findings for `bad-policy.json`. Write down: which statement is the most dangerous, and why. Then rewrite it into the smallest policy that lets an app read objects under `reports/` in one bucket.

## Part F: tighten with a condition

Add a statement that denies every action on the bucket unless TLS is used:

```json
{
  "Sid": "DenyInsecureTransport",
  "Effect": "Deny",
  "Action": "s3:*",
  "Resource": ["arn:aws:s3:::BUCKET_NAME", "arn:aws:s3:::BUCKET_NAME/*"],
  "Condition": { "Bool": { "aws:SecureTransport": "false" } }
}
```

This one is normally a **bucket policy**. Think about why. (It protects the bucket for every principal, not only this role.)

## Verify

- The role can list and read objects in one bucket and fails on everything else.
- You know the difference between the trust policy and the permissions policy.
- The simulator confirms `allowed` and `implicitDeny` as expected.
- You can name two dangerous statements in `bad-policy.json`.

## Cleanup

```bash
aws iam delete-role-policy --role-name course-s3-reader --policy-name read-one-bucket
aws iam delete-role --role-name course-s3-reader
aws s3 rm s3://$BUCKET --recursive
aws s3api delete-bucket --bucket $BUCKET --region $REGION
rm -f hello.txt trust.json permissions.json
```

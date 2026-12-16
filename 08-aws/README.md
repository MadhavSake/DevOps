# 08. AWS

| Class | Topic |
|-------|-------|
| [31](class-31-iam-and-least-privilege/README.md) | IAM and least privilege |
| [32](class-32-vpc-and-security-groups/README.md) | VPC, subnets, and security groups |
| [33](class-33-ec2-asg-alb/README.md) | EC2, Auto Scaling, and the Application Load Balancer |
| [34](class-34-s3-and-rds/README.md) | S3 and RDS |
| [35](class-35-cost-and-finops/README.md) | Cost, Budgets, and FinOps (Week 7 wrap-up) |

## Rules for every AWS lab

1. **Never use the root user.** Use an IAM role or user with MFA (see Class 02).
2. **Set a budget alert first** (Class 02, and Class 35 has the CLI version).
3. **Tag everything** with `Project=devops-course`, so you can find and delete it.
4. **Run the cleanup** at the end of every POC. The labs that cost money say so at the top.
5. **No secrets in Git.** Scripts read credentials from your AWS profile, never from files in the repo.

## Free local option

Most commands in these labs also work against **moto**, a free mock of AWS that runs on your laptop:

```bash
pip install "moto[server]"
moto_server -p 5000 &
export AWS_ENDPOINT_URL=http://localhost:5000
export AWS_ACCESS_KEY_ID=test AWS_SECRET_ACCESS_KEY=test AWS_DEFAULT_REGION=us-east-1
aws s3 mb s3://demo-bucket
```

Moto is good for practicing the API calls (S3, IAM, EC2, VPC, and more). It does not run real servers or enforce real networking, so EC2, ASG, ALB, and RDS labs need a real account to see real behavior. Each class says what works locally.

Unset `AWS_ENDPOINT_URL` (and the test keys) when you go back to your real account. Always check which account you are using with `aws sts get-caller-identity`.

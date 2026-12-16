# Week 7 interview review

Answer each in 30 seconds out loud. Full answers are in each class's `interview-questions.md`.

## IAM ([Class 31](../08-aws/class-31-iam-and-least-privilege/interview-questions.md))

1. User vs role? How does IAM decide a request?
2. What are the two policies on a role?
3. An access key was committed to GitHub. What do you do?
4. How do you give GitHub Actions access to AWS without keys?
5. A role gets AccessDenied. How do you debug it?

## VPC ([Class 32](../08-aws/class-32-vpc-and-security-groups/interview-questions.md))

6. Public vs private subnet? Security group vs network ACL?
7. Design a VPC for a web app with a database.
8. An instance in a public subnet cannot reach the internet. What do you check?
9. The NAT gateway bill is very high. What do you do?

## EC2, ASG, ALB ([Class 33](../08-aws/class-33-ec2-asg-alb/interview-questions.md))

10. What does an Auto Scaling group do? ALB vs NLB?
11. Targets are unhealthy. Walk me through it.
12. How do you deploy a new version to an ASG without downtime?
13. Why require IMDSv2?

## S3 and RDS ([Class 34](../08-aws/class-34-s3-and-rds/interview-questions.md))

14. How do you secure an S3 bucket and an RDS database?
15. Multi-AZ vs read replica?
16. A bucket was made public by mistake. What do you do?
17. Plan disaster recovery for RDS and S3.

## Cost ([Class 35](../08-aws/class-35-cost-and-finops/interview-questions.md))

18. "Our AWS cost jumped 40 percent." What do you do?
19. How would you cut the cost of a dev and test environment by half?
20. When is a Savings Plan a bad idea?

## Self-score

| Score | Next step |
|-------|-----------|
| 16 to 20 answered clearly | Move on to Week 8 |
| 10 to 15 | Redo the practice tasks for the weak classes |
| Below 10 | Repeat the POCs, then retry |

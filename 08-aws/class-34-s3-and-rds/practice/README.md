# Practice: Class 34

## 🟢 Easy

1. What is the difference between an S3 bucket and an object? Is a "folder" real?
2. Name four S3 storage classes and when to use each.
3. What does Block Public Access do?
4. What is the difference between Multi-AZ and a read replica in RDS?

## 🟡 Medium

5. Write a lifecycle rule that moves `reports/` objects to Standard-IA after 30 days and deletes them after 400 days, and expires noncurrent versions after 14 days.
6. Create a presigned **upload** URL (`aws s3 presign` creates GET only, so use the SDK or `curl` with a presigned PUT from boto3). Describe why browsers upload directly to S3.
7. Write a bucket policy that allows only one IAM role to read the bucket and denies everyone else, including requests that do not use TLS.
8. Estimate the monthly cost of storing 500 GB in Standard, 2 million GET requests, and 50 GB of internet egress. Use the pricing page, and show the three line items.
9. List which RDS settings are chosen at creation and are hard to change later (encryption, engine, VPC, and so on).

## 🔴 Hard

10. Break-and-fix: `put-bucket-policy` fails with `Policy has invalid resource`. Find the mistake (bucket versus object ARN, or a wrong bucket name).
11. Break-and-fix: an app in a private subnet cannot reach S3. List the causes (no endpoint or NAT, no IAM permission, a bucket policy deny, wrong region) and how to check each.
12. Scenario: a bucket with versioning holds 4 TB, and most of it is old versions. Describe how to find the cause and reduce the cost safely.
13. Scenario: the production RDS database is lost. Describe how to restore from automated backups to a point in time, how long it takes, how the application switches over, and what you would test beforehand.

## Self-check

- I enable Block Public Access, encryption, and versioning, and I add lifecycle rules.
- I place databases in private subnets and allow only the app's security group.
- I have tested a restore.

Solutions: [solutions/README.md](solutions/README.md)

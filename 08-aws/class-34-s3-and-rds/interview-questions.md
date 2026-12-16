# Interview questions: Class 34 (S3 and RDS)

## 🟢 Basic

<details>
<summary>1. What is Amazon S3 and when would you use it?</summary>

An object store for any amount of data, with very high durability. Use it for files, logs, backups, static assets, data lakes, and Terraform state.
</details>

<details>
<summary>2. What are S3 storage classes?</summary>

Standard, Intelligent-Tiering, Standard-IA, One Zone-IA, and the Glacier classes. Colder classes cost less to store but have retrieval charges or delays. Lifecycle rules move objects between them.
</details>

<details>
<summary>3. What is RDS?</summary>

A managed relational database service. AWS handles the hardware, OS, patching, backups, and failover for engines such as PostgreSQL, MySQL, and Aurora.
</details>

<details>
<summary>4. Multi-AZ vs read replica?</summary>

Multi-AZ keeps a standby in another AZ for automatic failover (availability). A read replica is an asynchronous copy used to scale reads, and it can be promoted to a standalone database.
</details>

## 🟡 Practical

<details>
<summary>5. How do you secure an S3 bucket?</summary>

Block Public Access on, encryption (SSE-S3 or KMS), a bucket policy that requires TLS and limits principals, least-privilege IAM, versioning (and MFA delete where needed), access logging or CloudTrail data events, and CloudFront or presigned URLs for sharing.
</details>

<details>
<summary>6. How do you give a user temporary access to one private object?</summary>

A presigned URL, generated with credentials that have access to the object, with a short expiry.
</details>

<details>
<summary>7. How do you secure an RDS database?</summary>

Private subnets, `PubliclyAccessible = false`, a security group allowing only the app's security group, encryption at rest and TLS, credentials in Secrets Manager with rotation (or IAM authentication), backups, Multi-AZ, deletion protection, and least-privilege database users.
</details>

## 🔴 Scenario

<details>
<summary>8. An S3 bucket was made public by mistake and holds sensitive data. What do you do?</summary>

Turn on Block Public Access right away. Review the bucket policy and ACLs, check CloudTrail and S3 access logs to see who accessed the objects, assess the exposure, rotate any secrets stored in the bucket, notify the security team and follow the incident process, and add preventive controls (account-level Block Public Access, SCPs, AWS Config rules).

**Interviewer looks for:** stop the exposure first, then investigate and prevent.
</details>

<details>
<summary>9. The production database is slow and CPU is at 100 percent. What do you check?</summary>

Performance Insights (top SQL and wait events), slow query logs, missing indexes, connection counts, recent deployments, and instance sizing. Options: fix queries and indexes, add a read replica for reads, use a connection pooler such as RDS Proxy, or scale up the instance class. Add alarms.

**Interviewer looks for:** diagnosis before scaling up.
</details>

<details>
<summary>10. How do you plan disaster recovery for RDS and S3?</summary>

Define RPO and RTO. RDS: automated backups with point-in-time recovery, cross-region snapshot copies or replicas, Multi-AZ for AZ failures, and tested restore runbooks. S3: versioning, cross-region replication, and Object Lock for immutability. Rehearse the recovery.

**Interviewer looks for:** RPO and RTO, and tested restores.
</details>

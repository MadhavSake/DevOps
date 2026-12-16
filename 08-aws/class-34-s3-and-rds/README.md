# Class 34: S3 and RDS

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** Classes 31 and 32

Two services appear in almost every AWS architecture: **S3** for objects (files, logs, backups, static sites) and **RDS** for managed relational databases. This class covers the ideas, the security settings, and the costs.

## 1. Amazon S3

S3 stores **objects** (files plus metadata) in **buckets**. Names are globally unique. Data is highly durable (11 nines) and available across AZs.

| Concept | Meaning |
|---------|---------|
| **Bucket / key** | `s3://bucket/path/to/file.txt`. The key is the full name (folders are only a naming convention) |
| **Storage classes** | Standard, Intelligent-Tiering, Standard-IA, One Zone-IA, Glacier Instant, Flexible, and Deep Archive. Colder means cheaper to store and more expensive to read |
| **Versioning** | Keeps old versions of objects. Protects against deletes and overwrites |
| **Lifecycle rules** | Move objects to cheaper classes or delete them after N days |
| **Encryption** | SSE-S3 is on by default. SSE-KMS gives key control and audit |
| **Block Public Access** | Account and bucket settings that prevent public exposure. Keep it **on** |
| **Bucket policy** | A resource policy: who may use the bucket, and conditions such as TLS only |
| **Presigned URL** | A temporary link to one object, signed by your credentials |
| **Event notifications** | Trigger Lambda, SQS, or SNS when an object arrives |
| **Replication** | Copy to another bucket or region |

S3 is strongly consistent: after a write, the next read returns the new data.

### Costs to know

| Item | Notes |
|------|-------|
| Storage per GB-month | Depends on the class |
| Requests | Per 1,000 GET, PUT, LIST. Many small objects add up |
| Data transfer out to the internet | Charged. Transfer in is free, and same-region transfer to EC2 is free |
| Retrieval fees | For IA and Glacier classes |
| Old versions | Versioned buckets keep paying for old data unless a lifecycle rule expires them |

### Common patterns

- Static website or SPA: S3 + CloudFront (do not make the bucket public)
- Logs and backups: S3 with lifecycle rules to Glacier
- Terraform remote state: an S3 bucket with versioning and encryption (Week 9)
- Data lakes: S3 + Athena
- Uploads: the browser uploads directly with a presigned URL

### CLI

```bash
aws s3 mb s3://my-bucket
aws s3 cp file.txt s3://my-bucket/path/
aws s3 sync ./site s3://my-bucket/site --delete
aws s3 ls s3://my-bucket --recursive --human-readable --summarize
aws s3 presign s3://my-bucket/file.txt --expires-in 300
aws s3api put-bucket-versioning --bucket my-bucket --versioning-configuration Status=Enabled
```

## 2. Amazon RDS

RDS runs a managed relational database: PostgreSQL, MySQL, MariaDB, Oracle, SQL Server, or Aurora (AWS's cloud-native MySQL and PostgreSQL compatible engine). AWS handles the hardware, patching, backups, and failover. You manage the schema, queries, and sizing.

| Feature | Meaning |
|---------|---------|
| **Instance class** | CPU and memory, for example `db.t3.micro`, `db.m7g.large` |
| **Storage** | gp3 (general), io1 and io2 (high IOPS). Storage autoscaling is available |
| **Multi-AZ** | A standby copy in another AZ with automatic failover. For **availability** |
| **Read replica** | An asynchronous copy for read scaling. Not a failover by default |
| **Automated backups** | Daily backups and transaction logs, **point-in-time recovery** within the retention window |
| **Snapshots** | Manual backups that stay until you delete them |
| **Subnet group** | The private subnets the database may use |
| **Parameter group** | Engine settings |
| **Encryption** | At rest with KMS (choose at creation), and in transit with TLS |
| **Secrets** | RDS can manage the master password in Secrets Manager (and rotate it) |

Security basics:

- Put RDS in **private subnets**, with `PubliclyAccessible = false`.
- Allow the port (5432, 3306) **only from the app's security group**.
- Use IAM and Secrets Manager for credentials. Do not put passwords in Git or user data.
- Enable backups, encryption, and deletion protection for production.

### RDS vs Aurora vs DynamoDB

| Choose | When |
|--------|------|
| **RDS** | A standard relational database, familiar engines, simple operations |
| **Aurora** | Higher performance and availability needs, faster failover, read scaling |
| **DynamoDB** | Key-value access at huge scale, serverless, no SQL joins |

### Costs

Instance hours, storage and IOPS, backup storage beyond the free allowance, Multi-AZ (roughly doubles instance cost), and data transfer. A forgotten database is a classic bill surprise, so stop or delete lab databases.

## Real projects

- App in private subnets, database in data subnets, security groups chained (Class 32)
- Backups, snapshots, and restore tests are part of "production ready"
- S3 versioning plus lifecycle rules keeps cost and risk under control
- Presigned URLs for uploads and downloads avoid proxying large files through the app

## Common mistakes

| Mistake | Fix |
|---------|-----|
| A public bucket | Keep Block Public Access on. Use CloudFront or presigned URLs |
| Versioning without a lifecycle rule | Expire noncurrent versions |
| No TLS enforcement on a bucket | Add a deny policy for `aws:SecureTransport = false` |
| A public database | Private subnets, `--no-publicly-accessible`, SG from the app only |
| Single-AZ production database | Use Multi-AZ |
| Never testing a restore | Restore a snapshot on a schedule |
| Forgetting deletion protection | Turn it on in production |
| Many tiny files in S3 | Request charges and slow listings. Batch or compress |

## Recap

- S3: objects in buckets, versioning, lifecycle, encryption, and Block Public Access. Mind request and transfer costs.
- RDS: managed relational databases in private subnets, Multi-AZ for availability, backups for recovery.
- Secure both with policies, security groups, encryption, and least privilege.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)

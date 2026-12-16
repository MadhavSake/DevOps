# Solutions: Class 34

**1.** A bucket is the container with a globally unique name. An object is a file (the data plus metadata) stored under a key. Folders are not real: the key `docs/note.txt` is just a name that contains slashes, and the console shows a folder view of the prefixes.

**2.** Standard for frequently used data. Intelligent-Tiering when access patterns are unknown or change. Standard-IA for data read rarely but needed fast. Glacier Instant, Flexible, and Deep Archive for archives, with longer retrieval times and lower storage prices.

**3.** It blocks public ACLs and public bucket policies at the bucket or account level, so a mistake in a policy or ACL cannot expose data to the internet. Keep it on unless you have a reviewed reason.

**4.** Multi-AZ keeps a synchronous standby in another AZ and fails over automatically, for availability. A read replica is an asynchronous copy for scaling reads (and can be promoted manually), and it is not an automatic failover target in standard RDS.

**5.**
```json
{ "Rules": [
  { "ID": "reports", "Status": "Enabled", "Filter": { "Prefix": "reports/" },
    "Transitions": [ { "Days": 30, "StorageClass": "STANDARD_IA" } ],
    "Expiration": { "Days": 400 },
    "NoncurrentVersionExpiration": { "NoncurrentDays": 14 } }
]}
```

**6.** Python (boto3): `url = s3.generate_presigned_url("put_object", Params={"Bucket": b, "Key": k}, ExpiresIn=300)`, then `curl -X PUT --upload-file file.bin "$url"`. Browsers upload directly so large files do not pass through your servers, which saves bandwidth and compute, and the URL limits access to one object for a short time.

**7.** A bucket policy with an `Allow` for the role ARN on `s3:GetObject` and `s3:ListBucket`, plus a `Deny` for `aws:SecureTransport = false`. To deny others you can add a `Deny` with `StringNotEquals` on `aws:PrincipalArn` (listing the role and an admin role), because other principals in the same account are otherwise allowed by identity policies. Test with the policy simulator and keep an admin exception so you do not lock yourself out.

**8.** Check the current prices for your region. Example structure: storage 500 GB x price per GB-month, GET requests 2,000 x price per 1,000 requests, and 50 GB egress x price per GB (after the free allowance). Write each line and the total, and note that the data transfer is often the biggest surprise.

**9.** Fixed at creation: the engine, the VPC and subnet group (changing needs a restore or migration), storage encryption (changing needs a snapshot copy and restore), and the identifier. Changeable later: instance class, allocated storage (up only), backup retention, Multi-AZ, and parameters.

**10.** `Policy has invalid resource`: the Resource ARN has a wrong bucket name, or the statement mixes the bucket ARN and the object ARN for the wrong actions. `s3:ListBucket` needs `arn:aws:s3:::bucket`, and `s3:GetObject` needs `arn:aws:s3:::bucket/*`. Check the bucket name matches the real one (`aws s3 ls`).

**11.** (1) Route: a gateway endpoint for S3 in the private route table, or a NAT gateway. (2) The IAM role of the app allows the S3 actions. (3) A bucket policy denies the request (for example `aws:SourceVpce` or `aws:SourceIp`). (4) The region of the client matches the bucket (use `--region`). (5) KMS key permissions if the bucket uses SSE-KMS. Test with `aws s3 ls` from the instance and read the error.

**12.** Find the size per prefix and version type with `list-object-versions` queries, S3 Storage Lens, or an S3 Inventory report. If noncurrent versions dominate, add a lifecycle rule (`NoncurrentVersionExpiration`) for a few days to weeks, after checking retention requirements and backups. Clean up delete markers and incomplete multipart uploads too. Test the rule on a prefix first.

**13.** Restore creates a **new** instance: `aws rds restore-db-instance-to-point-in-time --source-db-instance-identifier prod --target-db-instance-identifier prod-restored --restore-time <time>`. It can take from several minutes to hours depending on size. Then point the application to the new endpoint (a DNS CNAME in Route 53 or updated config), check data, and replace the old one. Test it before an incident: run a restore drill on a schedule, record the duration, keep the runbook, and check cross-region backups for disaster recovery.

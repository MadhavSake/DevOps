# Hints: Class 34

- **Task 1:** S3 is a flat key-value store. Slashes in keys only look like folders in the console.
- **Task 2:** Standard (frequent access), Intelligent-Tiering (unknown patterns), Standard-IA (rare reads), Glacier classes (archive).
- **Task 5:** Use `Transitions`, `Expiration`, and `NoncurrentVersionExpiration` in one rule with `Filter.Prefix`.
- **Task 6:** With boto3: `s3.generate_presigned_url("put_object", Params={"Bucket":b,"Key":k}, ExpiresIn=300)`, then `curl -X PUT --upload-file file "$URL"`.
- **Task 7:** Use a `Deny` with `StringNotEquals` on `aws:PrincipalArn` plus a TLS-deny statement. Be careful not to lock yourself out (keep an admin exception).
- **Task 9:** Encryption at rest, the engine, and the VPC are fixed at creation. Instance class and storage size can change later.
- **Task 10:** `ListBucket` uses the bucket ARN. `GetObject` uses `bucket/*`.
- **Task 11:** Route to S3 (endpoint or NAT), IAM role policy, bucket policy conditions (`aws:SourceVpce`), and region.
- **Task 12:** `aws s3api list-object-versions` with `--query` for sizes. Use S3 Storage Lens or Inventory for large buckets.
- **Task 13:** `aws rds restore-db-instance-to-point-in-time` creates a **new** instance with a new endpoint.

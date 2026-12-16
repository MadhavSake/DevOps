# POC 34: Secure S3 bucket, and an RDS database

**Goal:** Create a private, versioned, encrypted S3 bucket with a lifecycle rule and a TLS-only policy, share one object with a presigned URL, and (optionally) create and delete a small RDS PostgreSQL database.
**Time:** 30 min
**Track:**
- **Local (free):** Parts A to D with **moto** or MinIO, and Part F (Postgres in Docker).
- **AWS:** Parts A to D cost fractions of a cent. **Part E (RDS) costs money by the hour**, roughly 2 to 3 US cents per hour for a `db.t3.micro` plus storage. Skip it, or do it quickly and delete it. Run the cleanup.

Files: [lifecycle.json](lifecycle.json), [bucket-policy-tls.json](bucket-policy-tls.json).

## Part A: a safe bucket

```bash
aws sts get-caller-identity
export ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
export REGION=<your-region>
export BUCKET=course-data-$ACCOUNT_ID

aws s3api create-bucket --bucket $BUCKET --region $REGION \
  --create-bucket-configuration LocationConstraint=$REGION     # omit this option for us-east-1
aws s3api put-public-access-block --bucket $BUCKET --public-access-block-configuration \
  BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true
aws s3api put-bucket-versioning --bucket $BUCKET --versioning-configuration Status=Enabled
aws s3api put-bucket-encryption --bucket $BUCKET --server-side-encryption-configuration \
  '{"Rules":[{"ApplyServerSideEncryptionByDefault":{"SSEAlgorithm":"AES256"}}]}'
aws s3api put-bucket-tagging --bucket $BUCKET --tagging 'TagSet=[{Key=Project,Value=devops-course}]'
```

Local with moto: `export AWS_ENDPOINT_URL=http://localhost:5000` (see the [AWS README](../../README.md)), and use any bucket name and `us-east-1`.

Check the settings:

```bash
aws s3api get-public-access-block --bucket $BUCKET
aws s3api get-bucket-versioning --bucket $BUCKET
aws s3api get-bucket-encryption --bucket $BUCKET
```

## Part B: objects and versions

```bash
echo "version 1" > note.txt
aws s3 cp note.txt s3://$BUCKET/docs/note.txt
echo "version 2" > note.txt
aws s3 cp note.txt s3://$BUCKET/docs/note.txt
aws s3api list-object-versions --bucket $BUCKET --prefix docs/note.txt \
  --query 'Versions[].[VersionId,IsLatest,LastModified]' --output table
aws s3 rm s3://$BUCKET/docs/note.txt                       # adds a delete marker
aws s3 ls s3://$BUCKET/docs/                               # looks deleted
aws s3api list-object-versions --bucket $BUCKET --prefix docs/note.txt \
  --query '{Versions:Versions[].VersionId,Markers:DeleteMarkers[].VersionId}'
```

Recover the old version by removing the delete marker:

```bash
MARKER=$(aws s3api list-object-versions --bucket $BUCKET --prefix docs/note.txt \
  --query 'DeleteMarkers[0].VersionId' --output text)
aws s3api delete-object --bucket $BUCKET --key docs/note.txt --version-id $MARKER
aws s3 cp s3://$BUCKET/docs/note.txt -                     # version 2 again
```

## Part C: lifecycle, TLS-only policy, presigned URL

```bash
aws s3api put-bucket-lifecycle-configuration --bucket $BUCKET --lifecycle-configuration file://lifecycle.json
aws s3api get-bucket-lifecycle-configuration --bucket $BUCKET --query 'Rules[].ID'

sed "s/BUCKET_NAME/$BUCKET/g" bucket-policy-tls.json > policy.json
aws s3api put-bucket-policy --bucket $BUCKET --policy file://policy.json
aws s3api get-bucket-policy --bucket $BUCKET --query Policy --output text

URL=$(aws s3 presign s3://$BUCKET/docs/note.txt --expires-in 120)
curl -s "$URL"                                             # works for 2 minutes
echo; curl -s -o /dev/null -w "without the signature: %{http_code}\n" "https://$BUCKET.s3.$REGION.amazonaws.com/docs/note.txt"
```

Expected: the presigned link returns the text, and the plain URL returns `403` (the bucket is private).

## Part D: sync a folder

```bash
mkdir -p site && echo "<h1>hi</h1>" > site/index.html && echo "body{}" > site/style.css
aws s3 sync site s3://$BUCKET/site/
echo "<h1>changed</h1>" > site/index.html
aws s3 sync site s3://$BUCKET/site/ --dryrun
aws s3 sync site s3://$BUCKET/site/
aws s3 ls s3://$BUCKET/ --recursive --human-readable --summarize
```

## Part E: RDS (AWS only, costs money)

Needs the VPC from [Class 32](../../class-32-vpc-and-security-groups/poc/README.md) (`create-vpc.sh`).

```bash
source ~/.devops-course/vpc.env
aws rds create-db-subnet-group --region $REGION --db-subnet-group-name course-db-subnets \
  --db-subnet-group-description "course private subnets" --subnet-ids $PRIV1 $PRIV2 \
  --tags Key=Project,Value=devops-course
aws rds create-db-instance --region $REGION --db-instance-identifier course-db \
  --db-instance-class db.t3.micro --engine postgres --allocated-storage 20 \
  --master-username dbadmin --manage-master-user-password \
  --db-subnet-group-name course-db-subnets --vpc-security-group-ids $DB_SG \
  --no-publicly-accessible --storage-encrypted --backup-retention-period 1 --no-multi-az \
  --tags Key=Project,Value=devops-course
aws rds wait db-instance-available --region $REGION --db-instance-identifier course-db      # about 5 to 10 minutes
aws rds describe-db-instances --region $REGION --db-instance-identifier course-db \
  --query 'DBInstances[0].[DBInstanceStatus,Endpoint.Address,PubliclyAccessible,StorageEncrypted,MultiAZ,MasterUserSecret.SecretArn]' --output text
```

Look at what you get: a private endpoint (it resolves only inside the VPC), encryption on, and the master password stored in Secrets Manager (`SecretArn`). You cannot connect from your laptop, which is the point.

Take a manual snapshot and read the backup settings:

```bash
aws rds create-db-snapshot --region $REGION --db-instance-identifier course-db --db-snapshot-identifier course-db-snap1
aws rds describe-db-snapshots --region $REGION --db-snapshot-identifier course-db-snap1 \
  --query 'DBSnapshots[0].[Status,SnapshotType]' --output text
```

**Delete it now:**

```bash
aws rds delete-db-instance --region $REGION --db-instance-identifier course-db \
  --skip-final-snapshot --delete-automated-backups
aws rds wait db-instance-deleted --region $REGION --db-instance-identifier course-db
aws rds delete-db-snapshot --region $REGION --db-snapshot-identifier course-db-snap1
aws rds delete-db-subnet-group --region $REGION --db-subnet-group-name course-db-subnets
```

## Part F: practice SQL and backups locally (free)

```bash
docker run -d --name pg -e POSTGRES_PASSWORD=devpass -p 5433:5432 -v pgdata:/var/lib/postgresql/data postgres:16
sleep 5
docker exec pg psql -U postgres -c "create table orders(id serial primary key, item text); insert into orders(item) values ('book'),('pen');"
docker exec pg pg_dump -U postgres postgres > backup.sql
docker exec pg psql -U postgres -c "drop table orders;"
docker exec -i pg psql -U postgres < backup.sql                 # restore
docker exec pg psql -U postgres -c "select * from orders;"
```

This is what an RDS snapshot restore does for you, at the engine level.

## Verify

- The bucket is private, versioned, encrypted, and has a lifecycle rule and a TLS-only policy.
- A deleted object came back by removing its delete marker.
- The plain URL returned `403` and the presigned URL worked.
- If you ran RDS: private endpoint, encrypted, secret in Secrets Manager, and you deleted everything.

## Cleanup

```bash
aws s3api delete-bucket-policy --bucket $BUCKET

# A versioned bucket must have every version and delete marker removed before it can be deleted.
pip install boto3
python3 - <<'PY'
import os
import boto3

bucket = boto3.resource("s3").Bucket(os.environ["BUCKET"])
bucket.object_versions.delete()
print("all versions and delete markers removed")
PY

aws s3api delete-bucket --bucket $BUCKET --region $REGION
rm -rf note.txt policy.json site backup.sql
docker rm -f pg; docker volume rm pgdata
```

Run `cd ../../class-32-vpc-and-security-groups/poc && ./delete-vpc.sh` when you are done with the VPC.

# Solutions: Class 40

**1.** Rehost: a VM moves to EC2 unchanged. Replatform: self-managed MySQL becomes RDS. Refactor: a monolith becomes services on EKS or Lambda. Repurchase: a self-hosted CRM becomes SaaS. Retire: switch off an unused tool. Retain: keep a system on-premises for now.

**2.** Assess (inventory and dependencies), plan (landing zone, waves, rollback), migrate (replicate data and workloads), cutover (switch traffic and verify), optimize (right-size, monitor, decommission the old system).

**3.** Application Migration Service (MGN) for servers, Database Migration Service (DMS) for databases, DataSync (or `aws s3 sync`) for files.

**4.** Resolvers cache DNS answers for the TTL. If the TTL is low, a switch (or a rollback) reaches users within seconds or minutes instead of hours.

**5.** The 10 unused: retire. The 40 web servers: rehost with MGN first, then replatform (containers or autoscaling) later. The 30 MySQL servers: replatform to RDS or Aurora with DMS. The 5 mainframe-linked systems: retain for a later wave, or until the mainframe is replaced.

**6.** 20 TB = 20 x 8 x 1000 Gb = 160,000 Gb. At 0.8 Gbps: 160,000 / 0.8 = 200,000 seconds, about 2.3 days of perfect transfer, and real throughput is lower. Choose Snowball when the link is slow, shared with production, the data is much larger, or the transfer would take weeks.

**7.**
```python
import subprocess, sys

TABLES = ["customers", "orders"]

def count(service, table):
    out = subprocess.run(
        ["docker", "compose", "exec", "-T", service, "psql", "-U", "postgres", "-d", "shop", "-tAc",
         f"SELECT count(*) FROM {table}"],
        capture_output=True, text=True, check=True).stdout.strip()
    return int(out)

bad = 0
for table in TABLES:
    a, b = count("onprem-db", table), count("cloud-db", table)
    print(f"{table}: source={a} target={b}", "OK" if a == b else "MISMATCH")
    bad += a != b
sys.exit(1 if bad else 0)
```
The table names come from your own constant list, never from user input.

**8.**
```bash
cd uploads
find . -type f | while read -r f; do
  local_md5=$(md5sum "$f" | cut -d' ' -f1)
  remote_etag=$(aws s3api head-object --bucket "$BUCKET" --key "uploads/${f#./}" --query ETag --output text | tr -d '"')
  [ "$local_md5" = "$remote_etag" ] || echo "DIFFERENT: $f"
done
```
This works for objects uploaded in one part. Multipart uploads have a different ETag, so use a stored checksum (`--checksum-algorithm SHA256`) for large files.

**9.**
```bash
aws route53 change-resource-record-sets --hosted-zone-id Z123 --change-batch '{
  "Changes": [
    {"Action":"UPSERT","ResourceRecordSet":{"Name":"app.example.com","Type":"CNAME","SetIdentifier":"onprem","Weight":90,"TTL":60,"ResourceRecords":[{"Value":"old.example.com"}]}},
    {"Action":"UPSERT","ResourceRecordSet":{"Name":"app.example.com","Type":"CNAME","SetIdentifier":"cloud","Weight":10,"TTL":60,"ResourceRecords":[{"Value":"new-alb-123.region.elb.amazonaws.com"}]}}
  ]}'
```

**10.** Find it earlier with discovery (network flow logs and connection logs on the old database showing which hosts connect), a configuration search for IP addresses in all repos, and a rehearsal that checks the old database receives no writes. Fix: replace the hard-coded address with a DNS name or config value, redeploy, and verify with connection logs. In the meantime, make the old database read-only to surface such clients quickly.

**11.** Compare the error types and which requests fail (new environment only?). Check logs, dependencies, config, and capacity. Apply the pre-agreed trigger: if the error rate stays above the threshold for the agreed time, the cutover owner decides to roll back, with the on-call lead. Roll back with one action (weights back to 100-0), confirm recovery, then investigate offline.

**12.** Create the target RDS. Run a DMS task with full load and ongoing replication (CDC). Monitor `CDCLatencySource` and `CDCLatencyTarget`, and validation results. In the window: stop writes to the source (maintenance mode), wait until lag is zero, run final validation, switch the application connection string (or DNS) to the target, and run smoke tests. Rollback: point the app back to the source, which is untouched and still has all data up to the stop point (and if writes were already made to the target, reverse replication or a reconciliation plan is needed).

**13.** Check: oversized instances (right-size), always-on dev and test (schedule), NAT gateway and cross-AZ data transfer (endpoints), idle load balancers and volumes, duplicated environments still running on both sides, no Savings Plans or Spot, storage tiers and log retention, and licensing (Bring Your Own License). Use Cost Explorer and tags to find the largest lines, fix them, and set budgets.

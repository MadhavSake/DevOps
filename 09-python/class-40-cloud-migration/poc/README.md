# POC 40: Simulate a migration on your laptop

**Goal:** Move a database and a folder of files to a "cloud" side, verify them, then shift traffic gradually with a rollback.
**Time:** 35 min
**Track:**
- **Local (free):** everything, with Docker and **moto** (a mock S3). Cost: none.
- **AWS (optional):** use a real bucket for the file sync and a real RDS (Class 34, paid) in place of the second Postgres.

Files: [compose.yaml](compose.yaml), [seed.sql](seed.sql), [migrate-data.sh](migrate-data.sh), [make-uploads.sh](make-uploads.sh), [shift.sh](shift.sh), the `router/*.conf` files, and [cutover-checklist.md](cutover-checklist.md).

## Part A: start the "data center" and the "cloud"

```bash
cd 09-python/class-40-cloud-migration/poc
chmod +x *.sh
cp router/router-100-0.conf router/active.conf
docker compose up -d
docker compose ps
```

Expected: `onprem-db` (seeded with 50 customers and 500 orders), `cloud-db` (empty), the two web servers, and the router on port 8088.

```bash
for i in 1 2 3 4 5 6; do curl -s localhost:8088 | grep h1; done       # all ON-PREM
docker compose exec -T onprem-db psql -U postgres -d shop -c "select count(*) from orders"
docker compose exec -T cloud-db  psql -U postgres -d shop -c "\dt"     # no tables yet
```

## Part B: assess (write it down)

Answer in `migration-plan.md`:

1. Which of the 6 Rs fits "the database" here? (Replatform: self-managed Postgres to RDS.)
2. Which fits "the web servers"? (Rehost or refactor.)
3. What are the dependencies? (The web tier reads the database and the uploads folder.)
4. What is the cutover strategy? (Gradual traffic shift.)
5. What is the rollback plan? (`./shift.sh 100-0` and keep the old database.)

## Part C: migrate the data

Start the mock S3 and make sample files:

```bash
pip install "moto[server]"             # if needed
moto_server -p 5000 &
export AWS_ENDPOINT_URL=http://localhost:5000 AWS_ACCESS_KEY_ID=test AWS_SECRET_ACCESS_KEY=test AWS_DEFAULT_REGION=us-east-1
aws s3 mb s3://migration-demo
./make-uploads.sh
BUCKET=migration-demo ./migrate-data.sh
```

Expected: matching row counts (50 customers and 500 orders), the same `sum(amount)`, 20 local files and 20 remote objects, and `All checks passed`.

The script restores into an **empty** target, so run it only once per fresh start. To run it again, reset the cloud side first: `docker compose down -v && docker compose up -d` (this also recreates the source from `seed.sql`).

Test the verification step: after a successful run, delete one remote object and one cloud row, then compare counts by hand:

```bash
aws s3 rm s3://migration-demo/uploads/invoices/inv-1.txt
docker compose exec -T cloud-db psql -U postgres -d shop -c "delete from orders where id = 1"
aws s3 ls s3://migration-demo/uploads/ --recursive | wc -l                                  # 19, not 20
docker compose exec -T cloud-db psql -U postgres -d shop -tAc "select count(*) from orders" # 499, not 500
```

These are the mismatches your verification must catch before a cutover. In a real migration you always **verify before you switch traffic**.

## Part D: the gradual cutover

```bash
./shift.sh 90-10
for i in $(seq 1 20); do curl -s localhost:8088 | grep -o "ON-PREM\|CLOUD"; done | sort | uniq -c
./shift.sh 50-50
for i in $(seq 1 20); do curl -s localhost:8088 | grep -o "ON-PREM\|CLOUD"; done | sort | uniq -c
./shift.sh 0-100
for i in $(seq 1 6); do curl -s localhost:8088 | grep -o "ON-PREM\|CLOUD"; done | sort | uniq -c
```

Expected: about 90 percent ON-PREM at the first step, about half at the second, and only CLOUD at the end. This is what Route 53 weighted records or an ALB weighted target group do in AWS.

## Part E: rollback drill

```bash
./shift.sh 100-0
curl -s localhost:8088 | grep h1                 # ON-PREM again
```

Write down how long the rollback took and what data written to the cloud side would be lost or need reconciliation.

## Part F: the checklist

Fill in [cutover-checklist.md](cutover-checklist.md) for this migration: names, owners, rollback triggers (for example error rate above 2 percent for 5 minutes), and success criteria.

## Part G: in AWS, how would each piece be done? (write a table)

| Piece | This POC | In AWS |
|-------|----------|--------|
| Database | `pg_dump` into a second Postgres | DMS full load plus CDC into RDS, or a snapshot restore |
| Files | `aws s3 sync` | DataSync or `s3 sync` |
| Web servers | A second nginx | MGN to EC2, or containers on EKS |
| Traffic shift | nginx weights | Route 53 weighted records or an ALB weighted target group |
| Verification | Row counts and a sum | The same, plus application smoke tests |
| Rollback | `./shift.sh 100-0` | Change weights back, keep the old DB until proven |

## Verify

- Row counts and the sum matched, and file counts matched.
- You moved traffic from 100-0 to 0-100 and back.
- Your plan names a strategy, a rollback trigger, and a verification step.

## Cleanup

```bash
docker compose down -v
kill %1 2>/dev/null
unset AWS_ENDPOINT_URL AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY AWS_DEFAULT_REGION
rm -rf uploads router/active.conf
```

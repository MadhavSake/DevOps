#!/usr/bin/env bash
# Migrates the "on-prem" Postgres database and the uploads folder to the "cloud" side, then verifies.
#   database: pg_dump from onprem-db into cloud-db (stand-in for RDS)
#   files:    aws s3 sync ./uploads to s3://$BUCKET/uploads/ (a real bucket, or moto/MinIO through AWS_ENDPOINT_URL)
# Usage: BUCKET=my-bucket ./migrate-data.sh
set -euo pipefail

BUCKET="${BUCKET:?set BUCKET, for example: BUCKET=migration-demo ./migrate-data.sh}"
UPLOADS="${UPLOADS:-uploads}"

count_rows() {  # service table
  docker compose exec -T "$1" psql -U postgres -d shop -tAc "SELECT count(*) FROM $2"
}

echo "== 1. Row counts on the source"
src_customers=$(count_rows onprem-db customers)
src_orders=$(count_rows onprem-db orders)
echo "customers=$src_customers orders=$src_orders"

echo "== 2. Copy the database (dump and restore)"
docker compose exec -T onprem-db pg_dump -U postgres -d shop --no-owner \
  | docker compose exec -T cloud-db psql -U postgres -d shop -v ON_ERROR_STOP=1 -q

echo "== 3. Verify the database"
dst_customers=$(count_rows cloud-db customers)
dst_orders=$(count_rows cloud-db orders)
echo "customers=$dst_customers orders=$dst_orders"
if [ "$src_customers" != "$dst_customers" ] || [ "$src_orders" != "$dst_orders" ]; then
  echo "MISMATCH between source and target. Do not cut over." >&2
  exit 1
fi
src_sum=$(docker compose exec -T onprem-db psql -U postgres -d shop -tAc "SELECT sum(amount) FROM orders")
dst_sum=$(docker compose exec -T cloud-db psql -U postgres -d shop -tAc "SELECT sum(amount) FROM orders")
echo "sum(amount): source=$src_sum target=$dst_sum"
[ "$src_sum" = "$dst_sum" ] || { echo "Checksum-style comparison failed." >&2; exit 1; }

echo "== 4. Copy the files"
if [ ! -d "$UPLOADS" ]; then
  echo "No $UPLOADS folder. Run ./make-uploads.sh first." >&2
  exit 2
fi
aws s3 sync "$UPLOADS" "s3://$BUCKET/uploads/" --only-show-errors

echo "== 5. Verify the files"
local_count=$(find "$UPLOADS" -type f | wc -l | tr -d ' ')
remote_count=$(aws s3 ls "s3://$BUCKET/uploads/" --recursive | wc -l | tr -d ' ')
echo "local files=$local_count remote objects=$remote_count"
[ "$local_count" = "$remote_count" ] || { echo "File count mismatch." >&2; exit 1; }

echo "All checks passed. The data is ready for cutover."

# Hints: Class 40

- **Task 1:** Rehost, replatform, refactor, repurchase, retire, retain.
- **Task 3:** MGN for servers, DMS for databases, DataSync (or `s3 sync`) for files.
- **Task 4:** DNS caches answers for the TTL. A low TTL makes the switch (and a rollback) take effect quickly.
- **Task 5:** Retire the unused, rehost or replatform the web servers, replatform the MySQL to RDS or Aurora, retain the mainframe-bound systems for a later wave.
- **Task 6:** 20 TB is 160,000 Gb. At 0.8 Gbps that is about 200,000 seconds, a bit over 2 days of perfect transfer. Real transfers are slower.
- **Task 7:** `SELECT count(*) FROM table` on both sides. Never build SQL from untrusted input. Table names here come from your own list.
- **Task 8:** The ETag of a single-part upload is the MD5 of the content, in quotes.
- **Task 9:** `aws route53 change-resource-record-sets` with two records that have `SetIdentifier` and `Weight` (10 and 90).
- **Task 10:** Flow logs and connection logs show who still connects to the old database.
- **Task 12:** DMS does a full load, then keeps applying changes. Cut over when the lag is near zero.
- **Task 13:** Compare sizing, data transfer, and commitment discounts before blaming the cloud.

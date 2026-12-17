# Practice: Class 40

## 🟢 Easy

1. List the 6 Rs with one example each.
2. Name the five migration phases and one task in each.
3. Which AWS service migrates servers, which migrates databases, and which moves files?
4. Why do you lower the DNS TTL before a cutover?

## 🟡 Medium

5. A company has 120 servers: 10 are unused, 40 are standard web servers, 30 run a self-managed MySQL, and 5 are old mainframe-connected systems. Suggest an R for each group.
6. Calculate how long it takes to copy 20 TB over a 1 Gbps link at 80 percent usage. When would you choose Snowball instead?
7. Write a Python script `verify_migration.py` that connects to two Postgres databases (use `psycopg2` or `subprocess` with `psql`), compares row counts for a list of tables, and exits 1 on any mismatch.
8. Add a verification of file checksums to `migrate-data.sh`: compare `md5sum` of local files with the S3 ETags (valid for non-multipart uploads) and report differences.
9. Write the Route 53 weighted-record commands (or a Terraform snippet) that would move 10 percent of traffic to the new environment.

## 🔴 Hard

10. Break-and-fix: after cutover, writes still go to the old database because a hard-coded IP address remained in one application's config. List how you would have found this earlier (discovery, network flow logs, a rehearsal) and the fix.
11. Break-and-fix: the new environment shows 3 percent errors at the 50 percent step. Write the decision process: what do you check, who decides, and when do you roll back?
12. Scenario: near-zero downtime for a 2 TB database. Design the migration with DMS (full load plus CDC), what you monitor (replication lag), the final steps (stop writes, wait for lag zero, switch), and the rollback.
13. Scenario: after the migration the monthly bill is 30 percent higher than on-premises. List what you check (oversized instances, NAT and data transfer, idle resources, no commitments) and what you change.

## Self-check

- I can pick an R and a cutover strategy and justify them.
- Every migration plan of mine has verification, a rollback trigger, and a rollback action.
- I know which AWS tool fits servers, databases, and files.

Solutions: [solutions/README.md](solutions/README.md)

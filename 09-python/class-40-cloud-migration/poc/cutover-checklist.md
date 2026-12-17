# Cutover checklist (template)

Copy this for each application. Fill in names, owners, and times. Keep it in the repo with the runbook.

## Before the migration window (days before)

- [ ] Inventory and dependencies are documented and reviewed
- [ ] Landing zone ready: accounts, VPC, IAM, logging, backups
- [ ] Target environment built from code (Terraform) and tested
- [ ] DNS TTL lowered (for example to 60 seconds) at least one TTL period in advance
- [ ] Data replication running, and lag is monitored
- [ ] A rehearsal (dry run) completed, with timings recorded
- [ ] Rollback plan written, and rehearsed
- [ ] Owners and on-call people confirmed, and a communication plan sent
- [ ] Success criteria agreed (error rate, latency, data checks)
- [ ] Monitoring and alerts live on the new environment

## Cutover day

- [ ] Announce the start of the window
- [ ] Freeze changes on the old system (or put it in read-only mode)
- [ ] Final data sync done
- [ ] Verify data: row counts, checksums, and a sample of records
- [ ] Smoke tests pass on the new environment
- [ ] Shift traffic in steps: 10 percent, then 50 percent, then 100 percent
- [ ] After each step: error rate, latency, and business metrics checked for N minutes
- [ ] Go or no-go decision recorded with the time and the person

## Rollback triggers (decide in advance)

- [ ] Error rate above ______ percent for ______ minutes
- [ ] Data mismatch found
- [ ] Latency above ______ ms at the 95th percentile
- [ ] Any security finding rated high

## Rollback steps

1. Shift traffic back to the old environment (one command: `./shift.sh 100-0`)
2. Confirm the old system is healthy
3. Decide how to reconcile data written in the new environment
4. Announce the rollback and open a review

## After the cutover

- [ ] Old environment kept (read-only) for the agreed period
- [ ] DNS TTL raised again
- [ ] Costs checked and budgets updated
- [ ] Right-sizing and optimization tasks created
- [ ] Documentation and runbooks updated
- [ ] Old environment decommissioned after sign-off
- [ ] Lessons learned recorded

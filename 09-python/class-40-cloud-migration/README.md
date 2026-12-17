# Class 40: Cloud Migration

**Time:** 60 min (20 explanation, 35 POC, 5 interview)
**Prerequisites:** Weeks 1 to 7, especially [Class 32](../../08-aws/class-32-vpc-and-security-groups/README.md), [Class 34](../../08-aws/class-34-s3-and-rds/README.md), and [Class 38](../class-38-boto3-s3/README.md)

"How would you move this on-premises application to AWS?" is a common design question. This class gives you a structure: the strategies (the 6 Rs), the phases, the tools, and a safe cutover with rollback. The POC simulates a migration on your laptop: a database, files, and a gradual traffic shift.

## 1. Why companies migrate

Cost (replace hardware and data centers), speed (provision in minutes), reliability (multiple AZs), new capabilities (managed services, AI), and end of life for old hardware or contracts.

## 2. The 6 Rs (migration strategies)

| Strategy | Meaning | Effort | Example |
|----------|---------|--------|---------|
| **Rehost** (lift and shift) | Move as is | Low | A VM moves to EC2 with Application Migration Service |
| **Replatform** (lift, tinker, shift) | Small changes for a managed service | Medium | A self-managed MySQL moves to RDS |
| **Refactor** (re-architect) | Redesign for cloud-native | High | A monolith becomes services on EKS or Lambda |
| **Repurchase** | Replace with SaaS | Medium | A self-hosted CRM becomes a SaaS product |
| **Retire** | Switch it off | Low | An unused internal tool |
| **Retain** | Keep where it is for now | None | A system with legal limits or a pending retirement |

Many teams also say **Relocate** (move to the cloud without changes, for example VMware Cloud on AWS). Most projects use a mix: rehost to move fast, then replatform and refactor over time.

## 3. Phases

```
Assess -> Plan -> Migrate -> Cutover -> Optimize
```

| Phase | What you do |
|-------|-------------|
| **Assess** | Inventory servers, apps, and dependencies. Measure usage. Choose a strategy per app. Estimate cost. Find risks (licenses, latency, compliance) |
| **Plan** | Landing zone (accounts, network, IAM, logging), wave plan (which apps move first), runbooks, rollback plan, communication, success criteria |
| **Migrate** | Move data and workloads. Replicate continuously until cutover |
| **Cutover** | Switch traffic, verify, keep the old system ready for rollback |
| **Optimize** | Right-size, add monitoring and autoscaling, shut down the old environment, update documentation |

Start with **a small, low-risk app** as a pilot to learn and fix the process, then migrate in waves.

## 4. AWS tools

| Tool | Use |
|------|-----|
| **Application Discovery Service**, Migration Hub | Inventory and track |
| **Application Migration Service (MGN)** | Continuous block-level replication of servers to EC2 for rehosting |
| **Database Migration Service (DMS)** and **Schema Conversion Tool** | Migrate databases with ongoing replication (CDC), including across engines |
| **DataSync, Transfer Family, Snowball** | Move files and large data sets (network or physical device) |
| **Direct Connect, Site-to-Site VPN** | Private connectivity between your data center and AWS |
| **Landing Zone / Control Tower** | A governed multi-account base |
| **Route 53** | DNS and weighted routing for gradual cutover |

## 5. Moving data

| Data | Approach |
|------|----------|
| **Database, small and downtime allowed** | Dump and restore (`pg_dump`, `mysqldump`) during a maintenance window |
| **Database, large or near-zero downtime** | DMS with full load plus continuous replication (CDC), then cut over when lag is near zero |
| **Files** | `aws s3 sync` or DataSync. Verify counts, sizes, and checksums |
| **Huge data** | Snowball or a Direct Connect link. Calculate the transfer time: size divided by bandwidth |
| **Servers** | MGN replicates disks, then you launch test instances before cutover |

Always verify: row counts, checksums, and application tests on the new copy before you switch.

## 6. Cutover strategies

| Strategy | How | Risk |
|----------|-----|------|
| **Big bang** | Stop the old system, final sync, start the new one | Downtime, a bigger blast radius |
| **Phased** | Move one app or customer group at a time | Longer, more coordination |
| **Parallel run** | Both run for a while and are compared | Cost and data sync complexity |
| **Gradual traffic shift** | Weighted DNS or a load balancer sends 10, then 50, then 100 percent to the new system | Needs data to be in sync or shared |

A good cutover has: a **freeze** on changes, a **final sync**, a **checklist**, **health checks and monitoring** on both sides, a decision **time limit**, and a tested **rollback** (switch traffic back, with a plan for data written in the meantime).

## 7. Risks and how to reduce them

| Risk | Mitigation |
|------|------------|
| Hidden dependencies (a forgotten cron job or a hard-coded IP) | Discovery tooling, network flow analysis, and interviews |
| Latency between on-premises and cloud pieces during the move | Move tightly coupled apps together |
| Data loss or corruption | Verify with checksums, take backups, rehearse |
| Downtime | Replication, gradual shift, off-hours windows |
| Security and compliance gaps | Landing zone, IAM, encryption, logging from day one |
| Surprise costs | Cost estimate, budgets, tags, right-sizing after the move |
| Skills gap | Training and pilots |

## 8. Rollback

Plan it before you start:

- Keep the old environment **running and in sync** until the new one is proven.
- Define clear rollback triggers (error rate above X, data mismatch).
- Make the rollback a **single, tested action** (switch DNS or weights back).
- Decide what happens to data written during the failed window.

## Real projects

- A wave plan, a runbook, and a cutover checklist for each application
- Database migrations with replication and a verified switchover
- Weighted routing in Route 53 or an ALB for gradual traffic shift
- A post-migration optimization phase that cuts cost by 20 to 40 percent

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Lift and shift everything and never optimize | Plan an optimization phase |
| No rollback plan | Keep the old system until proven, and rehearse |
| Skipping discovery | Map dependencies first |
| Migrating the riskiest app first | Pilot with a low-risk app |
| No data verification | Compare counts and checksums |
| Forgetting DNS TTL | Lower the TTL days before cutover |
| No landing zone | Set up accounts, network, and IAM first |

## Recap

- The 6 Rs: rehost, replatform, refactor, repurchase, retire, retain.
- Phases: assess, plan, migrate, cutover, optimize.
- Use MGN for servers, DMS for databases, DataSync or `s3 sync` for files, Route 53 for traffic shift.
- Verify the data, shift gradually, and always have a rollback.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)

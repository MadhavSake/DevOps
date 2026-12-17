# Interview questions: Class 40 (Cloud migration)

## 🟢 Basic

<details>
<summary>1. What are the 6 Rs of cloud migration?</summary>

Rehost (lift and shift), replatform, refactor, repurchase, retire, and retain. Some lists add relocate.
</details>

<details>
<summary>2. What are the phases of a migration?</summary>

Assess, plan, migrate, cutover, and optimize.
</details>

<details>
<summary>3. Which AWS services help with migration?</summary>

Application Migration Service for servers, Database Migration Service for databases, DataSync, Transfer Family, and Snowball for data, Migration Hub for tracking, Control Tower for the landing zone, and Direct Connect or VPN for connectivity.
</details>

<details>
<summary>4. What is lift and shift and when is it a good idea?</summary>

Moving an application without changes. It is fast and low risk, so it is good for deadlines (a data center closing) and as a first step. It does not use cloud benefits fully, so plan optimization afterward.
</details>

## 🟡 Practical

<details>
<summary>5. How do you migrate a database with minimal downtime?</summary>

Use DMS with a full load followed by continuous replication (CDC). When the lag is near zero, stop writes to the source, wait for the lag to reach zero, validate, and switch the application to the target. Keep the source for rollback.
</details>

<details>
<summary>6. How do you make a cutover safe?</summary>

Rehearse, lower the DNS TTL, keep the old system running and in sync, shift traffic gradually (weighted records), monitor error rate and latency at each step, define rollback triggers in advance, and make rollback a single tested action.
</details>

<details>
<summary>7. How do you verify that the data was migrated correctly?</summary>

Compare row counts and aggregates, checksums for files and tables, sample records, and run application smoke tests on the new environment before the cutover. DMS also has data validation.
</details>

## 🔴 Scenario

<details>
<summary>8. You have 6 weeks to move 200 servers out of a data center that closes. What is your approach?</summary>

Run discovery and group the servers by application and dependency into waves. Set up the landing zone first. Retire the unused ones, rehost most with MGN (fast), and replatform the databases where easy. Pilot with a low-risk wave, rehearse cutovers, and keep rollback plans. Add connectivity (Direct Connect or VPN) early. Optimize after the move, because the deadline decides the strategy.

**Interviewer looks for:** waves, a pilot, the landing zone, and a plan to optimize later.
</details>

<details>
<summary>9. Right after cutover, the application is slow. What do you check?</summary>

Latency between components that moved at different times (for example the app in AWS and the database still on-premises), network paths and bandwidth, instance sizing, database parameters and indexes, caches that are cold, DNS and connection settings, and monitoring baselines from before the move.
</details>

<details>
<summary>10. What goes into a rollback plan?</summary>

Clear triggers, the owner of the decision, a single tested action (for example switching weights back), the old environment kept healthy and in sync, a plan for data written during the failed window, communication steps, and a time limit after which the old system is retired.

**Interviewer looks for:** a tested rollback with data reconciliation.
</details>

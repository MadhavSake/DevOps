# POC 35: Budget, waste scan, and a cost estimate (Week 7 project)

**Goal:** Put a budget in place, scan your account for idle resources, and write the Week 7 architecture document with a cost estimate.
**Time:** 30 to 40 min
**Track:**
- **AWS:** budgets are free for the first two (action-enabled budgets cost extra, plain cost budgets have a free allowance, check the [Budgets pricing](https://aws.amazon.com/aws-cost-management/aws-budgets/pricing/)). The Cost Explorer **API** costs about one US cent per request, so use the console for exploring, and the CLI only a few times.
- **Local (free):** Parts C and D (estimate and documentation).

Files: [budget.json](budget.json), [notifications.json](notifications.json), [find-waste.sh](find-waste.sh), [cost-estimate.py](cost-estimate.py).

## Part A: a monthly budget with alerts

```bash
aws sts get-caller-identity
export ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
sed "s/YOUR_EMAIL/you@example.com/g" notifications.json > notifications.local.json   # use your email
aws budgets create-budget --account-id $ACCOUNT_ID \
  --budget file://budget.json \
  --notifications-with-subscribers file://notifications.local.json
aws budgets describe-budgets --account-id $ACCOUNT_ID \
  --query 'Budgets[].[BudgetName,BudgetLimit.Amount,CalculatedSpend.ActualSpend.Amount]' --output text
```

Expected: a budget `course-monthly` for 10 USD, with alerts at 50 and 80 percent of actual spend and at 100 percent of the forecast. (If you made one in Class 02, adjust the name to avoid a conflict, or skip this part.)

Also check in the console: **Billing and Cost Management, Cost Explorer** (enable it once), and turn on **Cost Anomaly Detection** with an email alert.

## Part B: scan for waste (read-only)

```bash
chmod +x find-waste.sh
./find-waste.sh                   # your default region
./find-waste.sh us-east-1 ap-south-1    # more regions, if you use them
```

Read every section. Write down anything that surprises you. After the Week 7 labs, the last section (`Project=devops-course`) must be empty.

## Part C: tag audit

```bash
aws resourcegroupstaggingapi get-resources --region $AWS_REGION \
  --query 'ResourceTagMappingList[?Tags==`[]`].ResourceARN' --output text | head -n 20
```

These are resources without any tag. Decide a standard set of tags for your account (`Project`, `Environment`, `Owner`) and write it in `docs/tagging.md`.

## Part D: estimate the Week 7 architecture

1. Open the [AWS Pricing Calculator](https://calculator.aws/) and estimate the stack from Classes 32 to 34 for one month: a VPC with two public and two private subnets, 2 x `t3.micro`, one ALB, a one-NAT variant (for comparison), 50 GB of S3, one `db.t3.micro` PostgreSQL with 20 GB, and 20 GB of internet egress.
2. Copy the unit prices into `cost-estimate.py`, set `DESIGN`, and run it:

   ```bash
   python3 cost-estimate.py
   ```

3. Compare the result with the calculator. Then change one thing at a time and write the effect in a table:

   | Change | Monthly effect |
   |--------|----------------|
   | Add one NAT gateway | |
   | Make RDS Multi-AZ | |
   | Use `t4g.micro` (Graviton) | |
   | Turn the dev stack off for 12 hours a day | |
   | Add a gateway endpoint for S3 (reduces NAT data) | |

## Part E: the Week 7 document

Create `docs/aws-architecture.md` in your `devops-journey` repo (through a pull request) with:

1. A diagram of the three-tier VPC (from Class 32), with ALB, ASG instances, RDS, and S3.
2. The IAM roles used and what each one may do (least privilege).
3. Security group rules as a table (source, port, why).
4. The monthly cost estimate and the three biggest cost drivers.
5. Three cost-saving options and the trade-off of each.
6. The cleanup steps and a screenshot or output of `find-waste.sh` showing no leftover lab resources.

Add the scripts from Classes 31 to 35 under `aws/` in the same repo and make sure ShellCheck passes (the CI workflow from Class 15 checks `scripts/*.sh`, so extend the glob if needed).

## Verify

- A budget with email alerts exists, and Anomaly Detection is on.
- `find-waste.sh` shows no leftover Project=devops-course resources.
- Your estimate and the calculator agree within a reasonable margin, and you can explain the difference.
- The document is merged through a pull request.

## Cleanup

```bash
rm -f notifications.local.json
```

Keep the budget. It protects you for the rest of the course. To remove it: `aws budgets delete-budget --account-id $ACCOUNT_ID --budget-name course-monthly`.

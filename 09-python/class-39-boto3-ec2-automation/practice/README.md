# Practice: Class 39

## 🟢 Easy

1. Why does `describe_instances` return reservations, and how do you loop over them?
2. What does `DryRun=True` do on an EC2 call?
3. Why is the dry run the default in cleanup tools?
4. Where does the tool get its credentials?

## 🟡 Medium

5. Add a `start` command that starts **stopped** instances with a tag (dry run by default). Write tests.
6. Add `report --all-regions` using `ec2.describe_regions()`. Create one client per region.
7. Add `--format csv` to `report` using the `csv` module, and test the output text.
8. Add a waiter: after `stop --apply`, wait until the instances are `stopped` (`get_waiter("instance_stopped")`), with a timeout, and print the result.
9. Write a `tag-audit` command that lists instances missing the `Owner` tag.

## 🔴 Hard

10. Break-and-fix: the tool crashes with `KeyError: 'Tags'` on an instance without tags. Reproduce it with a test and fix it.
11. Break-and-fix: `stop --tag Environment=dev --apply` stops instances in the wrong region because the profile region differs from where you work. Show how the tool prints the account and region at the start, and add a `--region` check.
12. Write a Lambda handler `handler.py` that stops `Environment=dev` instances and returns the list, plus an EventBridge Scheduler cron expression for 20:00 on weekdays. Write the IAM policy for the Lambda role.
13. Scenario: someone wants the tool to also **terminate** instances. List the safeguards you would require (a tag condition, an age limit, approval, a snapshot first, a deny on prod, audit logs) before you add it.

## Self-check

- My tool has a dry run, a required tag, tests, exit codes, and a least-privilege policy.
- I can explain the same code running in a terminal and in Lambda.
- Nothing from the labs is left running.

Solutions: [solutions/README.md](solutions/README.md)

# Practice: Class 35

## 🟢 Easy

1. Name the four main meters of AWS cost, and two examples for each.
2. List five resources that bill even when idle.
3. What is a cost allocation tag, and why must you activate it?
4. What is the difference between a Savings Plan, a Reserved Instance, and Spot?

## 🟡 Medium

5. Create a budget with a forecasted alert, and explain why a forecast alert warns you earlier than an actual alert.
6. Use Cost Explorer in the console: group last month's cost by service, then by usage type for the top service. Write what you learn.
7. Write a one-line CLI query for the last 7 days of cost per service, and note the price of using the Cost Explorer API:

   ```bash
   aws ce get-cost-and-usage --time-period Start=YYYY-MM-DD,End=YYYY-MM-DD --granularity DAILY --metrics UnblendedCost --group-by Type=DIMENSION,Key=SERVICE
   ```

8. Write a Terraform-style tag standard (a table of keys, allowed values, and who sets them), and an AWS Config or tag-policy rule that checks it.
9. A dev environment runs 24 hours but is used 10 hours a day on weekdays. Compute the saving of a schedule that stops it outside working hours.

## 🔴 Hard

10. Scenario: "Our AWS bill rose 40 percent this month." Write the investigation, with the console views and CLI calls, step by step, and the possible causes (NAT data, a new service, logs, snapshots, a leaked key mining crypto).
11. Scenario: your NAT gateway shows 8 TB per month. Plan how to find the traffic source and reduce it.
12. Scenario: finance wants cost per team. Design the tag and account strategy (tags, cost categories, separate accounts) and the monthly report.
13. Scenario: compare three ways to run a web service for one year: on-demand EC2, EC2 with a Savings Plan, and a mix with Spot. State the assumptions, the risk of each, and your recommendation.

## Self-check

- I have a budget, anomaly alerts, and a tag standard.
- I can name the idle resources that bill, and I scan for them every week.
- I can lead a cost investigation: detect, attribute, locate, correlate, act, prevent.

Solutions: [solutions/README.md](solutions/README.md)

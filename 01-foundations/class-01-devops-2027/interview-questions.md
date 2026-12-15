# Interview questions: Class 01 (DevOps in 2027)

Try to answer each question out loud before opening the answer.

## 🟢 Basic

<details>
<summary>1. What is DevOps?</summary>

A culture and set of practices where development and operations share ownership of delivering and running software. It uses automation (CI/CD, IaC) and fast feedback to release small changes safely and often. It is not a single tool or job title.

**Interviewer looks for:** culture and automation, not just a list of tools.
</details>

<details>
<summary>2. What is the difference between CI, Continuous Delivery, and Continuous Deployment?</summary>

CI: every change is built and tested automatically. Continuous Delivery: every passing change is ready to release, usually with a manual approval step. Continuous Deployment: every passing change is released to production automatically.

**Interviewer looks for:** a clear difference between delivery (manual gate) and deployment (no gate).
</details>

<details>
<summary>3. Name the stages of the DevOps lifecycle.</summary>

Plan, Code, Build, Test, Release, Deploy, Operate, Monitor, with feedback from monitoring into the next plan.

**Interviewer looks for:** that you see it as a loop.
</details>

<details>
<summary>4. What is Infrastructure as Code and why use it?</summary>

Defining servers, networks, and other infrastructure in files that are version controlled and applied by tools like Terraform. It makes environments repeatable, reviewable, and easy to rebuild, and it reduces manual drift.

**Interviewer looks for:** repeatability and version control as the main benefits.
</details>

## 🟡 Practical

<details>
<summary>5. What are the DORA metrics?</summary>

Deployment frequency, lead time for changes, change failure rate, and time to restore service. The first two measure speed, the last two measure stability.

**Interviewer looks for:** you know how teams measure delivery performance.
</details>

<details>
<summary>6. How is SRE different from DevOps?</summary>

DevOps is a set of cultural practices. SRE is a specific way to implement reliability: it uses SLOs, error budgets, and engineering work to reduce toil and handle incidents. Many companies use both ideas together.

**Interviewer looks for:** that you know SLOs and error budgets exist.
</details>

<details>
<summary>7. What is platform engineering?</summary>

Building an internal platform (self-service tools, templates, standard pipelines) so application teams can deploy and run services without handling all the infrastructure themselves. The platform is treated as a product with developers as users.

**Interviewer looks for:** the product mindset, not only the tools.
</details>

## 🔴 Scenario

<details>
<summary>8. Releases take two weeks and often break. What do you change first?</summary>

Measure first: lead time and change failure rate. Then add automated build and tests in CI so each change is verified. Reduce batch size so releases are smaller and easier to roll back. Add deployment automation and monitoring with a rollback path. Show improvement through the DORA metrics.

**Interviewer looks for:** measure, then improve in small steps, not "install Jenkins".
</details>

<details>
<summary>9. A developer says "it works on my machine". How do you prevent this?</summary>

Make the environment reproducible: package the app in a container, pin dependency versions, run the same build and tests in CI, and keep environment config separate from code. Use IaC so staging and production match.

**Interviewer looks for:** containers and consistency across environments.
</details>

<details>
<summary>10. Production is down. What is your approach?</summary>

Assess impact and communicate. Collect evidence (recent deployments, metrics, logs, events). Isolate the likely cause. Recover safely, often by rolling back the last change. Verify service health. Then write a blameless postmortem and prevent recurrence.

**Interviewer looks for:** a calm, structured sequence, with rollback before deep debugging when a recent change is the likely cause.
</details>

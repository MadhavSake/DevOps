# Solutions: Class 01

Answers are examples. Yours can differ if the reasoning is sound.

**1.** DevOps is how a team builds, releases, and runs software together. Instead of handing work between teams, everyone shares the goal of safe, frequent releases. Machines do repetitive jobs like testing and deploying. Problems are found early and fixed fast. The result is software that reaches users sooner and breaks less.

**3.** Tests on every commit = CI. Servers from files = IaC. Cluster matches Git = GitOps.

**4.**
- Typo in a config file: Code or Build (a lint or validation step in CI).
- 20 minutes of errors before anyone notices: Monitor (alerts).
- Vulnerable library deployed: Test (dependency and image scanning in the pipeline).

**5.** Example order:
1. Add automated tests to the pipeline (lowers change failure rate).
2. Release smaller changes more often (raises deployment frequency, lowers lead time).
3. Add monitoring and a rollback procedure (lowers time to restore).

**7.** Example: (1) Developer opens a pull request in GitHub. (2) A reviewer approves. (3) GitHub Actions builds, tests, and scans. (4) The image is pushed to a registry (ECR). (5) The image tag in the config repo is updated and Argo CD syncs it to the cluster. (6) Prometheus or CloudWatch confirm error rate and latency are normal, with an alert and rollback ready.

**8.** Example: "Ops teams still exist and are valuable. The difference is that developers and operations share responsibility for the full lifecycle, and repeated work is automated through pipelines and infrastructure as code. That shortens feedback loops and reduces handoff failures."

# Class 01: DevOps in 2027

**Time:** 60 min (20 explanation, 30 POC, 10 interview + recap)
**Prerequisites:** none

By the end of this class you can explain what DevOps is, name the stages of the delivery lifecycle, and say which job roles use DevOps skills and what each one needs.

## 1. What is DevOps?

DevOps is a way of working where the people who build software (Dev) and the people who run it (Ops) share responsibility for getting changes to users quickly and safely. Automation does most of the repetitive work.

The problem it solves:

- Developers wrote code and handed it over. Operations teams deployed it by hand.
- Releases were slow, risky, and happened a few times a year.
- When something broke, each team blamed the other ("it works on my machine").

DevOps is not one tool. It is a culture plus a set of practices plus tools that support them.

## 2. The delivery lifecycle

```
Plan -> Code -> Build -> Test -> Release -> Deploy -> Operate -> Monitor
  ^                                                                |
  +---------------------------- Feedback -------------------------+
```

| Stage | What happens | Tools you will learn |
|-------|--------------|----------------------|
| Plan | Decide what to build | GitHub Issues |
| Code | Write and review code | Git, GitHub |
| Build | Turn code into a runnable artifact | Docker, GitHub Actions |
| Test | Check that it works and is safe | GitHub Actions, Trivy |
| Release and Deploy | Put it in front of users | Helm, Argo CD, Terraform |
| Operate | Keep it running | Kubernetes, AWS, Linux |
| Monitor | Watch health, get alerts, learn | CloudWatch, Prometheus, Grafana |

## 3. Core practices

| Practice | Meaning |
|----------|---------|
| CI (Continuous Integration) | Every code change is built and tested automatically |
| Continuous Delivery | Every passing change is ready to release at any time |
| Continuous Deployment | Every passing change is released automatically |
| IaC (Infrastructure as Code) | Servers and networks are defined in files and created by tools (Terraform) |
| GitOps | Git is the source of truth for what runs in the cluster (Argo CD) |
| Observability | You can understand a system from its metrics, logs, and traces |
| DevSecOps | Security checks run inside the pipeline, not at the end |

## 4. How teams measure DevOps (DORA metrics)

| Metric | Question it answers |
|--------|---------------------|
| Deployment frequency | How often do we release? |
| Lead time for changes | How long from commit to production? |
| Change failure rate | How many releases cause a problem? |
| Time to restore service | How fast do we recover from a failure? |

## 5. Roles in the 2027 market

Hiring articles from 2026 describe a shift: fewer generic "DevOps engineer" titles, more platform, reliability, security, and AI infrastructure roles. See the [HackerX 2026 job market summary](https://hackerx.org/devops-job-market-2026-trends-and-opportunities/). The skills overlap heavily, so one course prepares you for all of them.

| Role | What the job is | Skills usually asked |
|------|-----------------|----------------------|
| Platform engineer | Builds internal tools and self-service infrastructure for developers | Kubernetes, Terraform, CI/CD, Python or Go |
| Site Reliability Engineer (SRE) | Keeps services reliable using SLOs, on-call, and incident response | Linux, observability, Python or Go |
| Cloud / infrastructure engineer | Designs and runs cloud infrastructure | AWS, networking, Terraform |
| DevSecOps engineer | Adds security to pipelines and clusters | Image scanning, secrets, policy-as-code |
| MLOps engineer | Runs infrastructure for training and serving ML models | Kubernetes, GPUs, pipelines, Python |

Entry-level openings are scarcer than mid and senior ones, so hands-on projects and a public GitHub portfolio matter. This course builds that portfolio.

## 6. Skill levels

| Level | Skills |
|-------|--------|
| Baseline | Linux, networking, Git, CI/CD, Docker, Kubernetes, Terraform, one cloud, basic scripting |
| Stand-out | GitOps, DevSecOps, observability, SRE practices, cost control (FinOps) |
| Emerging | Platform engineering, AI workload infrastructure |

You do not need to be a developer. You need to read and write small scripts and understand how an app runs (ports, environment variables, logs).

## 7. Where AI fits

AI tools can draft Terraform, YAML, and scripts. They do not replace understanding. In production you must review what they produce, debug it, and own the result. Treat AI as a fast assistant, and learn the fundamentals so you can check its work.

## Common mistakes

| Mistake | Why it hurts |
|---------|--------------|
| Learning tools without the concepts | You cannot debug or answer scenario questions |
| Treating DevOps as only "Jenkins and Docker" | Culture, feedback, and reliability are half the job |
| Watching videos without building | Interviews test hands-on judgment |
| Skipping Linux and networking | Every later tool depends on them |

## Recap

- DevOps = shared ownership + automation + fast feedback.
- The lifecycle is a loop, and monitoring feeds the next plan.
- CI builds and tests, CD releases, IaC defines infrastructure, GitOps drives clusters from Git.
- 2027 roles: platform, SRE, cloud, DevSecOps, MLOps. The baseline skills are the same.

## Next

- [POC](poc/README.md)
- [Practice](practice/README.md)
- [Interview questions](interview-questions.md)

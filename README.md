# DevOps in 13 Weeks: Class Notes + Hands-On POCs

A beginner-to-job-ready DevOps course for the 2027 market. One class per day, one hour per class, Monday to Friday, for 13 weeks (65 classes).

Every class has an explanation, a hands-on proof of concept (POC), self-study practice, and interview questions.

## Who this is for

- Beginners who want a structured path into DevOps, Cloud, and Platform Engineering roles
- Anyone who wants hands-on practice on AWS, with a free local option for every lab

## How a class works (60 minutes)

| Part | Time | What happens |
|------|------|--------------|
| Explanation | 20 min | Core concept, diagram, real-world use, common mistakes |
| POC | 30 min | A guided, working proof of concept you run yourself |
| Interview + recap | 10 min | Questions and a short summary |

The class itself stays basic so it fits in one hour. Depth lives in the `practice/` folder, which you can do after class at your own pace.

## Folder layout

```
NN-topic/
  class-NN-name/
    README.md                # Explanation
    poc/                     # Guided POC(s)
    practice/                # Self-study
      README.md              #   Easy / Medium / Hard tasks
      hints.md
      extra-reading.md
      solutions/
    interview-questions.md   # 10 questions, answers hidden
```

Two ways to navigate:

- **By topic**: open the topic folders listed below.
- **By week**: open [SCHEDULE.md](SCHEDULE.md) for the 13-week day-by-day plan.

## Two lab tracks

Every POC that touches the cloud has two options:

| Track | What you need | Cost |
|-------|---------------|------|
| **Local** | Windows with WSL2, Docker Desktop, kind (local Kubernetes), LocalStack (local AWS) | Free |
| **AWS** | Your own AWS account | Can cost money, so each AWS POC has a cost note and a cleanup step |

Set a budget alert before you run any AWS lab (see class 02).

## Topics

| # | Topic | Weeks |
|---|-------|-------|
| 01 | [Foundations](01-foundations/) | 1 |
| 02 | [Linux](02-linux/) | 1-2 |
| 03 | [Bash scripting](03-scripting/) | 2 |
| 04 | [Networking](04-networking/) | 3 |
| 05 | [Git and GitHub](05-git/) | 3 |
| 06 | [Docker](06-docker/) | 4 |
| 07 | [Kubernetes](07-kubernetes/) | 5-6 |
| 08 | [AWS](08-aws/) | 7 |
| 09 | [Python and automation, cloud migration](09-python/) | 8 |
| 10 | Terraform | 9 |
| 11 | EKS and Helm | 10 |
| 12 | CI/CD (GitHub Actions, Argo CD) | 11 |
| 13 | DevSecOps and observability | 12 |
| 14 | Capstone and interview prep | 13 |

Topics without a link are planned and will be added week by week.

## Conventions

- Commits: `week-NN: short description`
- Never commit passwords, access keys, or tokens. Keep secrets in a local `.env` file (it is gitignored).
- Never use the AWS root account for labs. Use an IAM user or role.
- Always run the cleanup step of an AWS POC when you finish.

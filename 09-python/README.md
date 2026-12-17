# 09. Python for DevOps and Cloud Migration

| Class | Topic |
|-------|-------|
| [36](class-36-python-basics/README.md) | Python basics |
| [37](class-37-python-for-ops/README.md) | Python for ops: files, JSON and YAML, errors, venv, CLIs |
| [38](class-38-boto3-s3/README.md) | boto3: S3 |
| [39](class-39-boto3-ec2-automation/README.md) | boto3: EC2 and the automation project |
| [40](class-40-cloud-migration/README.md) | Cloud migration |

## Why Python in DevOps

Bash is great for gluing commands. Python is better when a script needs data structures, error handling, tests, JSON or YAML, or an SDK such as **boto3** for AWS. Employers ask for "Python or Go to build tooling", and this week gives you that baseline.

## Prepare once

```bash
python3 --version                  # 3.10 or newer
cd 09-python
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

A `.venv` folder is ignored by Git. Never commit it.

## Extra practice

Your own repository [just-enough-python-for-genai-on-cloud](https://github.com/MadhavSake/just-enough-python-for-genai-on-cloud) has lessons 02 to 08 and 10 to 13 that cover the same basics in more detail. Do them before or after this week.

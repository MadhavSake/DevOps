# POC 39: The EC2 tool, tested with moto and run on a sandbox

**Goal:** Run the tests, try the tool against moto, then (optionally) against real EC2 with one or two tagged `t3.micro` instances.
**Time:** 40 min
**Track:**
- **Local (free):** Parts A to D with moto.
- **AWS (optional):** Part E. **Cost:** two `t3.micro` instances for a few minutes cost a fraction of a cent. Delete them at the end.

Files: [ec2_tools.py](ec2_tools.py), [test_ec2_tools.py](test_ec2_tools.py).

## Part A: set up

```bash
cd 09-python
source .venv/bin/activate
pip install -r requirements.txt
cd class-39-boto3-ec2-automation/poc
```

## Part B: read the code and the tests

Answer on paper:

1. Which functions touch AWS, and which are pure logic?
2. How do `find_to_stop` and `stop_instances` make sure a missing tag cannot stop everything?
3. Which test proves that a dry run changes nothing?

## Part C: run the tests

```bash
python3 -m pytest -v
```

Expected: 9 tests pass. Then break something on purpose:

- In `stop_instances`, remove the `and apply` condition. `test_dry_run_stops_nothing` must fail.
- Change the filter in `find_to_stop` to drop the `tag:` filter. `test_find_to_stop_matches_only_the_tag` must fail.

Put both back.

## Part D: try the CLI with moto

moto's mock server keeps its data in the server process, so create a few instances through the AWS CLI:

```bash
moto_server -p 5000 &
export AWS_ENDPOINT_URL=http://localhost:5000 AWS_ACCESS_KEY_ID=test AWS_SECRET_ACCESS_KEY=test AWS_DEFAULT_REGION=us-east-1

AMI=$(aws ec2 describe-images --query 'Images[0].ImageId' --output text)
aws ec2 run-instances --image-id $AMI --count 2 --instance-type t3.micro \
  --tag-specifications 'ResourceType=instance,Tags=[{Key=Environment,Value=dev},{Key=Name,Value=web-dev}]' > /dev/null
aws ec2 run-instances --image-id $AMI --count 1 --instance-type t3.micro \
  --tag-specifications 'ResourceType=instance,Tags=[{Key=Environment,Value=prod},{Key=Name,Value=web-prod}]' > /dev/null
aws ec2 create-volume --availability-zone us-east-1a --size 8 > /dev/null
aws ec2 allocate-address > /dev/null

python3 ec2_tools.py report
python3 ec2_tools.py waste
python3 ec2_tools.py stop --tag Environment=dev            # dry run
python3 ec2_tools.py stop --tag Environment=dev --apply
python3 ec2_tools.py report                                 # the two dev instances are stopped, prod still runs
python3 ec2_tools.py stop --tag Environment=nothing         # no match
python3 ec2_tools.py stop --tag Environment                 # usage error (exit 2)
```

Stop the server:

```bash
kill %1
unset AWS_ENDPOINT_URL AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY AWS_DEFAULT_REGION
```

## Part E: against real AWS (optional)

```bash
aws sts get-caller-identity                          # not root
export AWS_REGION=<your-region>
AMI=$(aws ssm get-parameters --names /aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64 \
      --query 'Parameters[0].Value' --output text)
aws ec2 run-instances --image-id $AMI --count 2 --instance-type t3.micro \
  --tag-specifications 'ResourceType=instance,Tags=[{Key=Environment,Value=dev},{Key=Name,Value=tool-test},{Key=Project,Value=devops-course}]' \
  --metadata-options HttpTokens=required
python3 ec2_tools.py report
python3 ec2_tools.py stop --tag Project=devops-course            # dry run
python3 ec2_tools.py stop --tag Project=devops-course --apply
python3 ec2_tools.py waste
```

Test the least-privilege policy from the README: create a role with it, run the tool as that role (see `assume-role.sh` from Class 31), and confirm that `stop --tag Environment=prod --apply` is denied.

**Delete the instances:**

```bash
aws ec2 terminate-instances --instance-ids $(aws ec2 describe-instances \
  --filters Name=tag:Project,Values=devops-course Name=instance-state-name,Values=running,stopped \
  --query 'Reservations[].Instances[].InstanceId' --output text)
```

## Part F: deliver the project

In your `devops-journey` repo, through pull requests:

1. `feat/ec2-tools`: add `python/ec2_tools.py` and `python/test_ec2_tools.py` and `python/requirements.txt`.
2. `feat/ec2-tools-docs`: add a README for the tool with usage, exit codes, the IAM policy, and the safety rules.
3. `ci/python-tests`: add a GitHub Actions workflow that runs `pip install -r requirements.txt` and `pytest` on every pull request (you will build this properly in Week 11).

## Stretch goals

- `--region` loop: `report --all-regions`.
- A `start` command, and a `schedule` helper that returns what to start or stop at a given hour.
- A Lambda handler in a separate file that reuses the same functions.
- A `--format csv` option.

## Verify

- All tests pass, and both deliberate breakages were caught by tests.
- The dry run changed nothing. `--apply` stopped only the tagged instances.
- Prod instances were untouched, and the least-privilege role could not stop them.
- Your pull requests are merged, and no instance is left running.

## Cleanup

Terminate any instance you created, and check with `python3 ec2_tools.py report`.

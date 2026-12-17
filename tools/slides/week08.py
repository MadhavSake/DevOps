"""Builds the five Week 8 (Python and cloud migration) slide decks into each class's slides/ folder."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import gifs_py  # noqa: E402
from deck import Deck, NAVY, BLUE, MUTED, TEXT  # noqa: E402
from week01 import GREEN, ORANGE, RED, interview, gif_path, out  # noqa: E402
from pptx.dml.color import RGBColor  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN  # noqa: E402

PANEL = RGBColor(0xEE, 0xF2, 0xF8)
LEFT = PP_ALIGN.LEFT
RECT = MSO_SHAPE.RECTANGLE


# ------------------------------------------------------------- diagrams
def diagram_bash_python(d):
    s = d.canvas("Bash or Python?")
    d.box(s, 0.9, 1.8, 5.4, 0.9, "Bash", NAVY, size=26)
    d.box(s, 7.0, 1.8, 5.4, 0.9, "Python", BLUE, size=26)
    for i, t in enumerate(["Run commands, pipes", "Small glue (about 10 lines)", "Exit codes, set -e"]):
        d.box(s, 0.9, 3.0 + i * 0.85, 5.4, 0.7, t, PANEL, TEXT, size=18, bold=False)
    for i, t in enumerate(["Data, JSON and YAML, APIs", "SDKs such as boto3", "Tests, functions, classes"]):
        d.box(s, 7.0, 3.0 + i * 0.85, 5.4, 0.7, t, PANEL, TEXT, size=18, bold=False)
    d.label(s, 0.9, 5.8, 11.5, 0.8, "Use Bash for glue. Use Python when the script handles data, calls an API, or needs tests.", 20, NAVY, True)


def diagram_cred_chain(d):
    s = d.canvas("The credential chain: no keys in code")
    items = ["Code parameters\n(avoid)", "Environment\nvariables", "Profiles\n~/.aws, SSO", "Container or\ninstance role"]
    w, gap = 2.6, 0.5
    x = 0.8
    for i, t in enumerate(items):
        d.box(s, x, 2.2, w, 1.3, t, MUTED if i == 0 else BLUE, size=18)
        if i < 3:
            d.arrow(s, x + w, 2.85, x + w + gap, 2.85, MUTED, 3)
        x += w + gap
    d.label(s, 0.8, 4.2, 11.8, 1.8, "The same script runs on your laptop, in CI (an OIDC role), on EC2, and on EKS.\n"
            "boto3 walks this chain top to bottom and stops at the first match.", 20, TEXT, align=LEFT)


def diagram_safe_tool(d):
    s = d.canvas("A safe cleanup tool")
    steps = [("Filter by tag", "required"), ("Plan", "print what would change"), ("Dry run", "default"),
             ("--apply", "opt-in"), ("Log", "every resource ID")]
    w, gap = 2.0, 0.4
    x = 0.8
    for i, (name, sub) in enumerate(steps):
        d.box(s, x, 2.0, w, 1.0, name, GREEN if i == 3 else BLUE, size=18)
        d.label(s, x - 0.1, 3.1, w + 0.2, 0.6, sub, 14)
        if i < 4:
            d.arrow(s, x + w, 2.5, x + w + gap, 2.5, MUTED, 3)
        x += w + gap
    d.label(s, 0.8, 4.2, 11.8, 2.2, "Safety in code: a required tag, a dry-run default, and tests.\n"
            "Safety in IAM: a role that can stop only instances tagged Environment=dev.\n"
            "If the code has a bug, the permission still protects production.", 20, TEXT, align=LEFT)


def diagram_phases(d):
    s = d.canvas("Migration phases")
    steps = [("Assess", "inventory,\ndependencies"), ("Plan", "landing zone,\nwaves, rollback"),
             ("Migrate", "replicate data\nand servers"), ("Cutover", "shift traffic,\nverify"),
             ("Optimize", "right-size,\ndecommission")]
    w, gap = 2.0, 0.45
    x = 0.8
    for i, (name, sub) in enumerate(steps):
        d.box(s, x, 2.0, w, 1.0, name, BLUE if i < 4 else GREEN, size=22)
        d.label(s, x - 0.1, 3.1, w + 0.2, 0.9, sub, 15)
        if i < 4:
            d.arrow(s, x + w, 2.5, x + w + gap, 2.5, MUTED, 3)
        x += w + gap
    d.label(s, 0.8, 4.5, 11.8, 1.6, "Pilot with a small, low-risk app, then move in waves.\n"
            "Keep the old system in sync until the new one is proven.", 20, TEXT, align=LEFT)


# --------------------------------------------------------------------- 36
def class36():
    d = Deck("Class 36: Python basics")
    d.title_slide("Python Basics", "Just enough Python for ops scripts",
                  "Class 36  |  Week 8 Monday  |  60 minutes")
    d.bullets("Today's goals", [
        "Use variables, strings, lists, dicts, if, and loops",
        "Write and call functions",
        "Summarize data with a Counter",
        "Know when to pick Python over Bash",
    ])
    d.code("Variables, strings, f-strings", """
name = "web-1"        # str
replicas = 3          # int
cpu = 0.75            # float
is_prod = False       # bool

print(f"{name} runs {replicas} replicas, cpu {cpu:.0%}")

line = "2027-01-15 10:00:01 ERROR payment timeout"
date, time, level, service, message = line.split(" ", 4)
""", size=19)
    d.code("Lists and dicts", """
servers = ["web-1", "web-2", "db-1"]
servers.append("cache-1")
servers[0] ; servers[-1] ; servers[1:3]

server = {"name": "web-1", "port": 8080}
server["env"] = "prod"
server.get("region", "unknown")
for key, value in server.items():
    print(key, value)
""", size=19)
    d.code("Decisions, loops, functions", """
if cpu > 0.9:
    status = "CRITICAL"
elif cpu > 0.75:
    status = "WARNING"
else:
    status = "OK"

for i, s in enumerate(servers, start=1):
    print(i, s)

def disk_status(used, limit=80):
    return "WARN" if used >= limit else "OK"
""", size=19)
    diagram_bash_python(d)
    d.picture("Counting with a dictionary (animated)",
              gif_path("09-python/class-36-python-basics", "counter.gif"),
              "Press F5 (slideshow) to play. The pattern behind most log and report scripts.")
    d.code("The Counter pattern", """
from collections import Counter

levels = Counter()
for line in lines:
    levels[line.split()[2]] += 1
print(levels.most_common(3))
""", "Same result as: awk '{print $3}' app.log | sort | uniq -c", size=22)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["Tabs and spaces mixed", "4 spaces everywhere"],
        ["Changing a list while looping over it", "Build a new list"],
        ["if x = 5", "== compares, = assigns"],
        ["Mutable default argument", "Use None and create inside"],
        ["File data is always a string", "int(), float()"],
    ], [0.5, 0.5], size=20)
    d.code("POC: run and summarize", """
python3 tour.py
python3 log_summary.py sample.log --max-errors 5 ; echo $?     # 1: 7 errors is above 5
python3 log_summary.py sample.log --max-errors 20 ; echo $?    # 0
""", "INFO 15, WARN 3, ERROR 7. Compare with grep -c ERROR sample.log.", size=20)
    interview(d, [
        ["List, tuple, set, dict?", "Ordered changeable, ordered fixed, unique unordered, key to value"],
        ["Why Python instead of Bash?", "Data structures, error handling, tests, JSON and YAML, SDKs like boto3"],
        ["Log parser crashes on one bad line?", "Handle bad lines in the parser, count them, stream the file, and add a test"],
    ])
    d.bullets("Recap", [
        "Variables, strings, lists, dicts, if, for, and functions cover most ops scripts",
        "Counter and dicts summarize data",
        "Pick Python when the script handles data or an API",
        "Next class: Python for ops",
    ])
    return d.save(out("09-python/class-36-python-basics/slides/class-36-python-basics.pptx"))


# --------------------------------------------------------------------- 37
def class37():
    d = Deck("Class 37: Python for ops")
    d.title_slide("Python for Ops", "Files, JSON and YAML, errors, venv, and CLIs",
                  "Class 37  |  Week 8 Tuesday  |  60 minutes")
    d.bullets("Today's goals", [
        "Read files and parse JSON and YAML safely",
        "Handle errors and set exit codes",
        "Build a CLI with argparse",
        "Use a virtual environment and write tests",
    ])
    d.code("Files, JSON, YAML", """
from pathlib import Path
import json, yaml

text = Path("app.yaml").read_text(encoding="utf-8")
config = yaml.safe_load(text)               # never yaml.load on files you do not control
data = json.loads('{"name": "web"}')

with open("sample.log", encoding="utf-8") as handle:
    for line in handle:
        ...
""", size=19)
    d.code("Errors and exit codes", """
try:
    config = yaml.safe_load(text)
except yaml.YAMLError as error:
    print(f"cannot parse: {error}", file=sys.stderr)
    sys.exit(1)

# 0 ok   1 the check failed   2 bad usage or input
""", "Catch specific exceptions. Errors go to stderr. A failure exits non-zero.", size=20)
    d.code("argparse", """
parser = argparse.ArgumentParser(description="Check websites")
parser.add_argument("urls", nargs="*")
parser.add_argument("--timeout", type=float, default=5.0)
parser.add_argument("--json", action="store_true", dest="as_json")
args = parser.parse_args()
""", "You get --help, type checks, defaults, and usage errors for free.", size=20)
    d.table("Do and do not", ["Do", "Do not"], [
        ["yaml.safe_load", "yaml.load"],
        ["timeout= on every HTTP call", "Wait forever on a hung server"],
        ["A list of arguments in subprocess", "shell=True with user input"],
        ["logging in tools", "print for everything"],
        ["with open(...)", "Leave files open"],
    ], [0.5, 0.5], size=20)
    d.code("Virtual environment", """
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 -m unittest -v            # or: pytest
deactivate
""", "Commit requirements.txt. Never commit .venv.", size=22)
    diagram_safe_tool(d)
    d.code("POC: validate configs, check sites", """
python3 config_check.py app-config.yaml ; echo $?                 # 0
python3 config_check.py bad-config.yaml ; echo $?                 # 1, three problems
python3 config_check.py missing.yaml ; echo $?                    # 2
python3 -m unittest -v                                            # 9 tests pass
python3 site_check.py --file sites.json ; echo $?                 # 1: one URL gives 404
""", size=17)
    interview(d, [
        ["How do you read YAML safely?", "yaml.safe_load, with error handling for parse errors"],
        ["How do you call another program?", "subprocess.run with a list, check returncode, avoid shell=True"],
        ["Script works locally, fails in CI?", "Python version, packages, env vars, paths, permissions, network. Reproduce in a clean container"],
    ])
    d.bullets("Recap", [
        "pathlib and with open for files. json and yaml.safe_load for data",
        "Specific exceptions, stderr, and non-zero exit codes",
        "argparse, timeouts, logging, a venv, and tests",
        "Next class: boto3 and S3",
    ])
    return d.save(out("09-python/class-37-python-for-ops/slides/class-37-python-for-ops.pptx"))


# --------------------------------------------------------------------- 38
def class38():
    d = Deck("Class 38: boto3 and S3")
    d.title_slide("boto3 and S3", "Cloud automation in Python, tested without an account",
                  "Class 38  |  Week 8 Wednesday  |  60 minutes")
    d.bullets("Today's goals", [
        "Understand how boto3 finds credentials",
        "Use S3 with clients and paginators",
        "Handle ClientError codes",
        "Test AWS code with moto",
    ])
    diagram_cred_chain(d)
    d.code("S3 with boto3", """
s3 = boto3.client("s3")
s3.put_object(Bucket=b, Key="docs/a.txt", Body=b"hello")
s3.upload_file("local.txt", b, "docs/local.txt")
s3.head_object(Bucket=b, Key=k)                       # metadata, or ClientError 404
s3.generate_presigned_url("get_object", Params={"Bucket": b, "Key": k}, ExpiresIn=300)

for page in s3.get_paginator("list_objects_v2").paginate(Bucket=b):
    for obj in page.get("Contents", []):              # missing when the bucket is empty
        print(obj["Key"], obj["Size"])
""", size=16)
    d.code("Errors", """
from botocore.exceptions import ClientError

try:
    s3.head_object(Bucket=b, Key=k)
except ClientError as error:
    code = error.response["Error"]["Code"]            # "404", "NoSuchBucket", "AccessDenied"
    if code in ("404", "NoSuchKey"):
        print("missing")
    else:
        raise
""", size=19)
    d.table("Client vs resource", ["", "Client", "Resource"], [
        ["Style", "Low level, one to one with the API", "Object style"],
        ["Coverage", "Every service", "Some services"],
        ["Use", "Most new code", "Quick S3 or EC2 scripts"],
    ], [0.2, 0.45, 0.35], size=21)
    d.code("Test with moto", """
from moto import mock_aws

@pytest.fixture
def s3():
    with mock_aws():
        client = boto3.client("s3", region_name="us-east-1")
        client.create_bucket(Bucket="test-bucket")
        yield client

def test_pagination_counts_more_than_one_page(s3):
    for i in range(1105):
        s3.put_object(Bucket="test-bucket", Key=f"k/{i}", Body=b"x")
    assert bucket_stats(s3, "test-bucket")[0] == 1105
""", "Moto tests the logic. It does not test IAM enforcement or real networking.", size=16)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["Keys in the script", "The credential chain: profile, role, environment"],
        ["No pagination", "get_paginator"],
        ["obj[\"Contents\"] on an empty bucket", "page.get(\"Contents\", [])"],
        ["Catch every exception", "ClientError and its error code"],
        ["Delete without a dry run", "--apply opt-in, print the plan first"],
    ], [0.45, 0.55], size=19)
    d.code("POC: run the tests, then the scripts", """
python3 -m pytest -v                                     # 7 tests, with 1,105 objects in memory
moto_server -p 5000 &
export AWS_ENDPOINT_URL=http://localhost:5000 AWS_ACCESS_KEY_ID=test AWS_SECRET_ACCESS_KEY=test
python3 s3_sync.py site demo-bucket --prefix site/           # dry run
python3 s3_sync.py site demo-bucket --prefix site/ --apply   # upload
python3 s3_report.py --bucket demo-bucket
""", size=16)
    interview(d, [
        ["How does boto3 find credentials?", "The default chain: parameters, environment, shared files and profiles, then container or instance roles"],
        ["A list returns only 1,000 objects?", "No pagination. Use get_paginator and test with more than 1,000 objects"],
        ["Run a boto3 script in CI without keys?", "OIDC: assume a role with a narrow trust condition and use temporary credentials"],
    ])
    d.bullets("Recap", [
        "No credentials in code. The chain finds the identity",
        "Clients, paginators, and ClientError codes",
        "Pass the client into functions, test with moto, make changes opt-in",
        "Next class: EC2 automation project",
    ])
    return d.save(out("09-python/class-38-boto3-s3/slides/class-38-boto3-s3.pptx"))


# --------------------------------------------------------------------- 39
def class39():
    d = Deck("Class 39: boto3 EC2 and automation")
    d.title_slide("boto3, EC2, and the Automation Project", "A report and cleanup tool your team could use",
                  "Class 39  |  Week 8 Thursday  |  60 minutes")
    d.bullets("Today's goals", [
        "List and filter EC2 instances with boto3",
        "Build a CLI with report, waste, and stop commands",
        "Make it safe: required tag, dry run, tests, least privilege",
        "Plan to run it on a schedule",
    ])
    d.code("EC2 with boto3", """
ec2 = boto3.client("ec2")
paginator = ec2.get_paginator("describe_instances")
filters = [{"Name": "tag:Environment", "Values": ["dev"]},
           {"Name": "instance-state-name", "Values": ["running"]}]
for page in paginator.paginate(Filters=filters):
    for reservation in page["Reservations"]:
        for instance in reservation["Instances"]:
            print(instance["InstanceId"], instance["InstanceType"])

ec2.stop_instances(InstanceIds=ids)
""", "Two loops: reservations, then instances. Tags can be missing.", size=17)
    d.table("The tool", ["Command", "What it does", "Safety"], [
        ["report", "Instances: id, name, env, type, state, age", "Read-only"],
        ["waste", "Unattached volumes, unused Elastic IPs", "Read-only"],
        ["stop --tag Environment=dev", "Stops running instances with that tag", "Dry run by default, --apply to act"],
    ], [0.3, 0.42, 0.28], size=18)
    diagram_safe_tool(d)
    d.code("Least-privilege policy for the tool", """
{ "Sid": "ReadOnly", "Effect": "Allow",
  "Action": ["ec2:DescribeInstances", "ec2:DescribeVolumes", "ec2:DescribeAddresses"],
  "Resource": "*" },
{ "Sid": "StopDevOnly", "Effect": "Allow",
  "Action": "ec2:StopInstances",
  "Resource": "arn:aws:ec2:*:*:instance/*",
  "Condition": { "StringEquals": { "aws:ResourceTag/Environment": "dev" } } }
""", "Even a bug cannot stop a prod instance.", size=18)
    d.code("Tests that matter", """
def test_dry_run_stops_nothing(ec2):
    ids = launch(ec2, 2, "dev")
    ec2_tools.stop_instances(ec2, ids, apply=False)
    assert all(state_of(ec2, i) == "running" for i in ids)

def test_apply_stops_only_the_matching_instances(ec2):
    ...  # two dev, one prod: prod must still be running
""", size=18)
    d.table("Running it on a schedule", ["Option", "Notes"], [
        ["EventBridge Scheduler + Lambda", "No servers. cron(0 20 ? * MON-FRI *), a role with the policy above"],
        ["cron on a small instance", "Simple, but now you run a server"],
        ["GitHub Actions schedule + OIDC role", "Easy for small teams (Week 11)"],
    ], [0.4, 0.6], size=20)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["Forgetting reservations", "Two nested loops"],
        ["An empty filter stops everything", "Require the tag, and test it"],
        ["No dry run", "--apply is opt-in"],
        ["An admin role for the tool", "Least privilege with a tag condition"],
        ["One region only", "Loop regions for a full report"],
    ], [0.45, 0.55], size=20)
    d.code("POC: tests, moto, deliver", """
python3 -m pytest -v                                      # 9 tests
python3 ec2_tools.py report
python3 ec2_tools.py stop --tag Environment=dev           # dry run
python3 ec2_tools.py stop --tag Environment=dev --apply
python3 ec2_tools.py stop --tag Environment               # usage error, exit 2
# deliver through pull requests in devops-journey: code, tests, README, CI
""", size=17)
    interview(d, [
        ["How do you stop all dev instances every evening?", "EventBridge Scheduler triggers a Lambda that stops instances tagged Environment=dev, with a tag-limited role"],
        ["A cleanup script deleted the wrong thing?", "Missing filter, no dry run, a broad role, no tests. Add a required tag, dry run, tests, least privilege, audit logs"],
        ["Throttled with RequestLimitExceeded?", "Retry mode standard or adaptive, paginate, fewer calls, backoff with jitter"],
    ])
    d.bullets("Recap and next class", [
        "boto3 EC2: paginated describe calls, filters, tags, waiters",
        "Safe tools have a dry run, tests, exit codes, and a least-privilege role",
        "Next class: cloud migration",
    ])
    return d.save(out("09-python/class-39-boto3-ec2-automation/slides/class-39-boto3-ec2-automation.pptx"))


# --------------------------------------------------------------------- 40
def class40():
    d = Deck("Class 40: Cloud migration")
    d.title_slide("Cloud Migration", "Strategies, phases, tools, and a safe cutover",
                  "Class 40  |  Week 8 Friday  |  60 minutes")
    d.bullets("Today's goals", [
        "Choose a strategy with the 6 Rs",
        "Follow the phases: assess, plan, migrate, cutover, optimize",
        "Pick the AWS tool for servers, databases, and files",
        "Plan a gradual cutover with verification and rollback",
    ])
    d.table("The 6 Rs", ["Strategy", "Meaning", "Example"], [
        ["Rehost", "Lift and shift", "VM to EC2 with MGN"],
        ["Replatform", "Small changes, managed service", "MySQL to RDS"],
        ["Refactor", "Redesign for cloud", "Monolith to services on EKS or Lambda"],
        ["Repurchase", "Replace with SaaS", "A self-hosted CRM to SaaS"],
        ["Retire", "Switch it off", "An unused tool"],
        ["Retain", "Keep for now", "A legally bound system"],
    ], [0.22, 0.38, 0.40], size=19)
    diagram_phases(d)
    d.table("AWS tools", ["Tool", "Use"], [
        ["Application Migration Service (MGN)", "Replicate servers to EC2"],
        ["Database Migration Service (DMS)", "Full load plus ongoing replication (CDC)"],
        ["DataSync, Snowball, Transfer Family", "Files and large data"],
        ["Direct Connect, Site-to-Site VPN", "Private connectivity"],
        ["Route 53, ALB weights", "Gradual traffic shift"],
        ["Migration Hub, Control Tower", "Tracking and a governed landing zone"],
    ], [0.45, 0.55], size=19)
    d.picture("A gradual cutover (animated)",
              gif_path("09-python/class-40-cloud-migration", "traffic.gif"),
              "Press F5 (slideshow) to play. Shift in steps, watch the metrics, and keep rollback one action away.")
    d.table("Moving data", ["Data", "Approach"], [
        ["Small database, downtime allowed", "pg_dump and restore in a window"],
        ["Large database, near-zero downtime", "DMS full load plus CDC, switch at lag zero"],
        ["Files", "aws s3 sync or DataSync. Compare counts and checksums"],
        ["Huge data", "Snowball or Direct Connect. Compute size divided by bandwidth"],
    ], [0.4, 0.6], size=20)
    d.bullets("A cutover that you can trust", [
        "Rehearse it. Lower the DNS TTL in advance",
        "Freeze changes, final sync, verify counts and checksums",
        "Shift 10, then 50, then 100 percent. Check errors and latency at each step",
        "Rollback triggers and a single tested rollback action, decided in advance",
        "Keep the old system in sync until the new one is proven",
    ], size=22)
    d.code("POC: migrate and shift", """
docker compose up -d                       # on-prem db and web, cloud db and web, a router
BUCKET=migration-demo ./migrate-data.sh    # dump and restore, s3 sync, then verify counts
./shift.sh 90-10 ; ./shift.sh 50-50 ; ./shift.sh 0-100
./shift.sh 100-0                           # rollback drill
""", "Row counts and sum(amount) must match. File counts must match.", size=19)
    interview(d, [
        ["Near-zero downtime for a large database?", "DMS full load plus CDC, stop writes, wait for lag zero, validate, switch, keep the source for rollback"],
        ["200 servers, a data center closing in 6 weeks?", "Discovery, landing zone, waves, rehost most with MGN, replatform databases, pilot, rehearse, optimize later"],
        ["Slow right after cutover?", "Latency between moved and unmoved parts, sizing, cold caches, network, database tuning"],
    ])
    d.bullets("Recap and next week", [
        "The 6 Rs, five phases, and the right tool for servers, databases, and files",
        "Verify the data, shift gradually, and rehearse the rollback",
        "Week 9: Terraform (HCL, variables, state, modules, and CI)",
        "Deliver your Week 8 code and the migration plan through pull requests",
    ])
    return d.save(out("09-python/class-40-cloud-migration/slides/class-40-cloud-migration.pptx"))


if __name__ == "__main__":
    gifs_py.counter_gif(gif_path("09-python/class-36-python-basics", "counter.gif"))
    gifs_py.traffic_gif(gif_path("09-python/class-40-cloud-migration", "traffic.gif"))
    warnings = []
    for fn in (class36, class37, class38, class39, class40):
        warnings += [f"{fn.__name__}: {x}" for x in fn()]
    print("Built 5 decks.")
    for line in warnings:
        print("WARN", line)

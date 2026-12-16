"""Builds the five Week 7 (AWS) slide decks into each class's slides/ folder."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import gifs_aws  # noqa: E402
from deck import Deck, NAVY, BLUE, MUTED, TEXT  # noqa: E402
from week01 import GREEN, ORANGE, RED, interview, gif_path, out  # noqa: E402
from pptx.dml.color import RGBColor  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.text import PP_ALIGN  # noqa: E402

PANEL = RGBColor(0xEE, 0xF2, 0xF8)
LEFT = PP_ALIGN.LEFT
RECT = MSO_SHAPE.RECTANGLE


# ------------------------------------------------------------- diagrams
def diagram_iam_eval(d):
    s = d.canvas("How IAM decides")
    steps = [("Request", "who, what, which resource", NAVY), ("Explicit Deny?", "any policy says Deny", RED),
             ("SCP / boundary allow?", "guardrails", ORANGE), ("An Allow exists?", "identity or resource policy", GREEN)]
    w, gap = 2.5, 0.6
    x = 0.8
    for i, (name, sub, color) in enumerate(steps):
        d.box(s, x, 2.0, w, 1.2, name, color, size=20)
        d.label(s, x - 0.2, 3.3, w + 0.4, 0.8, sub, 16)
        if i < 3:
            d.arrow(s, x + w, 2.6, x + w + gap, 2.6, MUTED, 4)
        x += w + gap
    d.label(s, 0.8, 4.4, 5.5, 0.8, "Deny = DENIED, always.", 22, RED, True, align=LEFT)
    d.label(s, 0.8, 5.0, 11.8, 1.3, "Default is deny. Explicit deny beats any allow.\n"
            "Allowed only if no deny, guardrails allow it, and some policy allows it.", 20, TEXT, align=LEFT)


def diagram_vpc(d):
    s = d.canvas("A three-tier VPC")
    d.box(s, 0.7, 1.5, 11.9, 4.9, "", PANEL, shape=RECT, line=BLUE)
    d.label(s, 0.8, 1.52, 5.0, 0.4, "VPC 10.0.0.0/16", 16, BLUE, True, align=LEFT)
    for i, az in enumerate(["AZ a", "AZ b"]):
        x = 1.0 + i * 5.8
        d.label(s, x, 1.95, 5.2, 0.4, az, 16, NAVY, True)
        d.box(s, x, 2.4, 5.2, 1.0, "Public subnet: ALB, NAT (optional)", BLUE, size=16)
        d.box(s, x, 3.6, 5.2, 1.0, "Private subnet: app (ASG / EKS nodes)", NAVY, size=16)
        d.box(s, x, 4.8, 5.2, 1.0, "Private subnet: database (RDS)", GREEN, size=16)
    d.label(s, 0.8, 5.9, 11.8, 0.5, "alb-sg: 80 from the internet.  app-sg: 80 from alb-sg.  db-sg: 5432 from app-sg.", 16, TEXT)
    d.box(s, 5.55, 0.95, 2.2, 0.5, "Internet gateway", ORANGE, size=14)


def diagram_stack(d):
    s = d.canvas("The web tier: ALB, target group, ASG")
    d.box(s, 0.8, 2.6, 2.0, 1.0, "Internet", NAVY, size=20)
    d.box(s, 3.3, 2.4, 2.4, 1.4, "ALB\nlistener :80", BLUE, size=20)
    d.box(s, 6.2, 2.4, 2.4, 1.4, "Target group\nhealth: /", BLUE, size=20)
    d.arrow(s, 2.8, 3.1, 3.3, 3.1, MUTED, 4)
    d.arrow(s, 5.7, 3.1, 6.2, 3.1, MUTED, 4)
    d.box(s, 9.2, 1.7, 3.3, 3.8, "", PANEL, shape=RECT, line=GREEN)
    d.label(s, 9.3, 1.75, 3.1, 0.4, "Auto Scaling group", 16, GREEN, True)
    for i in range(3):
        d.box(s, 9.5, 2.3 + i * 1.0, 2.7, 0.8, f"EC2 instance {i + 1}", GREEN, size=16)
        d.arrow(s, 8.6, 3.1, 9.5, 2.7 + i * 1.0, MUTED, 2)
    d.label(s, 0.8, 5.7, 11.8, 0.9, "Launch template: AMI, type, user data, IAM role, IMDSv2.   min 2, desired 2, max 4.\n"
            "ELB health checks replace a failed instance by themselves.", 18, TEXT, align=LEFT)


def diagram_data(d):
    s = d.canvas("S3 and RDS in the design")
    d.box(s, 0.8, 1.8, 3.0, 1.0, "App tier", NAVY, size=22)
    d.box(s, 5.0, 1.5, 3.4, 0.9, "S3 (objects)", GREEN, size=20)
    d.box(s, 5.0, 3.0, 3.4, 0.9, "RDS primary (AZ a)", BLUE, size=20)
    d.box(s, 5.0, 4.2, 3.4, 0.9, "RDS standby (AZ b)", MUTED, size=20)
    d.arrow(s, 3.8, 2.3, 5.0, 1.95, MUTED, 3)
    d.arrow(s, 3.8, 2.5, 5.0, 3.45, MUTED, 3)
    d.arrow(s, 6.7, 3.9, 6.7, 4.2, ORANGE, 3)
    d.label(s, 6.9, 3.95, 2.5, 0.3, "sync copy", 12, ORANGE, True)
    d.label(s, 9.0, 1.5, 3.7, 3.8, "S3: versioning, lifecycle, encryption,\nBlock Public Access, TLS only\n\nRDS: private subnets,\nnot public, SG from the app,\nbackups, Multi-AZ,\nsecret in Secrets Manager",
            16, TEXT, align=LEFT)


def diagram_cost(d):
    s = d.canvas("Investigating a cost spike")
    steps = [("Detect", "budget, anomaly"), ("Attribute", "service, usage, tag"), ("Locate", "resource, CloudTrail"),
             ("Correlate", "deploys, traffic"), ("Act", "right-size, delete"), ("Prevent", "alerts, tags")]
    w, gap = 1.75, 0.3
    x = 0.8
    for i, (name, sub) in enumerate(steps):
        d.box(s, x, 2.0, w, 1.0, name, BLUE if i < 5 else GREEN, size=18)
        d.label(s, x - 0.1, 3.1, w + 0.2, 0.8, sub, 13)
        if i < 5:
            d.arrow(s, x + w, 2.5, x + w + gap, 2.5, MUTED, 3)
        x += w + gap
    d.label(s, 0.8, 4.3, 11.8, 2.0, "Idle resources still bill: NAT gateways, load balancers, public IPs, RDS, unattached volumes.\n"
            "Check the resource is not serving production before you delete it.", 20, TEXT, align=LEFT)


# --------------------------------------------------------------------- 31
def class31():
    d = Deck("Class 31: IAM and least privilege")
    d.title_slide("IAM and Least Privilege", "Who can do what on which AWS resource",
                  "Class 31  |  Week 7 Monday  |  60 minutes")
    d.bullets("Today's goals", [
        "Read and write IAM policies",
        "Explain how IAM decides a request",
        "Use roles and temporary credentials instead of access keys",
        "Create a least-privilege role and test it",
    ])
    d.table("Building blocks", ["Term", "Meaning"], [
        ["Principal", "Who makes the request: user, role, service, account"],
        ["User / group", "Long-term identity / a set of users"],
        ["Role", "No long-term credentials. Assumed for temporary ones"],
        ["Policy", "JSON that allows or denies actions"],
        ["Root user", "Unlimited. MFA on, do not use daily"],
    ], [0.25, 0.75], size=20)
    d.code("A policy", """
{
  "Version": "2012-10-17",
  "Statement": [{
    "Sid": "ReadOneBucket",
    "Effect": "Allow",
    "Action": ["s3:GetObject"],
    "Resource": "arn:aws:s3:::my-bucket/*",
    "Condition": { "Bool": { "aws:SecureTransport": "true" } }
  }]
}
""", "Effect, Action, Resource, Condition. A Principal appears only in resource and trust policies.", size=17)
    diagram_iam_eval(d)
    d.table("Policy types", ["Type", "Use"], [
        ["Identity-based", "What this user or role can do"],
        ["Resource-based", "Who can use this resource (S3 bucket policy)"],
        ["Trust policy", "Who may assume a role"],
        ["Permissions boundary", "The maximum an identity can ever have"],
        ["SCP", "Guardrails for accounts (Organizations)"],
    ], [0.3, 0.7], size=20)
    d.picture("Assuming a role (animated)",
              gif_path("08-aws/class-31-iam-and-least-privilege", "assume-role.gif"),
              "Press F5 (slideshow) to play. Trust policy: who may assume. Permissions policy: what it can do.")
    d.bullets("Writing least privilege", [
        "Start from the task: this app reads one bucket",
        "Allow only the actions it uses, on only the ARNs it needs",
        "Add conditions: TLS, MFA, region, tags",
        "Test with the policy simulator. Tighten with Access Analyzer and Access Advisor",
        "Watch for *:*, iam:PassRole on *, and s3:* on *",
    ], size=22)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["Action * on Resource *", "Specific actions and ARNs"],
        ["Access keys in code or Git", "Roles. Rotate a leaked key at once"],
        ["Using root", "An admin identity with MFA"],
        ["ListBucket on bucket/*", "ListBucket needs the bucket ARN, GetObject the object ARN"],
        ["Mixing trust and permissions", "Trust = who. Permissions = what"],
    ], [0.45, 0.55], size=19)
    d.code("POC: a role that reads one bucket", """
aws iam create-role --role-name course-s3-reader --assume-role-policy-document file://trust.json
aws iam put-role-policy --role-name course-s3-reader --policy-name read-one-bucket \\
  --policy-document file://permissions.json
./assume-role.sh $ROLE_ARN aws s3 ls s3://$BUCKET/        # works
./assume-role.sh $ROLE_ARN aws s3 cp x.txt s3://$BUCKET/  # AccessDenied
aws iam simulate-principal-policy --policy-source-arn $ROLE_ARN --action-names s3:GetObject s3:PutObject
""", size=15)
    interview(d, [
        ["User vs role?", "A user has long-term credentials. A role is assumed for temporary ones. Workloads use roles"],
        ["A key was committed to GitHub?", "Deactivate it, check CloudTrail, delete it, move to a role, clean history, enable scanning"],
        ["GitHub Actions deploying to AWS?", "OIDC provider and a role with a narrow trust condition. No stored keys"],
    ])
    d.bullets("Recap", [
        "Default deny. Explicit deny wins. Allow only what is needed",
        "Roles give temporary credentials. A role has a trust policy and a permissions policy",
        "Write from the task, test, then tighten with data",
        "Next class: VPC and security groups",
    ])
    return d.save(out("08-aws/class-31-iam-and-least-privilege/slides/class-31-iam-and-least-privilege.pptx"))


# --------------------------------------------------------------------- 32
def class32():
    d = Deck("Class 32: VPC and security groups")
    d.title_slide("VPC, Subnets, and Security Groups", "Your private network in AWS",
                  "Class 32  |  Week 7 Tuesday  |  60 minutes")
    d.bullets("Today's goals", [
        "Explain VPCs, subnets, route tables, and gateways",
        "Tell public subnets from private ones",
        "Chain security groups across tiers",
        "Build a three-tier VPC with the CLI",
    ])
    diagram_vpc(d)
    d.table("Components", ["Component", "What it does"], [
        ["Subnet", "A slice of the VPC in one AZ"],
        ["Route table", "Where traffic for each destination goes"],
        ["Internet gateway", "The door to the internet"],
        ["NAT gateway", "Outbound-only internet for private subnets. Bills by the hour"],
        ["VPC endpoint", "Private path to AWS services. S3 and DynamoDB gateway endpoints are free"],
    ], [0.25, 0.75], size=19)
    d.table("Security group vs network ACL", ["", "Security group", "Network ACL"], [
        ["Level", "Instance or ENI", "Subnet"],
        ["State", "Stateful", "Stateless"],
        ["Rules", "Allow only", "Allow and deny"],
        ["Use", "Almost everything", "An extra layer, rarely"],
    ], [0.2, 0.4, 0.4], size=22)
    d.bullets("Getting out and in", [
        "Private subnets reach S3 with a gateway endpoint (free)",
        "Other internet access needs a NAT gateway (hourly plus per GB)",
        "Admin access: Session Manager. No open SSH, no key pairs",
        "Public IPv4 addresses cost money. Use them only where needed",
        "A /24 subnet has 251 usable addresses in AWS",
    ], size=22)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["SSH or a database port open to 0.0.0.0/0", "Source security groups, Session Manager"],
        ["Everything in public subnets", "Apps and databases in private subnets"],
        ["Overlapping CIDRs", "Plan ranges first"],
        ["One AZ only", "At least two AZs"],
        ["NAT left running", "Delete after labs"],
    ], [0.45, 0.55], size=20)
    d.code("POC: create and inspect", """
export AWS_REGION=<your-region>
./create-vpc.sh                    # VPC, 4 subnets, IGW, 2 route tables, 3 security groups

source ~/.devops-course/vpc.env
aws ec2 describe-subnets --region $REGION --filters Name=vpc-id,Values=$VPC_ID \\
  --query 'Subnets[].[CidrBlock,AvailabilityZone,MapPublicIpOnLaunch,AvailableIpAddressCount]' --output table
./delete-vpc.sh                    # cost: free, but delete anyway
""", size=16)
    interview(d, [
        ["Public vs private subnet?", "A public subnet routes to an internet gateway. A private one does not"],
        ["Why reference a security group, not a CIDR?", "It follows the instances that carry the group and cannot allow stray hosts"],
        ["The NAT gateway bill is huge?", "Find the top talkers with Flow Logs, use endpoints, cache downloads, keep traffic in one AZ"],
    ])
    d.bullets("Recap", [
        "Subnets live in AZs. Public subnets route to the IGW",
        "Chain security groups: ALB, app, database",
        "Watch NAT, public IPs, and endpoints for cost",
        "Next class: EC2, Auto Scaling, and the ALB",
    ])
    return d.save(out("08-aws/class-32-vpc-and-security-groups/slides/class-32-vpc-and-security-groups.pptx"))


# --------------------------------------------------------------------- 33
def class33():
    d = Deck("Class 33: EC2, ASG, ALB")
    d.title_slide("EC2, Auto Scaling, and the ALB", "A scalable, self-healing web tier",
                  "Class 33  |  Week 7 Wednesday  |  60 minutes")
    d.bullets("Today's goals", [
        "Choose instance types and purchase options",
        "Write a launch template",
        "Run an Auto Scaling group behind an Application Load Balancer",
        "Watch a failed instance get replaced",
    ])
    d.table("EC2 basics", ["Term", "Meaning"], [
        ["AMI", "The image an instance boots from"],
        ["Instance type", "CPU, memory, network (t3, m7g, c, r, g)"],
        ["User data", "A script that runs at first boot"],
        ["Instance profile", "Gives the instance an IAM role"],
        ["IMDSv2", "Token-based metadata. Require it"],
    ], [0.25, 0.75], size=20)
    d.table("Purchase options", ["Option", "Notes"], [
        ["On-demand", "Per second, no commitment, highest price"],
        ["Savings Plans / Reserved", "One or three years, a discount for the steady base"],
        ["Spot", "Spare capacity, large discount, can be interrupted"],
        ["Graviton (Arm)", "Often better price and performance"],
    ], [0.3, 0.7], size=21)
    diagram_stack(d)
    d.table("Auto Scaling group", ["Setting", "Meaning"], [
        ["min / desired / max", "Smallest, target, and largest size"],
        ["Subnets", "Spread across AZs"],
        ["Health check type", "ELB when a load balancer is in front"],
        ["Grace period", "Time for a new instance to boot"],
        ["Target tracking", "Keep CPU near 50 percent"],
        ["Instance refresh", "Rolling replacement after a template change"],
    ], [0.35, 0.65], size=20)
    d.picture("Self-healing (animated)",
              gif_path("08-aws/class-33-ec2-asg-alb", "asg-heal.gif"),
              "Press F5 (slideshow) to play. ELB health checks catch a dead app, not only a dead VM.")
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["Health check path returns 404", "A simple open path such as /health"],
        ["EC2 health checks behind an ALB", "ELB health checks"],
        ["Grace period too short", "The ASG kills instances still booting"],
        ["App SG open to the world", "Allow only the ALB's security group"],
        ["Stack left running", "It bills hourly. Delete it"],
    ], [0.45, 0.55], size=20)
    d.code("POC: create, break, heal, delete", """
./create-stack.sh                  # launch template, target group, ALB, ASG (cost: cents per hour)
source ~/.devops-course/app.env
for i in $(seq 1 10); do curl -s http://$ALB_DNS/ | grep Instance; done   # two instance IDs
aws ec2 terminate-instances --instance-ids $ID                          # kill one
aws elbv2 describe-target-health --target-group-arn $TG_ARN             # watch it recover
./delete-stack.sh ; ../../class-32-vpc-and-security-groups/poc/delete-vpc.sh
""", size=15)
    interview(d, [
        ["Targets are unhealthy?", "Read the reason code, then health path and port, security groups, app logs, and the grace period"],
        ["Deploy a new version without downtime?", "A new launch template version plus an instance refresh with a minimum healthy percentage, or blue/green"],
        ["Why require IMDSv2?", "It blocks SSRF attacks that steal the instance role credentials"],
    ])
    d.bullets("Recap", [
        "A launch template defines the instance. The ASG keeps N healthy copies across AZs",
        "The ALB routes and health-checks. Use ELB health checks in the ASG",
        "Create, test, and delete: it bills by the hour",
        "Next class: S3 and RDS",
    ])
    return d.save(out("08-aws/class-33-ec2-asg-alb/slides/class-33-ec2-asg-alb.pptx"))


# --------------------------------------------------------------------- 34
def class34():
    d = Deck("Class 34: S3 and RDS")
    d.title_slide("S3 and RDS", "Objects and managed databases",
                  "Class 34  |  Week 7 Thursday  |  60 minutes")
    d.bullets("Today's goals", [
        "Create a secure S3 bucket with versioning and lifecycle rules",
        "Share an object with a presigned URL",
        "Explain RDS, Multi-AZ, backups, and security",
        "Know the cost drivers of both",
    ])
    d.table("S3 concepts", ["Concept", "Meaning"], [
        ["Bucket / key", "Globally unique name / the full object name. Folders are only a naming habit"],
        ["Versioning", "Keeps old versions. Needs a lifecycle rule for old ones"],
        ["Lifecycle", "Move to cheaper classes or delete after N days"],
        ["Block Public Access", "Keep it on"],
        ["Bucket policy", "Resource policy, for example TLS only"],
        ["Presigned URL", "A temporary link to one object"],
    ], [0.25, 0.75], size=18)
    d.table("Storage classes", ["Class", "Use"], [
        ["Standard", "Frequent access"],
        ["Intelligent-Tiering", "Unknown or changing access"],
        ["Standard-IA / One Zone-IA", "Rare reads, retrieval fee"],
        ["Glacier Instant / Flexible / Deep Archive", "Archives, from milliseconds to hours or days"],
    ], [0.45, 0.55], size=21)
    d.code("A secure bucket", """
aws s3api put-public-access-block --bucket $BUCKET --public-access-block-configuration \\
  BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true
aws s3api put-bucket-versioning --bucket $BUCKET --versioning-configuration Status=Enabled
aws s3api put-bucket-lifecycle-configuration --bucket $BUCKET --lifecycle-configuration file://lifecycle.json
aws s3api put-bucket-policy --bucket $BUCKET --policy file://policy.json    # deny non-TLS
aws s3 presign s3://$BUCKET/docs/note.txt --expires-in 120
""", size=15)
    diagram_data(d)
    d.table("RDS features", ["Feature", "Meaning"], [
        ["Multi-AZ", "Synchronous standby, automatic failover. For availability"],
        ["Read replica", "Asynchronous copy to scale reads"],
        ["Automated backups", "Point-in-time recovery inside the retention window"],
        ["Snapshots", "Manual backups that stay until deleted"],
        ["Encryption", "KMS, chosen at creation"],
        ["Managed password", "Stored and rotated in Secrets Manager"],
    ], [0.28, 0.72], size=19)
    d.table("Common mistakes", ["Mistake", "Fix"], [
        ["A public bucket or database", "Block Public Access. Private subnets, SG from the app"],
        ["Versioning with no lifecycle", "Expire noncurrent versions"],
        ["Single-AZ production database", "Multi-AZ"],
        ["A restore never tested", "Run restore drills"],
        ["A lab database left running", "Delete it. It bills hourly"],
    ], [0.45, 0.55], size=20)
    d.code("POC: delete, recover, and a local database", """
aws s3 rm s3://$BUCKET/docs/note.txt                    # a delete marker is added
aws s3api delete-object --bucket $BUCKET --key docs/note.txt --version-id $MARKER   # back

docker run -d --name pg -e POSTGRES_PASSWORD=devpass postgres:16
docker exec pg pg_dump -U postgres postgres > backup.sql
docker exec -i pg psql -U postgres < backup.sql          # restore
""", size=16)
    interview(d, [
        ["How do you secure a bucket?", "Block Public Access, encryption, TLS-only policy, least-privilege IAM, versioning, logging"],
        ["Multi-AZ vs read replica?", "Multi-AZ is for availability (failover). A replica is for read scaling"],
        ["A bucket was made public by mistake?", "Block Public Access, review logs, rotate secrets, notify security, add guardrails"],
    ])
    d.bullets("Recap", [
        "S3: versioning, lifecycle, encryption, Block Public Access. Watch requests and egress",
        "RDS: private subnets, Multi-AZ, backups, secrets in Secrets Manager",
        "Test restores. Delete lab databases",
        "Next class: cost and FinOps",
    ])
    return d.save(out("08-aws/class-34-s3-and-rds/slides/class-34-s3-and-rds.pptx"))


# --------------------------------------------------------------------- 35
def class35():
    d = Deck("Class 35: Cost and FinOps")
    d.title_slide("Cost, Budgets, and FinOps", "See it, cap it, cut it. Week 7 wrap-up",
                  "Class 35  |  Week 7 Friday  |  60 minutes")
    d.bullets("Today's goals", [
        "Know where AWS cost comes from",
        "Create budgets, tags, and anomaly alerts",
        "Find idle resources and cut waste",
        "Write the Week 7 architecture and cost document",
    ])
    d.table("Where the money goes", ["Meter", "Examples"], [
        ["Compute", "EC2 hours, Fargate, Lambda duration"],
        ["Storage", "S3 GB-months, EBS, snapshots, RDS storage"],
        ["Network", "Internet egress, NAT gateway data, cross-AZ, load balancer hours"],
        ["Requests and features", "S3 requests, KMS calls, log ingestion"],
    ], [0.25, 0.75], size=21)
    d.bullets("Resources that bill while idle", [
        "NAT gateways and load balancers",
        "Public IPv4 addresses and interface endpoints",
        "RDS instances and unattached Elastic IPs",
        "Unattached EBS volumes and old snapshots",
        "Stopped instances still pay for their disks",
    ], size=24)
    d.table("Tools", ["Tool", "Use"], [
        ["Cost Explorer", "Charts by service, account, region, usage type, tag"],
        ["Budgets", "Alerts on actual or forecast cost"],
        ["Anomaly Detection", "Alerts for unusual spend"],
        ["Cost allocation tags", "Spend per project or team (activate them)"],
        ["Pricing Calculator", "Estimate a design before building"],
        ["Compute Optimizer", "Right-sizing recommendations"],
    ], [0.3, 0.7], size=19)
    d.table("Ways to save", ["Lever", "What to do"], [
        ["Delete idle", "Weekly scan for unused resources"],
        ["Right-size", "Use metrics, move to smaller or Graviton"],
        ["Schedule", "Dev and test off outside working hours"],
        ["Commit", "Savings Plans for the measured steady base"],
        ["Spot", "Stateless, interruption-tolerant work"],
        ["Network", "Gateway endpoints, fewer NAT gateways, caching"],
    ], [0.25, 0.75], size=20)
    diagram_cost(d)
    d.code("POC: budget and a waste scan", """
aws budgets create-budget --account-id $ACCOUNT_ID \\
  --budget file://budget.json --notifications-with-subscribers file://notifications.local.json
./find-waste.sh                        # read-only: volumes, IPs, NAT, ALBs, instances, RDS
python3 cost-estimate.py               # fill in real prices first
""", "Then write docs/aws-architecture.md: diagram, IAM roles, SG table, cost estimate, savings options.", size=18)
    interview(d, [
        ["The AWS bill rose 40 percent?", "Detect, attribute by service and usage type, locate the resource, check CloudTrail, act safely, then add alerts"],
        ["Cut dev and test cost by half?", "Schedule off, smaller types, Spot, shared clusters, auto-delete ephemeral environments"],
        ["When is a Savings Plan a bad idea?", "When usage is unmeasured or likely to drop. Commit only to the steady base"],
    ])
    d.bullets("Recap and next week", [
        "Idle resources still bill. Tag, budget, and review every week",
        "Cost spike: detect, attribute, locate, correlate, act, prevent",
        "Week 8: Python for DevOps, boto3, automation, and cloud migration",
        "Merge your architecture document through a pull request",
    ])
    return d.save(out("08-aws/class-35-cost-and-finops/slides/class-35-cost-and-finops.pptx"))


if __name__ == "__main__":
    gifs_aws.assume_role_gif(gif_path("08-aws/class-31-iam-and-least-privilege", "assume-role.gif"))
    gifs_aws.asg_heal_gif(gif_path("08-aws/class-33-ec2-asg-alb", "asg-heal.gif"))
    warnings = []
    for fn in (class31, class32, class33, class34, class35):
        warnings += [f"{fn.__name__}: {x}" for x in fn()]
    print("Built 5 decks.")
    for line in warnings:
        print("WARN", line)

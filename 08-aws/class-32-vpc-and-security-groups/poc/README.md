# POC 32: Build a three-tier VPC with the AWS CLI

**Goal:** Create a VPC with public and private subnets in two AZs, an internet gateway, route tables, and layered security groups. Then inspect it and delete it.
**Time:** 30 min
**Track:**
- **AWS:** your own account. **Cost: free.** A VPC, subnets, route tables, security groups, and an internet gateway have no charge. This lab creates **no** NAT gateway, no EC2, and no Elastic IP.
- **Local (free):** run the same scripts against **moto** (see the [AWS README](../../README.md)). It checks that your commands and ordering are right. It does not carry traffic.

Files: [create-vpc.sh](create-vpc.sh) and [delete-vpc.sh](delete-vpc.sh).

## Part A: read before you run

Open `create-vpc.sh` and answer on paper:

1. Which CIDR does the VPC have, and how many addresses does one /24 subnet have?
2. Which subnets are public, and what makes them public?
3. Which security group may reach the database, and on which port?

## Part B: create it

```bash
aws sts get-caller-identity
export AWS_REGION=<your-region>
chmod +x create-vpc.sh delete-vpc.sh
./create-vpc.sh
```

Local with moto:

```bash
pip install "moto[server]"
moto_server -p 5000 &
export AWS_ENDPOINT_URL=http://localhost:5000 AWS_ACCESS_KEY_ID=test AWS_SECRET_ACCESS_KEY=test AWS_REGION=us-east-1
./create-vpc.sh
```

Expected: a list of IDs saved in `~/.devops-course/vpc.env`.

## Part C: inspect it

```bash
source ~/.devops-course/vpc.env
aws ec2 describe-vpcs --region $REGION --vpc-ids $VPC_ID \
  --query 'Vpcs[0].[VpcId,CidrBlock]' --output text
aws ec2 describe-subnets --region $REGION --filters Name=vpc-id,Values=$VPC_ID \
  --query 'Subnets[].[Tags[?Key==`Name`]|[0].Value,CidrBlock,AvailabilityZone,MapPublicIpOnLaunch,AvailableIpAddressCount]' --output table
aws ec2 describe-route-tables --region $REGION --filters Name=vpc-id,Values=$VPC_ID \
  --query 'RouteTables[].[Tags[?Key==`Name`]|[0].Value,Routes[].[DestinationCidrBlock,GatewayId]]' --output json
aws ec2 describe-security-groups --region $REGION --filters Name=vpc-id,Values=$VPC_ID \
  --query 'SecurityGroups[?GroupName!=`default`].[GroupName,IpPermissions[].[FromPort,UserIdGroupPairs[0].GroupId,IpRanges[0].CidrIp]]' --output json
```

Check:

- `AvailableIpAddressCount` is 251 for a /24 (AWS reserves 5).
- Only `course-public-rt` has a route `0.0.0.0/0` to `igw-...`.
- `course-db-sg` allows 5432 **from `course-app-sg`**, not from a CIDR.

## Part D: draw it

Draw the VPC on paper or with a tool (draw.io): the two AZs, the four subnets, the route tables, the IGW, and the three security groups with arrows showing which tier may talk to which. Put the drawing in your portfolio repo as `docs/vpc.png`. This is what you will explain in interviews.

## Part E: break it on purpose (thought exercise, no commands needed)

For each, write the symptom:

1. You remove the `0.0.0.0/0` route from `course-public-rt`.
2. You add `0.0.0.0/0` to the database security group on 5432.
3. You launch an instance in a private subnet and try to `dnf update`.
4. You create a subnet that overlaps another one.

## Verify

- The VPC, four subnets, an IGW, two route tables, and three security groups exist, all tagged `Project=devops-course`.
- You can explain what makes a subnet public and why the database SG uses a source group.

## Cleanup (do it now)

```bash
./delete-vpc.sh
aws ec2 describe-vpcs --region $AWS_REGION --filters Name=tag:Project,Values=devops-course \
  --query 'Vpcs[].VpcId' --output text      # should print nothing
```

If you need the VPC for Class 33, keep it and delete it at the end of Class 33. Unset the moto variables (`unset AWS_ENDPOINT_URL`) before using your real account.

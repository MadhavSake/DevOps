# Solutions: Class 32

**1.** A public subnet has a route in its route table that sends `0.0.0.0/0` to an internet gateway. A private subnet has no such route.

**2.** 251. AWS reserves five addresses in every subnet: network address, VPC router, DNS, one for future use, and the broadcast address.

**3.** A stateful firewall remembers connections. When a request is allowed in, the reply is allowed out automatically, with no separate rule.

**4.** NAT gateway (hourly and per GB processed), public IPv4 addresses (hourly), interface VPC endpoints (hourly per AZ plus data), cross-AZ and internet data transfer.

**5.** Example for `10.20.0.0/16`: public `10.20.0.0/24`, `10.20.1.0/24`, `10.20.2.0/24`; app `10.20.10.0/24`, `10.20.11.0/24`, `10.20.12.0/24`; data `10.20.20.0/24`, `10.20.21.0/24`, `10.20.22.0/24`.
```python
import ipaddress
vpc = ipaddress.ip_network("10.20.0.0/16")
for c in ["10.20.0.0/24", "10.20.10.0/24", "10.20.20.0/24"]:
    n = ipaddress.ip_network(c); print(c, n.subnet_of(vpc), n.num_addresses - 5)
```

**6.**
```bash
aws ec2 create-vpc-endpoint --vpc-id $VPC_ID --service-name com.amazonaws.$REGION.s3 \
  --vpc-endpoint-type Gateway --route-table-ids $RT_PRIV
```
Gateway endpoints for S3 and DynamoDB have no hourly charge or data charge. Private subnets can reach S3 without a NAT gateway, which removes NAT data processing charges for that traffic and keeps it off the internet.

**7.** `alb-sg`: inbound 80 and 443 from `0.0.0.0/0`. `app-sg`: inbound 80 from `alb-sg` (no 22). `db-sg`: inbound 5432 from `app-sg`. For Session Manager the instance needs an instance role with `AmazonSSMManagedInstanceCore`, and **outbound** HTTPS (443) to the SSM endpoints (through a NAT gateway or interface endpoints for `ssm`, `ssmmessages`, and `ec2messages`). Security groups allow all outbound by default.

**8.** `aws ec2 create-flow-logs --resource-type VPC --resource-ids $VPC_ID --traffic-type REJECT --log-destination-type cloud-watch-logs --log-group-name vpc-flow --deliver-logs-permission-arn <role-arn>`. Look for `REJECT` lines. Delete the flow log and the log group afterward.

**9.** A CIDR rule allows any host in that range, now and in the future, including hosts that should not have access. A security group rule allows exactly the network interfaces that carry that group, so it follows instances as they scale and change IPs.

**10.** (1) The instance has a public IPv4 or Elastic IP. (2) The subnet's route table has `0.0.0.0/0` to the internet gateway. (3) The IGW is attached to the VPC. (4) The security group allows the outbound traffic (default allows all). (5) The network ACL allows outbound and the return ports (ephemeral 1024 to 65535).

**11.** A private subnet has no route to the internet, so it needs a NAT gateway in a public subnet (and a route `0.0.0.0/0` to it) or VPC endpoints for specific AWS services. One NAT per AZ is more available and avoids cross-AZ charges but costs more per hour. One shared NAT is cheaper in dev but is a single point of failure and has cross-AZ traffic charges.

**12.** Enable VPC Flow Logs (or look at the NAT gateway metrics `BytesOutToDestination`) to see the top talkers, and Cost Explorer filtered by `NatGateway-Bytes`. Reduce traffic with gateway and interface endpoints for AWS services (S3, ECR), caching of downloads and package mirrors, moving chatty workloads, compression, and putting heavy S3 traffic on the gateway endpoint.

**13.** Declare: `aws_vpc`, `aws_subnet` (four), `aws_internet_gateway`, `aws_route_table` (two) and `aws_route`, `aws_route_table_association` (four), `aws_security_group` (three) with `aws_vpc_security_group_ingress_rule`. Dependencies (create VPC before subnets, delete in reverse order) are implicit from references, so Terraform orders the work and the destroy for you.

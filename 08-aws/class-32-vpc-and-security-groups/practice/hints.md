# Hints: Class 32

- **Task 1:** Look at the route table: a route to an internet gateway.
- **Task 2:** 256 minus 5 reserved addresses (network, router, DNS, future use, broadcast).
- **Task 3:** The response to an allowed request is allowed automatically.
- **Task 4:** NAT gateways (hourly plus per GB), public IPv4 addresses, interface endpoints, cross-AZ and internet data transfer.
- **Task 5:** Use `/24` blocks such as `10.20.0.0/24`, `10.20.1.0/24`, ... or `/20` for bigger tiers.
- **Task 6:** `aws ec2 create-vpc-endpoint --vpc-id ... --service-name com.amazonaws.REGION.s3 --route-table-ids ...`.
- **Task 7:** Session Manager needs outbound HTTPS (443) to the SSM endpoints, through a NAT or interface endpoints, and an instance role with `AmazonSSMManagedInstanceCore`.
- **Task 9:** A CIDR rule matches any address in the range. A security group rule matches whatever instances currently have that group.
- **Task 10:** Instance needs a public IP (or Elastic IP), and the subnet route table needs a route to the IGW.
- **Task 11:** Private subnets need a NAT gateway or endpoints for outbound access.
- **Task 12:** Flow Logs show source, destination, and bytes. Use the largest talkers.

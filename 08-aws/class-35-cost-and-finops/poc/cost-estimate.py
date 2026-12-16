"""A small monthly cost estimator for the Week 7 architecture.

The prices below are PLACEHOLDERS. Look up the current prices for your region on the AWS pricing
pages (or in the AWS Pricing Calculator) and replace them before you trust the result.

Run:  python3 cost-estimate.py
"""

HOURS_PER_MONTH = 730

# --- replace these with real prices for your region (USD) ---
PRICES = {
    "ec2_t3_micro_per_hour": 0.0,
    "alb_per_hour": 0.0,
    "alb_lcu_per_hour": 0.0,
    "nat_gateway_per_hour": 0.0,
    "nat_per_gb": 0.0,
    "public_ipv4_per_hour": 0.0,
    "ebs_gp3_per_gb_month": 0.0,
    "s3_standard_per_gb_month": 0.0,
    "rds_t3_micro_per_hour": 0.0,
    "rds_storage_per_gb_month": 0.0,
    "data_transfer_out_per_gb": 0.0,
}

# --- the design you are estimating ---
DESIGN = {
    "ec2_instances": 2,
    "albs": 1,
    "alb_lcus": 1,
    "nat_gateways": 0,
    "nat_gb_per_month": 0,
    "public_ipv4_addresses": 2,
    "ebs_gb": 2 * 8,
    "s3_gb": 50,
    "rds_instances": 1,
    "rds_storage_gb": 20,
    "multi_az": False,
    "egress_gb": 20,
}


def estimate():
    p, d = PRICES, DESIGN
    rds_multiplier = 2 if d["multi_az"] else 1
    lines = [
        ("EC2 instances", d["ec2_instances"] * p["ec2_t3_micro_per_hour"] * HOURS_PER_MONTH),
        ("Application Load Balancer (hours)", d["albs"] * p["alb_per_hour"] * HOURS_PER_MONTH),
        ("Application Load Balancer (LCU)", d["alb_lcus"] * p["alb_lcu_per_hour"] * HOURS_PER_MONTH),
        ("NAT gateways (hours)", d["nat_gateways"] * p["nat_gateway_per_hour"] * HOURS_PER_MONTH),
        ("NAT gateway data", d["nat_gb_per_month"] * p["nat_per_gb"]),
        ("Public IPv4 addresses", d["public_ipv4_addresses"] * p["public_ipv4_per_hour"] * HOURS_PER_MONTH),
        ("EBS gp3 volumes", d["ebs_gb"] * p["ebs_gp3_per_gb_month"]),
        ("S3 storage", d["s3_gb"] * p["s3_standard_per_gb_month"]),
        ("RDS instance", d["rds_instances"] * p["rds_t3_micro_per_hour"] * HOURS_PER_MONTH * rds_multiplier),
        ("RDS storage", d["rds_storage_gb"] * p["rds_storage_per_gb_month"] * rds_multiplier),
        ("Data transfer out", d["egress_gb"] * p["data_transfer_out_per_gb"]),
    ]
    total = sum(cost for _, cost in lines)
    return lines, total


if __name__ == "__main__":
    lines, total = estimate()
    if not any(PRICES.values()):
        print("All prices are 0. Fill in PRICES with real values first.\n")
    width = max(len(name) for name, _ in lines)
    for name, cost in lines:
        print(f"{name:<{width}}  {cost:>10.2f} USD")
    print("-" * (width + 16))
    print(f"{'Total per month':<{width}}  {total:>10.2f} USD")

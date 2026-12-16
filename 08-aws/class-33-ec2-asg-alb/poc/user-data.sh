#!/bin/bash
# Runs once at first boot (as root). Starts a tiny web page that shows the instance ID and AZ.
# It uses IMDSv2 (token first), because the launch template requires it.
TOKEN=$(curl -s -X PUT "http://169.254.169.254/latest/api/token" \
  -H "X-aws-ec2-metadata-token-ttl-seconds: 300")
ID=$(curl -s -H "X-aws-ec2-metadata-token: $TOKEN" http://169.254.169.254/latest/meta-data/instance-id)
AZ=$(curl -s -H "X-aws-ec2-metadata-token: $TOKEN" http://169.254.169.254/latest/meta-data/placement/availability-zone)

mkdir -p /opt/web
cat > /opt/web/index.html <<HTML
<h1>Hello from the course web tier</h1>
<p>Instance: $ID</p>
<p>Availability zone: $AZ</p>
HTML

cd /opt/web || exit 1
nohup python3 -m http.server 80 > /var/log/web.log 2>&1 &

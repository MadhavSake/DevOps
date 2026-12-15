#!/usr/bin/env bash
# Demo app for the troubleshooting POC. It needs /etc/webapp/app.conf to start.
set -eu

CONF=/etc/webapp/app.conf

if [ ! -f "$CONF" ]; then
  echo "ERROR config file $CONF not found" >&2
  exit 1
fi

if [ ! -r "$CONF" ]; then
  echo "ERROR cannot read $CONF (permission denied)" >&2
  exit 1
fi

PORT=$(grep '^PORT=' "$CONF" | cut -d= -f2)
echo "INFO webapp started on port ${PORT:-8080}"

while true; do
  echo "INFO heartbeat"
  sleep 10
done

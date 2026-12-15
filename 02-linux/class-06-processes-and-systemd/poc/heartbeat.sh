#!/usr/bin/env bash
# Prints a heartbeat line every 5 seconds. systemd sends stdout to the journal.
set -eu

while true; do
  echo "heartbeat $(date '+%F %T')"
  sleep 5
done

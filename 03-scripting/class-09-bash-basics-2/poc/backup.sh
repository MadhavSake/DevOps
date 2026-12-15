#!/usr/bin/env bash
# Usage: ./backup.sh <source_dir> <backup_dir>
# Creates <backup_dir>/<name>-<timestamp>.tar.gz and keeps only the 3 newest backups.
set -euo pipefail

KEEP=3

src="${1:?usage: $0 <source_dir> <backup_dir>}"
dest="${2:?usage: $0 <source_dir> <backup_dir>}"

log() { echo "$(date '+%F %T') $*"; }

if [ ! -d "$src" ]; then
  log "ERROR source directory $src not found" >&2
  exit 1
fi

mkdir -p "$dest"
name=$(basename "$src")
stamp=$(date +%Y%m%d-%H%M%S)
file="$dest/${name}-${stamp}.tar.gz"

tar -czf "$file" -C "$(dirname "$src")" "$name"
log "INFO created $file"

# rotation: keep only the newest $KEEP backups of this source.
# The timestamp in the name sorts oldest to newest, and a glob is sorted by name.
files=("$dest/${name}"-*.tar.gz)
total=${#files[@]}
if [ "$total" -gt "$KEEP" ]; then
  for old in "${files[@]:0:$((total - KEEP))}"; do
    rm -- "$old"
    log "INFO removed old backup $old"
  done
fi

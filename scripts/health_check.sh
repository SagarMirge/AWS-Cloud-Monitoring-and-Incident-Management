#!/usr/bin/env bash
# Basic Linux host health summary. Run on a Linux machine.
set -euo pipefail

echo "=== Host health check ==="
echo "Timestamp: $(date -Is)"
echo "Hostname:  $(hostname)"
echo

echo "--- CPU load ---"
if command -v uptime >/dev/null 2>&1; then
  uptime
else
  echo "uptime command not available"
fi
echo

echo "--- Memory ---"
if command -v free >/dev/null 2>&1; then
  free -h
else
  echo "free command not available"
fi
echo

echo "--- Disk usage ---"
df -h
echo

echo "--- Top processes by CPU ---"
ps -eo pid,comm,%cpu,%mem --sort=-%cpu | head -n 6
echo "=== Check complete ==="

#!/usr/bin/env bash
# Blocks until the engine answers. On macOS, Colima restarts Docker at the end of its start,
# so wait for Colima itself to finish first.
set -euo pipefail
if [ "$RUNNER_OS" = macOS ]; then
  while pgrep -qf "colima start"; do sleep 5; done
  colima status || { cat "$RUNNER_TEMP/colima.log"; exit 1; }
fi
for _ in $(seq 120); do
  if docker info >/dev/null 2>&1; then
    docker version --format 'Docker {{.Server.Version}} ({{.Server.Os}}/{{.Server.Arch}})'
    if [ "$RUNNER_OS" = macOS ]; then bash "$(dirname "$0")/clean.sh"; fi
    exit 0
  fi
  sleep 5
done
echo "::error::The container engine never answered"
exit 1

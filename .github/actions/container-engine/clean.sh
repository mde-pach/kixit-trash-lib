#!/usr/bin/env bash
# Empties the engine but keeps the images: a cached macOS VM must not bring back the containers,
# volumes and networks of the run that saved it.
set -euo pipefail
ids=$(docker ps -aq)
if [ -n "$ids" ]; then
  # shellcheck disable=SC2086 # one id per word
  docker rm -f $ids >/dev/null
fi
docker volume prune -af >/dev/null
docker network prune -f >/dev/null

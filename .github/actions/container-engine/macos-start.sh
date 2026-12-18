#!/usr/bin/env bash
# Starts Colima (Lima + QEMU, emulated) in the background and points docker, compose and
# Testcontainers at it. wait.sh blocks until it is ready.
set -euo pipefail
export HOMEBREW_NO_AUTO_UPDATE=1 HOMEBREW_NO_INSTALL_CLEANUP=1
brew install --quiet qemu lima colima docker docker-compose
mkdir -p ~/.docker/cli-plugins
ln -sfn "$(brew --prefix)/opt/docker-compose/bin/docker-compose" ~/.docker/cli-plugins/docker-compose

nohup colima start --arch aarch64 --vm-type qemu --cpu 3 --memory 6 --disk 30 \
  > "$RUNNER_TEMP/colima.log" 2>&1 &

# A new cache each week, saved from pushes only (pull requests read the default branch's)
key="kixit-colima-1-$RUNNER_ARCH-$(date +%G-%V)"
save=false
if [ "${RESTORED:-}" != "$key" ] && [ "$GITHUB_EVENT_NAME" != pull_request ]; then save=true; fi
{
  echo "DOCKER_HOST=unix://$HOME/.colima/default/docker.sock"
  echo "TESTCONTAINERS_DOCKER_SOCKET_OVERRIDE=/var/run/docker.sock"
  echo "TESTCONTAINERS_HOST_OVERRIDE=127.0.0.1"
  echo "KIXIT_VM_KEY=$key"
  echo "KIXIT_VM_SAVE=$save"
} >> "$GITHUB_ENV"

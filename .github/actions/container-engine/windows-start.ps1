# Docker in WSL2 also listens on TCP so the Windows side can reach it, and /c, /d... mirror
# /mnt/c, /mnt/d... so the Windows paths compose sends for bind mounts exist in the engine.
$ErrorActionPreference = 'Stop'
Import-Module $Env:WSL_TOOLS_MODULE_PATH
$tcp = "[Service]\nExecStart=\nExecStart=/usr/bin/dockerd -H unix:///var/run/docker.sock -H tcp://0.0.0.0:2375\n"
Invoke-Wsl -CheckExitCode -Command (@(
  "mkdir -p /etc/systemd/system/docker.service.d"
  "printf '$tcp' > /etc/systemd/system/docker.service.d/tcp.conf"
  "{ (systemctl daemon-reload && systemctl restart docker) || { pkill dockerd; sleep 2; nohup dockerd -H unix:///var/run/docker.sock -H tcp://0.0.0.0:2375 >/var/log/dockerd.log 2>&1 & }; }"
  'for d in /mnt/?; do l=/${d#/mnt/}; mkdir -p $l && mount --bind $d $l; done'
) -join ' && ')
"DOCKER_HOST=tcp://$($Env:WSL_IP):2375" | Out-File -Append $Env:GITHUB_ENV
"COMPOSE_CONVERT_WINDOWS_PATHS=1" | Out-File -Append $Env:GITHUB_ENV

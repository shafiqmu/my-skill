---
name: remote-agent-vps-deployment
description: "Deploy and operate an AI agent as a 24/7 background Linux VPS service: SSH hardening, systemd unit, bootstrap checklist, and provider gotchas."
version: 1.0.0
metadata:
  hermes:
    tags: [vps, deployment, linux, systemd, remote, ssh]
---

# Remote Agent VPS Deployment

Canonical procedure for deploying Hermes or similar AI agents as a persistent
24/7 background service on a Linux VPS (Ubuntu/Debian).

## Provider notes

- **Tencent Cloud Lighthouse:** browser terminal (OrcaTerm) often opens with an
  empty-password login modal even after a password reset. Use direct SSH
  (`ssh ubuntu@<IP>`) with the console-reset password for first access; it is
  more reliable.
- Obtain the public IP, instance name, and reset password from the provider
  console before starting.

## Bootstrap checklist

1. SSH in as the default provider user (often `root` or `ubuntu`).
2. Create a dedicated deploy user with sudo.
```bash
adduser deployuser
usermod -aG sudo deployuser
```
3. Copy SSH keys from your workstation to the deploy user.
4. Disable password SSH auth and root login.
```bash
sudo nano /etc/ssh/sshd_config
# PermitRootLogin no
# PasswordAuthentication no
# AllowUsers deployuser
sudo systemctl restart sshd
```
5. Optionally add console Security Group firewall rules for 22/80/443
   alongside OS-level `ufw` rules, then `sudo ufw enable`.

## Systemd service template

Reference: `templates/systemd-hermes.service`

```ini
[Unit]
Description=Hermes Agent
After=network.target

[Service]
Type=simple
User=deployuser
WorkingDirectory=/home/deployuser
ExecStart=/usr/bin/hermes
Restart=always
RestartSec=10
Environment=NODE_ENV=production

[Install]
WantedBy=multi-user.target
```

Enable and verify:
```bash
sudo systemctl daemon-reload
sudo systemctl enable hermes
sudo systemctl start hermes
sudo systemctl status hermes
journalctl -u hermes -f
```

## Recommended remote bootstrap order

1. SSH in as `ubuntu` / `root`.
2. Create `deployuser`, copy SSH key, switch to `deployuser`.
3. Install Node.js LTS, install Hermes, run `hermes setup` interactively.
4. Verify foreground run works before wrapping with systemd.
5. Add systemd unit, enable, start, tail logs.

## Why this matters

- Using a deploy user avoids exposing root.
- `Restart=always` keeps the agent alive through process or network drops.
- Confirming the foreground run first catches config issues before the supervisor hides them.

## Provider-specific pitfalls

**Tencent Cloud Lighthouse**
- OrcaTerm browser login commonly opens a password-prompt modal even after a console password reset. First access is more reliable via direct SSH: `ssh ubuntu@<IP>` using the password from the console instance card or internal message.
- NPM on Lighthouse-sourced images may be pinned to a Tencent mirror that lacks Hermes/third-party packages. Fix with:
  - `npm install -g <pkg> --registry=https://registry.npmjs.org/`
  - Or install Hermes via the official installer: `curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash`
- If `hermes` is installed under `~/.local/bin` but `command not found`, export PATH: `echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc && source ~/.bashrc`.

**9Router headless caveat**
- Running `9router` without flags opens the terminal UI and exits; it is not the API server.
- API-server mode: `nohup 9router -n -l > 9router.log 2>&1 &`
- Defaults: dashboard `http://localhost:20128`, API `http://localhost:20128/v1`.
- For local-only binding, add `--host 127.0.0.1`; otherwise it advertises the VPS internal IP.

## Gateway troubleshooting

**Telegram polling conflict**
- Symptom: `Telegram polling conflict - make sure that only one bot instance is running`
- Fix: `pkill -f hermes && hermes gateway start`. Duplicate processes cause Telegram to terminate previous `getUpdates` sessions.

**Model/provider not configured**
- Symptom: `Primary provider auth failed: No inference provider configured`
- Fix: `hermes model` to choose a provider/model, or set `model.provider` / `model.api_key` via `hermes config set`. Without this, the gateway cannot generate replies.
  supervisor hides them.

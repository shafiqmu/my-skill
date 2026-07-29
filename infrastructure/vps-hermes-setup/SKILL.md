---
name: vps-hermes-setup
description: "Provision a VPS and run Hermes Agent 24/7 with messaging gateway, messaging platform pairing, and router/proxy integration on Linux VPS."
version: "1.0.0"
---

# VPS Hermes Setup

Run Hermes as a persistent 24/7 service on a Linux VPS, with Telegram or WhatsApp gateway. This skill encodes the actual workflow that succeeded on Tencent Lighthouse 2vCPU/2GB Ubuntu 24.04.

## Audience

- Windows operator managing a small Linux VPS/cloud instance
- Stuck at "hermes: command not found" or runtime refuse
- Needs short, action-oriented steps, not background theory

## Non-goals/sec

- Do not introduce an app with app name or its tool-specific terminology as a universal rule.
- Do not publish credentials from a failed request into chat or config files.
- Do not claim something is broken without retrying or substituting a stable alternative.
- Do not stop after writing a stub; verify with real tool output.

## Workflow

### 1. VPS bootstrap

```bash
# update + create non-root user
sudo apt update && sudo apt upgrade -y && sudo reboot

sudo adduser pongo
sudo usermod -aG sudo pongo

# SSH key copy from Windows Git Bash:
# ssh-copy-id pongo@129.226.216.84
```

Hardening:
```bash
sudo ufw allow ssh && sudo ufw allow http && sudo ufw allow https && sudo ufw enable
sudo apt install fail2ban unattended-upgrades -y
```

### 2. Hermes install

Use the official installer:
```bash
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
```

If `hermes` is still not on PATH:
```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

Test:
```bash
hermes --version
```

### 3. Telegram gateway (recommended first)

```bash
hermes gateway setup
```

Choose Telegram. Required inputs:
- Telegram bot token from @BotFather
- Allowed user IDs: numeric ID(s), comma-separated
- Home chat ID (for cron/delivery): same user ID for Telegram DMs

Preserve a non-empty allowlist for personal bot use.

Enable lifetime after logout:
```bash
sudo loginctl enable-linger $USER
```

Start / restart:
```bash
hermes gateway start
# or
systemctl --user restart hermes-gateway
```

### 4. WhatsApp gateway (headless workaround)

`hermes gateway setup` -> WhatsApp. Baileys needs a QR scan. On a headless VPS:
```bash
hermes gateway setup > setup_wa.log 2>&1
cat setup_wa.log | grep -A 20 "QR\|scan"
```

Format rules:
- Allowed user IDs: international number without `+`, spaces, dashes. Example: `62859183870788`
- Home chat ID: `<number>@s.whatsapp.net`. Example: `62859183870788@s.whatsapp.net`

Diagnostics:
```bash
journalctl --user -u hermes-gateway -n 300 | grep -i whatsapp
hermes gateway status
```

### 5. Model setup

```bash
hermes model
```

If nothing validates, or for Nous Portal free workflows:
```bash
hermes auth add nous
```

If that requires a browser on a headless VPS, use OpenRouter instead:
```bash
hermes config set model.provider openrouter
hermes config set model.api_key OPENROUTER_KEY_KAMU
hermes model
# Choose a free model, e.g. google/gemini-2.0-flash-exp:free
```

### 6. 9Router integration (optional, advanced)

9Router v0.5.20 exposes `http://localhost:20128/v1`. On headless VPS, launch in background:
```bash
nohup 9router -n -l > 9router.log 2>&1
```

If it exits immediately, the TUI succeeded but the server/process lifecycle failed. In that case, don't chase 9Router; skip to OpenRouter or a provider key.

Once the API is live, Hermes can point to it:
```bash
hermes config set model.base_url http://localhost:20128/v1
hermes config set model.api_key KEY_FROM_9ROUTER_DASHBOARD
```

### 7. 24/7 service patterns

User service:
```bash
hermes gateway install
systemctl --user enable hermes-gateway
systemctl --user start hermes-gateway
systemctl --user status hermes-gateway
```

Restart semantics:
```bash
hermes gateway restart
journalctl --user -u hermes-gateway -f
```

## Pitfalls

- Telegram polling conflict after multiple starts: restart the gateway.
- OpenRouter free tier hard-capped at 1000 requests/day; rate-limit errors need top-up or a provider swap.
- Windows local machine is NOT the username; don't use hostname for paths.
- Do not paste API keys to chat; use `hermes config set model.api_key KEY` or `~/.hermes/.env`.
- 9Router npm install under Tencent mirror needs `--registry=https://registry.npmjs.org/` or rename registry first.

## Output format expectations

Start with a short issue label/summary, then targeted evidence, then the specific fix. No multipart warmup. Melanjutkan if previous steps succeeded.

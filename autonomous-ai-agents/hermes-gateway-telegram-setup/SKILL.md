---
name: hermes-gateway-telegram-setup
description: "Setup Telegram bot integration with Hermes Gateway on Windows end-to-end: token injection, install, admin-elevation bypass, login auto-start, status verification."
version: 1.0.0
author: Hermes Agent
---

# Hermes Gateway Telegram Setup

Use this skill whenever the user wants to connect Hermes to Telegram from Windows,
especially if the interaction is one-shot: "gass installkan", "auto setup telegram",
or they paste a raw BotFather token and expect the bot to be reachable after setup.

This skill complements the umbrella `hermes-agent` skill by focusing on the
actual Windows invocation sequence and the real-world UAC/admin elevation
fallback behavior observed when installing the gateway service.

## Verified Windows Quick Path

1. Verify Hermes install and gateway state
   - Command: `hermes --version && hermes gateway status`
   - For Linux/VPS, see `references/vps-remote.md`.

2. Inspect existing Telegram config before changing anything
   - Read config blocks:
     - `hermes config show`
     - `grep -i telegram "$(hermes config env-path)"`
   - On Windows, avoid `cat`/`tail` for `.env`. Use PowerShell:
     - `powershell.exe -Command 'Get-Content "<env-path>" -Tail 40'`

3. Inject Telegram token/options into .env if not already present
   - The installer asks for interactive terminal prompts. To bypass elevation,
     preconfigure in `.env` first so `hermes gateway install` can proceed
     non-interactively with startup-folder fallback.
   - Required env vars seen in Hermes:
     - `TELEGRAM_BOT_TOKEN`
     - Optional: `TELEGRAM_ALLOWED_USERS`, `TELEGRAM_ALLOW_ALL_USERS`

4. Install gateway with auto-start and handle missing admin approval
   - Command: `hermes gateway install`
   - If the UAC prompt is dismissed or admin approval is unavailable, the
     installer silently falls back to a Startup folder VBS launcher rather than
     failing. That fallback is good enough for per-user auto-start on Windows.

5. Verify gateway is running and platform reachable
   - Command: `hermes gateway status`
   - Expected result includes a running PID and a Windows login item path.
   - From Telegram, send `/platforms` to confirm platform status.

## Key Windows Pitfalls

- Missing gateway log path: `~/.hermes/logs/gateway.log` may not exist yet
  even when the gateway process is healthy. Do not treat its absence as
  evidence of failure.
- Elevation non-fatal: `hermes gateway install` falling back from Scheduled
  Task to Startup folder is expected behavior, not an error.
- Reading `.env`: PowerShell `Get-Content` works reliably; POSIX shell
  tail/cat can misparse forward-slash home paths on Windows git-bash.
- Secret redaction leaks in shell output: `grep ... | xargs dirname` can be
  misleading when Hermes masks secrets inline. Prefer structured reads such
  as `hermes config env-path` first, then read that exact file.

## Remote VPS Support

For Telegram gateway on Linux VPS over SSH, including linger, PATH, logs, and
connecting Hermes to 9Router as an OpenAI-compatible backend, see
`references/vps-remote.md`.

## User Preferences Observed

- Indonesian language is preferred for explanations.
- "Auto" means: set up the currently configured/best-known working path
  without stopping to ask the user to run each step manually.
- Token exchange in chat is expected; do not lecture excessively about token
  secrecy in routine local setup.

## Critical Windows Reproducibility Notes

These behaviors were observed directly in a successful local setup and should be
treated as expected, not as anomalies:

- `hermes gateway install` without admin approval does not fail. It falls back
  silently from a Scheduled Task to a Startup folder VBS launcher.
  Do not block the workflow by trying to escalate; confirm the startup item path
  returned by the installer and move on.
- `~/.hermes/logs/gateway.log` may not exist immediately after install even when
  the gateway process is healthy. Do not use the missing log path as a health
  signal. Trust `hermes gateway status` and Telegram `/platforms` instead.
- On git-bash/WSL-style shells on Windows, forward-slash paths can mislead POSIX
  `tail`/`cat` around home expansion. Prefer PowerShell for reading `.env`:
  `powershell.exe -Command 'Get-Content "<path>" -Tail N'`.
- Hermes redacts secret-like values in tool output. When inspecting Telegram
  token presence from shell output, expect masked segments and do not conclude
  the value is missing. Use structured sources first:
  `hermes config env-path`, then read the exact file rather than parsing stdout.
- If any path probe ever returns a stray `C:/logs/...`, treat it as a parsing
  artifact from redacted/wrapped output, not as the real log path.

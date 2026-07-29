# Hermes Telegram Gateway on Remote Linux VPS

Use this when running Hermes on a remote VPS over SSH (Ubuntu/Debian) and
setting Telegram as the 24/7 gateway.

## TL;DR sequence

1. SSH into the VPS.
2. Start Hermes setup:
   - `hermes setup`
   - Select **Telegram**.
   - Preference: **manual token** / **allowed user ID** instead of QR if you already have a bot.
3. Finish the setup wizard.
4. Enable lingering so the user service survives SSH logout:
   - `sudo loginctl enable-linger $USER`
5. Verify:
   - Chat the Telegram bot.
   - If silent: `journalctl --user -u hermes-gateway -f`.

## Why linger matters

Without linger, systemd stops the user service when the last login session ends.
On SSH-based VPS usage, that means the gateway dies on disconnect. The setup
wizard already enables lingering for you, but if you reinstalled/reconfigured
manually, verify with:

- `loginctl show-user $USER -p Linger`

If it shows `Linger=no`, rerun:
- `sudo loginctl enable-linger $USER`

## Hermes PATH on VPS installs

The shell installer typically places the launcher in `~/.local/bin`. If your
shell does not find `hermes`:

```bash
export PATH="$HOME/.local/bin:$PATH"
```

Make it permanent by appending the same line to `~/.bashrc` or `~/.profile`.

## Logs

Default log path remains `~/.hermes/logs/gateway.log`, but when debugging live
gateway issues on a user service prefer:

```bash
journalctl --user -u hermes-gateway -f
```

For local terminal issues, prefer:
```bash
hermes gateway status
```

## Connecting Hermes to 9Router

Hermes can talk to 9Router because 9Router exposes an OpenAI-compatible
endpoint. Install/config order:

1. Start and verify 9Router first.
2. Then point Hermes at it:
   - `hermes config set model.base_url http://<9router-host>:<port>/v1`
   - `hermes config set model.api_key <9router-api-key>`
3. Pick a model provider that matches what 9Router exposes.

Do not reverse the order; if Hermes starts before 9Router is reachable,
gateway setup and first-chat model calls can fail before the bad endpoint is
noticed.

---
name: windows-computer-use-setup
description: >
  Upgraded Windows cua-driver setup, registration, and post-install validation skill.
  Covers installer paths, Hermes config registration, UIAccess/permission fixes,
  MCP server verification, session registration, driver health probing,
  foreground/background interaction contract, and troubleshooting for common
  Windows-specific automation issues.
category: research
tags:
  - windows
  - cua-driver
  - automation
  - setup
  - troubleshooting
  - desktop
  - uia
  - mcp
tools:
  - terminal
  - execute_code
  - read_file
  - write_file
  - computer_use
  - mcp__cua_driver__*
---

# Windows Computer Use Setup — System Administration Protocol

Skill ini mengelola instalasi, registrasi, validasi, dan perbaikan Windows cua-driver
sebagai sistem administrasi, bukan sekadar installer.

## Verified Working Paths (Windows)

### cua-driver Executable Paths

```
Primary: C:\Users\<User>\AppData\Local\Programs\Cua\cua-driver\bin\cua-driver.exe
Alt:     C:\Program Files\Cua\cua-driver\bin\cua-driver.exe
Alt:     C:\Users\<User>\.cua\bin\cua-driver.exe
```

### Hermes MCP Config Paths
```
%APPDATA%\hermes\config.yaml
%APPDATA%\hermes\profiles\default\config.yaml
%APPDATA%\hermes\.env
```

## Upgrade: Full Lifecycle

### Phase 1 — Installation Validation
- [ ] Verify cua-driver binary exists at expected path
- [ ] Run `cua-driver --version` or equivalent
- [ ] Check for pending updates via `mcp__cua_driver__check_for_update`
- [ ] If update available: record current + target version; defer or apply per user choice
- [ ] If binary missing: trigger install via `winget` / `npm` / manual download

### Phase 2 — Permission Audit
- [ ] Run `mcp__cua_driver__health_report`
- [ ] Verify these core checks pass:
  - `binary_version`
  - `platform_supported`
  - `session_active`
  - `ax_capability`
  - `screen_capture_capability`
- [ ] If UIAccess fails: guide user through granting via registry + UIAccess redistributable

### Phase 3 — Hermes Registration
- [ ] Read Hermes config.yaml
- [ ] Confirm cua-driver MCP server section exists
- [ ] Confirm it shows up in Hermes tools load
- [ ] Confirm `computer_use` tool show
- [ ] If not visible: restart Hermes; if still not visible, inspect logs

### Phase 4 — Environment Verification
- [ ] Confirm `WIKI_PATH` / project defaults if relevant skills are used
- [ ] Confirm no conflicting MCP servers using same port
- [ ] Confirm no corporate security tool interfering with UIA

## Upgrade: Common Issue Catalog

| Issue | Symptoms | Fix |
|---|---|---|
| Binary not found | "cua-driver not installed" from doctor | Reinstall via correct path; update Hermes config path |
| UIAccess denied | ax_capability fails on Win11/10 | Grant UIAccess via manifest; may need admin installer |
| Session not active | session_active fails | Start daemon; may need Hermes restart to register session |
| MCP tools missing | computer_use not in session | Restart Hermes; inspect ~/.hermes/logs/ |
| Foreground flasher | clicking steals focus visibly | Use `delivery_mode: background` everywhere; bring_to_front only when explicitly required |
| Chrome UIA tree empty | get_window_state returns no interactable elements | Ensure Chrome running without `--disable-gpu` flag; check remote debugging settings |
| "computer_use not recognized" in PowerShell | User types `computer_use` in PowerShell and gets cmdlet error | `computer_use` is a **Hermes tool**, not a PowerShell command. Use it inside Hermes chat, or run `hermes computer-use doctor` / `hermes mcp list` from PowerShell. Do not type naked `computer_use` in PowerShell. |
| `/reload-mcp fails in PowerShell | Slash command treated as shell command | `/reload-mcp` is an **in-chat Hermes slash command**. Type it inside the Hermes chat input, not in PowerShell/terminal. To reload MCP from shell, restart Hermes Desktop. |
| PowerShell `curl` is not CLI curl | `Missing an argument for parameter 'SessionVariable'` | `curl` in PowerShell is `Invoke-WebRequest`, not standard curl. Use `curl.exe`, `Invoke-RestMethod`, or Git Bash for POSIX-style curl. |
| cua-driver installed but tools not in Hermes | doctor passes, mcp list shows cua-driver, but chat tools missing | Run `hermes mcp add cua-driver --command "C:\\Users\\<User>\\AppData\\Local\\Programs\\Cua\\cua-driver\\bin\\cua-driver.exe" --args mcp`, confirm y/n prompt, then fully restart Hermes Desktop (not just reload). |

## Upgrade: Driver Interaction Contract

Use these defaults unless user overrides:

1. **Always background-first**: clicks, keys, scroll start with `delivery_mode: background`
2. **Foreground is explicit cost**: only use foreground when background returns `background_unavailable`
3. **Use element indices** over pixel coordinates for reliability
4. **Zoom for inspection**: when element text is small, call `mcp__cua_driver__zoom` before pixel click
5. **Session declaration**: declare session id per run to reuse cursor state
6. **Cleanup**: end session when automation run concludes

## Upgrade: Diagnostic Scripts

### cua-driver doctor
Run on demand if user reports issues:
```bash
$cua_bin --version
$cua_bin doctor
```

### Hermes config check
```bash
# Read config
hermes config get mcp
# Restart if needed
hermes restart
```

## Upgrade: Update Protocol

```bash
# Check update
mcp__cua_driver__check_for_update

# If update needed:
# 1. Close Hermes
# 2. Run installer silently
# 3. Update Hermes path if changed
# 4. Restart Hermes
# 5. Re-run health report
```

- CDP/JS eval unavailable in normal Edge on Windows unless launched with `--remote-debugging-port=N` + `CUA_DRIVER_CDP_PORT=N`. For details and safe fallback reads, see `references/windows-edge-cdp-limit.md`.

## Upgrade: Security Boundaries

- cua-driver can send real input to any visible window — inform user before wide-scope actions
- Do not store or transmit screenshots outside local machine unless user allows
- UIAccess grants elevated input rights; restrict to user-requested automation targets
- Never use foreground mode for arbitrary windows; user may be typing private content

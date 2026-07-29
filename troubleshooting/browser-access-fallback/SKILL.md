---
name: browser-access-fallback
description: >
  Upgraded fallback doctrine for blocked web access. Not just "use computer_use when
  browser fails" but a full diagnostic, classification, recovery, and audit protocol
  for Cloudflare/WAF/bot-filter blocks, browser instability, and automation-hostile
  pages. Includes evidence gathering, local-browser routing, cua-driver escalation
  rules, and failure postmortem logging.
category: research
tags:
  - browser
  - cloudflare
  - waf
  - fallback
  - automation
  - debugging
  - access
  - cua-driver
tools:
  - terminal
  - execute_code
  - read_file
  - web_search
  - web_extract
  - computer_use
  - browser_navigate
  - browser_snapshot
  - browser_vision
  - browser_console
  - mcp__cua_driver__*
---

# Browser Access Fallback — Upgraded Diagnostic & Recovery Protocol

Skill ini bukan lagi "kalau gagal, pakai computer_use". Ia adalah sistem
diagnosis akses web yang:
- Mengklasifikasikan jenis blok/blokade
- Menentukan recovery route berdasarkan jenisnya
- Mencatat evidence dan konteks blok
- Menjalankan escalation rules untuk cua-driver
- Mencetak failure postmortem untuk reuse

## When This Skill Activates

Automatically or explicitly when:
- `browser_navigate` / `web_extract` returns Cloudflare/WAF/bot-filter block
- CAPTCHA challenge renders
- IP-level block suspected
- Page loads but form automation silently fails
- Browser session becomes unstable or repeatedly crashes
- User mentions "diblokir", "cloudflare", "akses ditolak", "bot detection"
- cua-driver fallback is needed for automation-hostile environments

## Upgrade: Block Classification Tree

Before choosing recovery action, classify the failure:

```
Access Failure
├── Network / DNS
│   ├── DNS resolution failure
│   ├── TLS/SSL error
│   └── Timeout / refused connection
├── HTTP Status
│   ├── 403 Forbidden
│   ├── 429 Too Many Requests
│   ├── 503 Service Unavailable
│   └── 5xx Server Error
├── Cloudflare / WAF
│   ├── Cloudflare challenge page
│   ├── CAPTCHA challenge
│   ├── Interstitial / verification page
│   └── IP reputation block
├── Browser Automation Detection
│   ├── Headless browser detected
│   ├── Bot traffic challenge
│   ├── Selenium/Playwright fingerprint
│   └── Cookie consent wall blocking automation
├── Page-Level Block
│   ├── Login required
│   ├── Region/language redirect
│   ├── Maintenance mode
│   └── Content removed / paywall
└── Client-Side
    ├── JavaScript error on load
    ├── Infinite loader
    └── Empty DOM after navigation
```

Each branch has different recovery rules.

## Upgrade: Diagnostic Kit (Run First)

Before any remediation, gather evidence:

```python
diagnostic = {
    "url": str,
    "status_code": int | None,
    "headers": dict | None,
    "cookies": list | None,
    "page_title": str | None,
    "page_text_excerpt": str | None,
    "screenshot_path": str | None,
    "console_errors": list,
    "network_summary": dict | None,
    "cf_ray": str | None,
    "cf_request_id": str | None,
    "server_header": str | None,
    "block_type": str | None,  # from classification tree
    "remediation_attempted": [],
}
```

Commands to run:
- `browser_navigate(url)` + `browser_snapshot()`
- `browser_vision()` for visual challenge classification
- `browser_console()` to capture JS errors and warnings
- If cua-driver available: `mcp__cua_driver__get_window_state(pid, window_id)`
- Extract network markers via browser console JS where possible

Store diagnostic in `.hermes/fallback-logs/` with timestamp.

## Upgrade: Recovery Route Matrix

Choose recovery based on block type:

| Block type | Recovery route | Notes |
|---|---|---|
| Network/DNS | Alert user; suggest VPN/dns change | Cannot auto-recover |
| 429 Throttle | Backoff + retry with jitter | Log occurrence; slow down |
| Cloudflare challenge | cua-driver on local browser | Cloudflare sees local IP |
| CAPTCHA | cua-driver + manual step prompt | Agent should ask user for token |
| IP block | cua-driver | Cloudflare sees local IP |
| Headless detection | cua-driver local browser | Browser runs under user account |
| Login required | Return structured request for credentials | Do not attempt bypass |
| Paywall | web_extract cached versions | Do not bypass paywall |
| JavaScript error | Retry with diagnostic dump | Capture error details |

## Upgrade: cua-driver Escalation Protocol

When browser tools fail and cua-driver is installed:

### Step 1: Preflight
- Confirm cua-driver installed and running
- Confirm Hermes `computer_use` tool available
- Confirm browser is installed on local machine

### Step 2: Browser Launch Routing
- Use `computer_use` with `browser_navigate` equivalent in local browser
- If dedicated browser needed and not running: `mcp__cua_driver__launch_app(path=...)`
- For Chrome with debugging port: `browser_navigate` through debugger if available

### Step 3: Backup Strategy
If cua-driver automation also fails:
1. Capture full screenshot/vision for evidence
2. Capture accessibility tree / DOM
3. Summarize block state for user
4. Suggest manual step-by-step guidance

### Step 4: Session Recovery
When cua-driver recovers access, re-run required operations on same local browser context.

## Upgrade: Failure Postmortem Template

Every block event should produce:

```markdown
# Fallback Postmortem — [Timestamp]

## Block Event
- URL:
- Block type:
- Diagnostic summary:
- First attempt:
- Second attempt:

## Recovery
- Route taken:
- Outcome:
- Time to recovery:

## Evidence
- Screenshot:
- Console errors:
- Network markers:
- Diagnostic JSON:

## Lessons
- Reusable pattern:
- Should avoid:
- Improvement to prompts/tools:
```

Store postmortems in `.hermes/fallback-logs/`.

## Upgrade: Proactive Defense Rules

1. **Rate limit self**: Do not hammer failing endpoints; use exponential backoff
2. **Session reuse**: Reuse authenticated sessions when possible to avoid re-challenge
3. **Cookie persistence flag**: Surface to user when fresh cookies appear to help/block access
4. **User-Agent check**: If tooling allows, log UA; if site rejects, flag as automation-detection likely
5. **Local-first automation**: Default to cua-driver for sites with known aggressive bot filters

## Upgrade: cua-driver-Specific Rules

When invoking cua-driver for fallback:
- Always first try `browser_navigate` for speed/exploration
- Only escalate to `mcp__cua_driver__*` actions after browser tools fail
- For pixel interactions: use `element_index` over `x,y` when available
- For click delivery: start with `background`, then `foreground` only if background returns `background_unavailable`
- For Chromium content: prefer CDP/accessibility action over raw PostMessage

## Upgrade: Email Re-verification Protocol

When maleable re-verification is requested:
1. Ask user for email provider + account
2. Use email integration skill (e.g., `himalaya` for IMAP)
3. Search for re-verification email
4. Extract code/link exactly as appears
5. Present to user for confirmation before any automation
6. Log the completion code for audit

For checkbox-style verification:
1. Capture current checkbox state/visual
2. Attempt interaction via accessibility layer
3. Back to user instruction if impossible

## Upgrade: Audit & Logs

Log each block event and recovery action to structured file:
- Timestamp
- URL
- Block type
- Tools used
- Outcome
- Screenshot hash
- User decision points

This becomes evidence base for:
- Identifying patterns of which sites block automation
- Building custom per-site recovery recipes
- Training future automation heuristics

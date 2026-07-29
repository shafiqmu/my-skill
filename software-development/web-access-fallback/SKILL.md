---
name: web-access-fallback
description: >
  Upgraded fallback protocol for web tool blocks. Detects Cloudflare/WAF/IP bot-filter
  blocks, classifies failure mode, gathers diagnostic evidence, escalates through
  local-browser fallback via cua-driver, and logs postmortems. Acts as the bridge
  between cloud-IP blocked state and local-machine automation.
category: research
tags:
  - browser
  - cloudflare
  - waf
  - fallback
  - automation
  - cua-driver
  - http
  - diag
tools:
  - terminal
  - execute_code
  - web_search
  - web_extract
  - browser_navigate
  - browser_snapshot
  - browser_console
  - browser_vision
  - computer_use
  - mcp__cua_driver__*
---

# Web Access Fallback — Upgraded Block Classification & Recovery

Skill ini mengoperasikan fallback dari blokir akses web berbasis cloud IP
menuju otomatisasi berbasis lokal. Diupgrade dari workflow sederhana menjadi
**protokol diagnosis, eskalasi, dan recovery yang strukturer**.

## Difference from browser-access-fallback

- **browser-access-fallback**: covers full browser automation surface including navigation, snapshots, JS errors, element interaction
- **web-access-fallback**: lighter-touch; focuses on HTTP/web tool blocks and quick local-IP reroutes without full browser automation

Use both in sequence: detect with web-access-fallback, recover with browser-access-fallback.

## When This Skill Activates

Use when:
- `web_extract` fails with Cloudflare/WAF/bot-filter challenge
- `web_search` returns no results where known content exists
- `browser_navigate` returns interstitial/verification page
- User mentions "diblokir", "cloudflare", "aplikasi ditolak", "bot detection", "akses ditolak"
- Requests require evidence visible only to local-IP sessions

## Upgrade: Block Classification + Recovery Matrix

### Block Types

| Block signature | Classification | First recovery |
|---|---|---|
| HTTP 403 with cf-ray header | Cloudflare WAF | web_extract via alternate extractor |
| HTTP 429 with Retry-After | Rate limit / bot throttle | Backoff + retry |
| CAPTCHA image in DOM | Cloudflare challenge | cua-driver local browser |
| JS verification interstitial | Cloudflare IUAM | cua-driver local browser |
| "One more step" page | Cloudflare human check | cua-driver + manual prompt |
| Invisible challenge (no UI) | Cloudflare managed challenge | cua-driver + cookie reuse |
| HTTP 503 under WAF | WAF block or origin down | Retry; escalate to cua-driver only if page renders under local browser |
| Empty DOM | Injection/malware filter | cua-driver + screenshot verification |

### Recovery Routes

| Route | Trigger | Method |
|---|---|---|
| R1: Alternate source | Scan blocked page available | web_extract from cached/mirror |
| R2: Humble retry | 429 / transient 5xx | backoff: 1s → 2s → 4s |
| R3: Alternate endpoint | Same data on different domain | web_search for mirror/API |
| R4: cua-driver local | Cloudflare/WAF requiring local IP | cua-driver browser launch |
| R5: Manual handoff | CAPTCHA/re-verification | Prompt user for token/check |
| R6: Evidence-only | Cannot access content | Return what is known + mark ⚪ Unknown |

## Upgrade: Diagnostic Protocol

Run this before recovery attempt:

```
1. Capture exact HTTP status + headers
2. Capture full page snapshot + vision screenshot
3. Capture console log (JS errors, blocked resources)
4. Identify block signature from response body
5. Record timestamp + IP context (known cloud route vs possible local context)
6. Save diagnostic artifact to .hermes/fallback-logs/ with structured filename
```

## Upgrade: cua-driver Fallback Execution

When browser/web tools hit block and cua-driver is available:

### Step 1: Local Browser Launch
```python
# via MCP
mcp__cua_driver__launch_app(
    name="Chrome",
    start_minimized=False  # Keep visible for user; minimized okay for background
)
```

### Step 2: Navigation + Authentication State Reuse
- Use `browser_navigate` for initial feasibility check
- If browser path blocked, use `mcp__cua_driver__get_window_state` for element inspection
- Use existing cookies/login state rather than re-auth if available

### Step 3: Verification of Recovery
After navigation:
- Confirm `browser_snapshot` no longer shows challenge page
- Confirm page title/DOM text indicates success
- Confirm response headers no longer show challenge cookies
- Collect evidence screenshot + console state

### Step 4: Run Original Request
Repeat original `web_extract`/`browser_navigate` action on recovered local session.

### Step 5: Close / Background Browser
Optionally return user browser to normal state after operation.

## Upgrade: Pre-Flight Checklist

Before web access attempt:
- [ ] Check if site is on known "always blocks cloud" list
- [ ] If yes, route directly to cua-driver local browser (skip browser tool probes that trigger lockout)
- [ ] If no, run standard web tools first
- [ ] If first attempt fails, classify before retrying

## Upgrade: Evidence Bundle

For every block event, create:

```
.hermes/fallback-logs/
  <site-slug>-<YYYYMMDD>-<HHMMSS>.json
    - url
    - status_code
    - block_type
    - headers
    - screenshot_hash
    - console_errors
    - recovery_route
    - outcome
    - duration
    - tools_used
    - agent_notes
```

Append summary to `CHANGELOG.md` if block triggered significant workflow delay or external action (email verification etc).

## Upgrade: Proactive Defense

1. **Cool-down registry**: after N failures against same domain in M minutes, halt automated retries and flag
2. **User notification**: when manual step is needed (CAPTCHA / re-verify), notify clearly what is needed, why, and what they get
3. **IP visualization preference**: prefer cua-driver for sites known to block cloud ranges
4. **Cookie conservation**: when recovering via local browser, preserve fresh cookies rather than wiping session
5. **Learning loop**: update known-blocked-site list after successful recovery with local browser

## Upgrade: Email Re-Verification Protocol

When email verification is required:
1. Determine email provider and IMAP/SMTP access method
2. Use appropriate email skill: `himalaya` for IMAP
3. Search for re-verification email from sender/title patterns
4. Extract code or link exactly
5. Present clearly to user: "I found this code/link; OK to use?"
6. Wait for confirmation before pasting into form
7. Log completion code for audit

For checkbox verification:
1. Capture visual state of checkbox / challenge
2. Attempt interaction via accessibility layer
3. If impossible, provide step-by-step manual guidance with annotated screenshot

## Upgrade: When NOT to Fallback

Do NOT use web-access-fallback when:
- Block is intentional abuse-prevention for authenticated user actions that require user login to their own account
- Site ToS forbids automated access
- User explicitly requested manual-only workflow
- Content is private/requires their credentials for access; credential handling is out of scope

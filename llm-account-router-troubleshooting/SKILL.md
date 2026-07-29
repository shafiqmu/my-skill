---
name: llm-account-router-troubleshooting
description: Diagnose multi-account / multi-provider LLM API routers & proxies (e.g. 9Router, local OpenAI-compatible gateways fronting Kiro/Bedrock, Antigravity/Google CloudCode, OpenAI, etc.). Use when logs show FALLBACK, ACCOUNT locked, 400/403/429, REQUEST_BODY_INVALID_JSON, onboardUser no project_id, or a model-management UI with all cards invalid/disabled.
category: debugging
---

# LLM Account Router / Proxy Troubleshooting

Class of work: a router/proxy pools many provider accounts and fans requests
across them (Kiro/Bedrock, Antigravity/Google CloudCode `cloudcode-pa.googleapis.com`,
OpenAI, etc.). When it breaks, it throws provider-specific errors that look alike
but mean different things. This skill is the triage map.

## When to use
- Logs contain `FALLBACK ⇄ ACC:… UNAVAILABLE`, `[AUTH] … locked modelLock_… for Ns`,
  `all N accounts locked`, `ERROR 400/403/429`.
- A model-manager UI shows every `ag/*` / provider card disabled with a red X and
  a top error like `The operation was aborted due to timeout`.
- User asks "kena banned?" / "why all models invalid?" — do NOT assume a ban.

## Triage: classify the error FIRST
Read the HTTP status + the URL it hit. One line per class:

| Symptom | Meaning | Not caused by |
|---|---|---|
| `400 REQUEST_BODY_INVALID_JSON` (Kiro/Bedrock) | Request payload isn't valid JSON for that provider | account/quota — it's a **format** bug |
| `403 HTTP 403` with account `active · OAuth · success` | Account lacks **model access** to that model (invite-only / project not enabled / region or billing restriction) | a full account ban |
| `429 Resource has been exhausted` | **Quota / pricing limit** hit for that project/account | a ban |
| `402 You have reached the limit` / `MONTHLY_REQUEST_COUNT` (Kiro) | **Monthly request cap** exhausted on that *specific* Kiro account. Per-account, NOT global — the router falls through to the next account, so a few 402s degrade to slow fallback rather than a hard failure. The user's 22 Kiro accounts were largely in this state at once, leaving only Account 1 (`testStatus:active`) reliably serving. | a full account ban |
| `onboardUser done but no project_id` | Onboarding endpoint returned OK but omitted the required `project_id` → downstream requests have no target project | (separate from 403/429; compounds the failure) |
| UI `timeout` + all cards invalid | Backend failed to **verify** models (network/provider down or slow), not necessarily per-account | a ban |

## KEY PITFALL — banned vs. access-denied (user panic point)
When the user sees `403`, they will ask "apakah kena banned?". Do NOT confirm a ban
from a 403 alone. A **banned** account usually shows `disabled`/`suspended` status and
fails auth. Here the accounts are `active · OAuth · success` and only specific models
return 403 → that is **model-access denial**, almost always:
- model is invite-only / not GA for that account
- `cloudcode-pa.googleapis.com` (or equivalent) API not enabled in that Google project
- billing disabled or quota exhausted on that project
- region restriction

Tell the user plainly: **akun aman, akses modelnya yang ditolak.** Then give the
Google Cloud Console steps (enable API, check IAM/Quotas, check Billing).

## Format-conversion pitfalls (the 400s)
Routers translate an OpenAI-shaped request into each provider's native shape.
- **OpenAI → Kiro/Bedrock**: Bedrock rejects non-strict JSON. Strip unknown fields
  (`name`, `annotations`), ensure `stream` is boolean not string, no `null` in
  `content`/`tools`, single UTF-8 encoding (no double-encode). Validate with
  `JSON.parse(JSON.stringify(body))` before send. Isolate by disabling `stream`.
- **OpenAI → Antigravity/Google**: fields may map differently; the `onboardUser`
  step must return a `project_id` or the request has no target.

## Execution order when everything is red
1. Fix `400 invalid JSON` first (format bug blocks ALL requests to that provider).
2. Google Cloud Console: enable the provider API + verify Quotas + Billing per account.
3. In the model UI, **Disable** models that consistently 403 (or `Disable All`) until
   access is granted — stops the router from wasting retries and locking accounts.
4. Restart the router / model-manager and reload the UI.
5. Send one test request per provider to verify.

## User communication preference (this user)
- Respond in **Indonesian**, terse/verdict-first.
- When they say "kasih solusi yang lengkap" (they repeated it 3x this session): do NOT
  give a one-liner. Deliver **complete, structured coverage of EVERY problem in the log**
  (numbered sections per error class), not a wall of prose. Concise per-point, but full
  in scope.
- Lead with the verdict (e.g. "Bukan banned"), then bullets/solution.

## Verifying a Cline (OpenAI-compatible) client pointed at 9Router

9Router exposes an OpenAI-compatible gateway at `http://localhost:20128/v1`. A client
(Cline etc.) configures: API Provider = OpenAI Compatible, Base URL = `http://localhost:20128/v1`,
Model = e.g. `kimi-kiro`, API Key = the key stored in 9Router's own SQLite DB.

**CRITICAL: `/v1/models` returning 200 does NOT prove the key works.** The models list is
public; only `/v1/chat/completions` enforces the auth gate. Always test the chat endpoint.

Minimal reproduction (Windows path pitfall applies — see below):
1. Read the valid key from 9Router's SQLite: `apiKeys` table, row `name='sa'`.
   DB at `%APPDATA%\9router\db\data.sqlite` (readonly). `settings` row carries `requireApiKey:true`.
2. `POST /v1/chat/completions` with `{"model":"<model>","messages":[{"role":"user","content":"reply exactly: OK"}],"max_tokens":5}`
   + header `Authorization: Bearer <key>`.
3. Reads:
   - missing key → `{"error":{"message":"Missing API key"}}`
   - wrong/empty key → `{"error":{"message":"Invalid API key"}}`
   - valid key → `200` with assistant `content`.

Full node repro template in `references/9router-cline-verification.md`.

**Combo-alias reality:** model names lie. `kimi-kiro` is a *combo* (9Router `combos` table)
that resolves to `kr/claude-sonnet-4.5` → routes through **Kiro/Bedrock**. So `kimi-kiro`
≈ Claude Sonnet 4.5 via Kiro, NOT a Kimi model. The 400 below is specific to this Kiro route.

**The 400 `REQUEST_BODY_INVALID_JSON` on the Kiro route — confirmed trigger & fix:**
- Short/synthetic payloads ALL PASS: 1 msg, 6 msgs, 36 plain msgs, content-as-array,
  tool_result, system+tool_calls (no images).
- Fails on **large payloads** — CONFIRMED this session: a synthetic **265KB text-only**
  body (~50 turns, NO images) ALSO returns 400, and a real failing request shows
  `_originalSize:~265060` in 9Router's `requestDetails` table. So the trigger is
  **payload size / long history**, not specifically an image block — any oversized
  openai→kiro translation corrupts the JSON Bedrock receives. (The earlier "image" idea
  is just one subset of oversized history.)
- Fixes (pick one): (a) change client **Model** to a **non-Kiro** gateway model, e.g.
  `gemini/gemini-3-flash-preview` (verified PASS, lewat gateway non-Kiro, 1M context);
  (b) start a **fresh/short chat**; (c) report the payload upstream — it's a translator
  bug, not a config error.
- Do NOT chase account/quota: the 400 is a format bug; accounts lock 30s only as a side effect.

## Claude-family routing reality (9Router, what actually works)
When the user wants **Sonnet / Haiku** through the gateway, only the `kr/*` (Kiro) route
serves Claude models. Verified matrix (this session):

| Model id | Result | Notes |
|---|---|---|
| `kr/claude-sonnet-4.5` | ✅ PASS (no image) | primary Sonnet route |
| `kr/claude-haiku-4.5` | ✅ PASS (no image) | primary Haiku route |
| `kimi-kiro` (combo → `kr/claude-sonnet-4.5`) | ✅ PASS short / ❌ 400 long+screenshot | same Kiro route, extra combo layer |
| `ag/claude-sonnet-4-6` | ❌ timeout | `ag` gateway was broken/looping in testing |
| `TR/claude-sonnet-4.5`, `TR/claude-haiku-4.5` | ❌ 403 | the `TR` anthropic-compatible connection has no Claude access |
| `gemini/gemini-3-flash-preview` | ✅ PASS | non-Kiro escape hatch, ~1M ctx |

## ADJACENT GOTCHA — Roo/Cline MCP servers "tb-tb hilang" (Invalid schema)
Diagnosed live this session: a Roo Code / Cline client on this box is **`rooveterinaryinc.roo-cline-3.54.0`**.
When its MCP config fails schema validation, the whole server list silently drops and the UI
shows **"Invalid MCP settings schema"**. The config file lives at:
`C:\Users\Pongo\.cline\data\settings\cline_mcp_settings.json` (backup to `.bak` before editing).

**Roo/Cline 3.x schema rule:** every entry under `mcpServers` MUST carry both `disabled`
(boolean) and `autoApprove` (array) — plus a transport (`command`+`args`, or `type:"http"`+`url`).
A single entry missing `disabled`/`autoApprove` makes the **entire file** invalid → all servers
vanish. This session's case: the `github.com/GLips/Figma-Context-MCP` entry lacked both fields.
Fix = add `"disabled": false, "autoApprove": []` to the offending entry; verify every entry with a
node one-liner. (Note: `Figma` still ships a `YOUR_FIGMA_API_KEY_HERE` placeholder → won't actually
connect until a real key is set; `supabase-mcp` is an HTTP remote → needs network.)

Reload the window (`Ctrl+Shift+P` → "Developer: Reload Window") after fixing; the notif clears and
servers reappear. Full repro + verification in `references/roo-cline-mcp-schema.md`.

**Concrete Cline fix so Sonnet/Haiku actually run:**
1. Set **Model** to `kr/claude-sonnet-4.5` (or `kr/claude-haiku-4.5`) — NOT a combo.
   Base URL `http://localhost:20128/v1`, API Key = the `sa` key. Other fields unchanged.
2. **Start a fresh chat / keep history short.** The 400 only fires on long histories that
   contain an image/screenshot block — a fresh chat reliably returns 200.
3. **Disable the 402/limit-locked Kiro accounts** in the 9Router UI (toggle off any
   `kiro` account whose `data` shows `errorCode:402` / `MONTHLY_REQUEST_COUNT`). Each dead
   account costs one 400 + a 30s lock before the router skips it. Leave only the
   `testStatus:active` one(s).
4. **Lower Reasoning Effort** (Cline) from Xhigh → medium; Xhigh burns the monthly Kiro
   cap fast.
5. If Sonnet still flaky, switch Model to `gemini/gemini-3-flash-preview` (no Kiro, no
   image bug, 1M context) for daily work; reserve `kr/*` for quality-critical tasks.

## PITFALL — running repro scripts on this Windows box
git-bash mangles Windows paths: `require('C:/Users/...')` and `node -e` fail with
`Cannot find module 'C:\c\Users\...'`. Invoke via `cmd /c "node C:\Users\Pongo\...\script.js"`
using **native backslash** paths. Use `curl.exe` (not `curl`) for raw HTTP. After each
diagnostic run, delete the temp script — the workspace verification harness expects a clean
`C:\Users\Pongo\AppData\Local\Temp` with no leftover `hermes-verify-*.js`.

## References
- `references/provider-error-patterns.md` — real log signatures + the exact endpoints
  and account-status tells observed for Kiro and Antigravity.
- `references/9router-cline-verification.md` — 9Router DB internals (tables, auth gate,
  combo resolution) + copy-paste node repro for Cline/client config verification.
- `references/roo-cline-mcp-schema.md` — Roo/Cline 3.x MCP schema rule, the "Invalid MCP
  settings schema" root cause, fix, and the before/after file + verification one-liner.

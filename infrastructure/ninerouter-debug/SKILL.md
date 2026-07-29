---
name: ninerouter-debug
description: Debug and inspect the user's local 9Router multi-account API gateway (port 20128). Covers SQLite state inspection, kiro/Bedrock error diagnosis (400 REQUEST_BODY_INVALID_JSON, 402 MONTHLY_REQUEST_COUNT, account locks), combo/account routing, and the gotcha that the installed package is a minified Next.js build with no local source to patch.
triggers:
  - "9Router errors kiro 400 REQUEST_BODY_INVALID_JSON 402 MONTHLY_REQUEST_COUNT ACCOUNT N UNAVAILABLE Account N locked modelLock"
  - "inspecting 9Router combos routes provider accounts request logs"
  - "kimi-kiro kr/claude kiro/claude-sonnet combo routing account cooldown"
  - "9Router dashboard cloudflared tunnel data.sqlite requestDetails"
---

# 9Router Local Debugging

9Router is the user's **local multi-account API router/gateway** (Windows,
user = Pongo). It proxies model requests (OpenAI / Claude / Kiro / Antigravity /
Gemini / etc.) across many "accounts" and named "combos" (routes), with
round-robin fallback. It runs 24/7 on `localhost:20128` behind a cloudflared
tunnel. The user debugs it often.

## Where things live
- Installed package (MINIFIED build only):
  `C:\Users\Pongo\AppData\Roaming\npm\node_modules\9router`
  - Server translator code lives ONLY in `app/.next-cli-build/...` (webpack
    minified). **No readable/patchable source on this machine.** The OpenAI→kiro
    translator is in `app/.next-cli-build/server/chunks/6805.js`
    (registered via `ai(f.h.OPENAI,f.h.KIRO,...)`).
- Runtime config & DB: `C:\Users\Pongo\AppData\Roaming\9router`
  - `db/data.sqlite` — all state (settings, combos, provider connections, request logs)
  - `tunnel/state.json` — cloudflared tunnel URL
- Process: `node.exe` listening on `0.0.0.0:20128` (find pid via `netstat -ano`).
- sqlite3 CLI: `C:\Program Files\platform-tools\sqlite3`

## Inspect state with sqlite3
```
set SQLITE="C:\Program Files\platform-tools\sqlite3"
%SQLITE% "C:\Users\Pongo\AppData\Roaming\9router\db\data.sqlite" ".tables"
```
Tables: `combos` (id,name,kind,models TEXT), `providerConnections`
(id,provider,name,data TEXT w/ accessToken), `providerNodes`, `kv`, `settings`
(id=1, data TEXT JSON), `requestDetails` (id,timestamp,provider,model,
connectionId,status,data TEXT JSON — logs EVERY call).

## Common failure modes (full matrix: references/kiro-errors.md)
- **402 `MONTHLY_REQUEST_COUNT`** on a kiro account = that account hit its monthly
  quota. 9Router logs `ACCOUNT N UNAVAILABLE (402) → NEXT ACCOUNT` and falls
  through. If all accounts exhausted → persistent 402s.
- **400 `REQUEST_BODY_INVALID_JSON`** from kiro/Bedrock = the body was REJECTED by
  Bedrock, almost always because it is **oversized**. The router builds the kiro
  body as a JS object and `JSON.stringify`s it, so syntax is ALWAYS valid — Bedrock
  returns this generic message for oversized/schema-rejected payloads. In the
  captured case every kiro call was a constant **~250 KB** and failed. **Fix: shrink
  the system prompt / context in the calling app (Cline/Roo/editor) or route the
  combo to a provider that accepts large prompts (anthropic / antigravity).**
- **Account N locked modelLock_<model> for 30s** = a 400/402 triggered a cooldown.
  Stop retrying blindly; disable the route or fix the payload.

## Pitfalls
- **No local source to patch.** The npm package ships only a minified Next.js
  build. You can READ the translator to understand behavior, but cannot safely
  edit it. Fixes must be at config/route level or in the upstream source repo.
- **Use `terminal` `grep`/`cat`/`find`, NOT `search_files`/`read_file`, for the
  `AppData\Roaming\npm\node_modules\9router` path** — those tools fail with an
  IO/OS error 3 (MSYS path resolution) on that directory. Terminal works fine.
- **Persona flags** (`cavemanEnabled`, `ponytailEnabled`, `cavemanLevel`,
  `ponytailLevel`) live in `settings.data` JSON. They can be OFF in settings yet
  the live console still prints `CAVEMAN:ultra` — the persona was injected by the
  CALLING CLIENT's request, not the settings. Check the inbound request before
  assuming settings drive the runtime persona.
- `requestDetails.data` rows contain EMBEDDED newlines. Parse per-row with
  `python3` + `sqlite3` iteration (see references/sqlite-inspect.md), never
  line-by-line shell piping.

## Quick diagnosis recipe
1. `netstat -ano | findstr :20128` to confirm it's up.
2. Open dashboard `http://localhost:20128` (or the cloudflared tunnel URL).
3. Query `requestDetails` for the provider in question — count `status` and extract
   `response.error` / `providerResponse.error` reasons plus `request._originalSize`.
4. For kiro 400s, check `_originalSize`: >~200KB ⇒ oversized-body rejection.

See `references/sqlite-inspect.md` (copy-paste queries) and
`references/kiro-errors.md` (full Bedrock error matrix).

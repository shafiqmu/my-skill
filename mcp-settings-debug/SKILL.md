---
name: mcp-settings-debug
description: Diagnose and fix "Invalid MCP settings schema" / MCP servers not loading in VS Code-based AI coding assistants (Cline, Roo Code, Kiro, Cursor). Covers the valid server schema, the Roo-vs-Cline type-literal divergence (streamable-http vs streamableHttp), and the multi-profile trap where each app reads its own globalStorage config. Use when a user reports MCP schema errors, vanished servers, or a config fix that "still doesn't work after reload".
---

# MCP Settings Schema Debug

## When to use
- User reports "Invalid MCP settings schema" (or similar) in Cline / Roo Code / Kiro / Cursor.
- MCP servers vanished / won't load / show disconnected after editing config.
- You need to validate an `mcpServers` config before handing it back.

## Mental model
These are VS Code extensions that load MCP servers from a JSON file and run it through a **zod schema**. If ANY server entry fails, the WHOLE file is rejected ("Invalid MCP settings schema") and all servers drop. One bad `type` kills everything.

Two independent failure classes:
1. **Wrong `type` literal** on an http/sse server.
2. **Editing the wrong file** (multi-profile trap) — your fix is correct but the running app never reads it.

## The valid schema (all forks)
Each server entry must be one of:
- **stdio**: `command` (required, non-empty string) + optional `args`, `cwd`, `env`. `type:"stdio"` optional (default).
- **sse**: `url` (valid URL, required) + optional `headers`. `type:"sse"`.
- **streamableHttp / streamable-http**: `url` (valid URL, required) + optional `headers`.

Optional shared keys: `disabled` (bool), `timeout` (number ≥1), and per-fork approve key.

## FORK DIVERGENCE — the #1 trap
| Fork | http-type literal | approve key |
|------|-------------------|-------------|
| **Roo Code 3.x** | `"streamable-http"` (WITH dash) | `alwaysAllow` |
| **Cline 4.x / Kiro** | `"streamableHttp"` (camelCase, NO dash) | `autoApprove` |

- `"type":"http"` → invalid in BOTH (most common cause).
- `"type":"streamable-http"` → works in Roo, **rejected by Cline/Kiro**.
- `"type":"streamableHttp"` → works in Cline/Kiro, **rejected by Roo**.

Match the literal to the app. Kiro is built on Cline ⇒ use `streamableHttp`.

## The multi-profile trap
Each app reads its OWN `globalStorage` profile. Editing `~/.cline/data/settings/` or `AppData\Roaming\Code\...` is often the WRONG file. On Windows:
- VSCode stable: `AppData\Roaming\Code\User\globalStorage\saoudrizwan.claude-dev\settings\cline_mcp_settings.json`
- **Kiro**: `AppData\Roaming\Kiro\User\globalStorage\saoudrizwan.claude-dev\settings\cline_mcp_settings.json`
- Cursor: `AppData\Roaming\Cursor\User\globalStorage\saoudrizwan.claude-dev\settings\cline_mcp_settings.json`
- VSCode Insiders: `AppData\Roaming\Code - Insiders\User\globalStorage\...`
- Roo 3.x: `AppData\Roaming\Code\User\globalStorage\rooveterinaryinc.roo-cline-<ver>\` (file `mcp_settings.json`, migrated from `cline_mcp_settings.json`).
- Project MCP: `.mcp.json` in the workspace root (also validated!).

**If the user says "still invalid after reload", you almost certainly edited the wrong profile.** Don't re-patch the same file — FIND the real one.

## How to find the ACTUAL file the app reads
Reverse-engineer from the bundle (don't guess):
1. Locate the extension: `dir /b %USERPROFILE%\.vscode\extensions | findstr /i "cline claude roo kiro"`.
2. Grep `dist\extension.js` for `cline_mcp_settings.json` → find `mcpSettings:` const and resolver chain `getSettingsDirectoryPath` → `OJe` → `B4t("settings")` → `<globalStorageFsPath>/settings`.
3. Also scan the open workspace for `.mcp.json`.

## Verify locally (ad-hoc, no app needed)
Run `scripts/verify-mcp.js` — it recursively scans candidate roots for `cline_mcp_settings.json` / `*.mcp.json`, validates each server against the union schema, and prints PASS/FAIL per server with the offending `type`. Run this BEFORE declaring the fix done. See `references/profile-paths.md` for roots and `references/schema-reference.md` for exact extracted zod shapes.

## Workflow
1. Identify which app + fork the user runs (Kiro ⇒ Cline 4.x rules).
2. Scan ALL profiles + project `.mcp.json` for the config (don't assume one path).
3. Find the entry with an invalid `type` (usually `"http"` or wrong dash/camelCase).
4. Fix `type` to the fork-correct literal (`streamableHttp` for Cline/Kiro).
5. Run `scripts/verify-mcp.js` → must show all PASS.
6. Tell user to reload the app window.

## Pitfalls
- Editing `~/.cline` or `AppData\Roaming\Code` when the app is **Kiro** → wasted cycles. Scan first.
- Assuming Roo's `streamable-http` works in Cline/Kiro (and vice-versa). Match the fork.
- Forgetting project `.mcp.json` in the open workspace — it's validated too and can be the only broken file.
- `autoApprove` is fine in Cline/Kiro 4.x; Roo uses `alwaysAllow`. Unknown extra keys are tolerated by `extend()`, so they won't cause the error — only `type`/missing `command`/`url` will.

## References
- `references/schema-reference.md` — exact zod schemas extracted from Cline 4.0.6 and Roo 3.54.0 bundles.
- `references/profile-paths.md` — globalStorage config paths per assistant (Windows).
- `scripts/verify-mcp.js` — re-runnable scanner/validator.

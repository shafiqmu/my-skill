---
name: debug-minified-builds
description: Reverse-engineer and debug a locally-installed Node/Next.js tool whose readable source isn't shipped. Find the real logic in the minified build output (.next-cli-build, dist, etc.) by grepping for unique anchors (error strings, endpoint URLs, enum/constant names). Use when a CLI/daemon produces opaque errors (e.g. a 400 "invalid JSON" from an upstream backend, wrong request shape) and you need to see how it builds the outgoing request, but src/ only contains CLI code or is absent. Also covers the general "search_files/read_file fail on MSYS/npm symlinked paths — use terminal grep/sed" gotcha.
---

# Debug Minified Builds

## When to use
- A locally-installed npm tool (Next.js-based, or any bundled JS) misbehaves and you must read its actual logic.
- `src/` exists but only has CLI/menus, not the server/translator logic.
- Grepping the package for a string (error text, endpoint path, model name) returns nothing in source, yet the running app clearly uses it.

## Core workflow (what worked)
1. **Locate the install.** `find ~ -maxdepth 5 -iname "*<tool>*"` and check `AppData/Roaming/npm/node_modules/<tool>` (Windows) or `node_modules/<tool>`. The daemon's real code is usually under `<pkg>/app` or `<pkg>/dist`, NOT `src/`.
2. **Confirm it's minified-only.** Look for `<pkg>/app/.next-cli-build/server/chunks/*.js` (Next.js standalone build) or `<pkg>/dist/*.js`. If `src/` has only CLI files, the server logic lives in the build output.
3. **Pick a unique anchor** — the most specific string that survives minification:
   - the exact error phrase (`REQUEST_BODY_INVALID_JSON`)
   - the outgoing endpoint URL (`generateAssistantResponse`)
   - an enum/constant that's a string literal (`"kiro"`, `"KIRO"`)
   - a format-mapping object key (`kiro:["/generateAssistantResponse"]`)
4. **Grep the chunks via terminal** (NOT search_files — see Pitfalls):
   `grep -rno "anchor" <pkg>/app/.next-cli-build/server/chunks/*.js`
5. **Read the function** with `sed -n 'Np' <file>` from terminal. Minified code is one giant line; read a window around the match and mentally de-uglify:
   - `ai(A,B,fn,null)` = register a translator from-format A to B (and a 4th-arg parser for responses)
   - `JSON.stringify(r)` then sent as the HTTP body
   - template literals `` `${x}` `` = string concatenation → a JSON-corruption risk
6. **Enumerate siblings** by grepping the registration pattern, e.g. `e.h.OPENAI,e.h.KIRO`, to map all supported format pairs.

## How to read a request translator
A translator takes `(model, openaiBody, stream, creds)` and returns the upstream body **object**. Because the send path does `JSON.stringify(obj)`, a *syntax* "invalid JSON" error from the upstream almost never originates in the translator itself (JSON.stringify escapes correctly). It comes from a **separate injector** that concatenates strings into the JSON (e.g. a persona/system-prompt injector using string templating instead of object mutation). Find that injector (grep the feature/persona name) — that is the real culprit. Confirm by: (a) disabling the feature in the tool's config and re-testing, or (b) intercepting the outgoing request to dump the raw malformed body.

## Pitfalls
- **search_files / read_file fail on MSYS/npm symlinked paths** with "IO error ... path not specified" or "File not found", even though `ls`/terminal works. Always use the `terminal` tool with `grep`/`find`/`sed`/`cat` for these packages.
- **Minified files are one line.** Never open them in an editor view; `sed -n` a window around the match, or `head -c` for the head.
- **Broad grep over all chunks times out.** First grep for the anchor to get the specific chunk file, then read only that file.
- The build embeds the ORIGINAL source path in metadata (e.g. `resolvedPagePath:/Users/Working/router4/<tool>/src/...`). That path is the build machine, NOT where you can patch. To fix the bug you need the actual source repo, not the npm install.

## References
- `references/9router.md` — concrete 9Router findings: OpenAI→kiro translator shape, the persona-injector hypothesis for the 400 invalid-JSON case, and where translators register.

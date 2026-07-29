# 9Router + Cline client verification (condensed knowledge bank)

## Where 9Router lives (this user, Windows)
- App: `%APPDATA%\9router\` ( = `C:\Users\Pongo\AppData\Roaming\9router\` )
- Gateway (OpenAI-compatible): `http://localhost:20128/v1` (port 20128)
- DB: `%APPDATA%\9router\db\data.sqlite` (better-sqlite3; open readonly)
- Node modules for scripts: `%APPDATA%\9router\runtime\node_modules\better-sqlite3`
- CLI launcher: `%APPDATA%\npm\9router.cmd` (run `9router` to (re)start the gateway)
- MITM proxy runs separately on :443; the :20128 gateway is what clients hit.

## DB tables (relevant)
- `apiKeys` — `{ id, key, name, machineId, isActive }`. Valid client key = row `name='sa'`
  (format `sk-…`). This is the key the Cline "API Key" field must contain.
- `settings` — single row, `data` JSON. Contains `requireApiKey:true` (gateway enforces a
  valid key) and `providerStrategies`, `tunnelEnabled`, etc.
- `combos` — named model combos. `kimi-kiro` → `models:["kr/claude-sonnet-4.5"]`. So the
  combo is an alias to Kiro/Bedrock Sonnet 4.5, despite the "kimi" label.
- `kv` (scope `modelAliases`) — extra alias rewrites.

## Auth gate semantics (observed)
- No `Authorization` header → `{"error":{"message":"Missing API key",...}}`
- `Bearer ` (empty) → `Missing API key`
- `Bearer <wrong>` → `Invalid API key`
- `Bearer <valid sa key>` → request proceeds; `/v1/models` is public (always 200),
  `/v1/chat/completions` enforces the gate.

## Minimal node repro (run via `cmd /c`, native backslash path)
```js
const D = require('C:\\Users\\Pongo\\AppData\\Roaming\\9router\\runtime\\node_modules\\better-sqlite3');
const db = new D('C:\\Users\\Pongo\\AppData\\Roaming\\9router\\db\\data.sqlite', { readonly: true });
const KEY = db.prepare('SELECT key FROM apiKeys WHERE name=?').get('sa').key;
const BASE = 'http://localhost:20128/v1';
const body = JSON.stringify({ model: 'kimi-kiro', stream: false,
  messages: [{ role: 'user', content: 'reply exactly: OK' }], max_tokens: 5 });
fetch(BASE + '/chat/completions', {
  method: 'POST',
  headers: { 'Authorization': 'Bearer ' + KEY, 'Content-Type': 'application/json' },
  body
}).then(r => r.text()).then(t => console.log(t.slice(0, 200)));
```
Save as e.g. `C:\Users\Pongo\AppData\Local\Temp\hermes-verify-key.js`, run
`cmd /c "node C:\Users\Pongo\AppData\Local\Temp\hermes-verify-key.js"`, then `del` it.

## The 400 openai→kiro bug — what was actually tested
PASS (200): 1 msg; 6 multi-turn; 36 plain turns (incl. empty assistant content);
content-as-array + tool_result; system + `tool_calls` + tool (text only).
FAIL (400 `Bedrock ... request body is not valid JSON`): real Cline history of ~36 msgs.
Hypothesis: an image/screenshot content block in Cline history breaks the openai→kiro
serializer. Not reproduced with synthetic arrays/tool_calls alone.

## Verified alternative / Claude-family models (matrix, this session)
Claude-family only serves via the `kr/*` (Kiro) route:
- `kr/claude-sonnet-4.5` — ✅ PASS (no image in history)
- `kr/claude-haiku-4.5` — ✅ PASS (no image in history)
- `kimi-kiro` (combo → `kr/claude-sonnet-4.5`) — ✅ short / ❌ 400 long+screenshot
- `ag/claude-sonnet-4-6` — ❌ TIMEOUT (the `ag` gateway was broken/looping in testing; do not rely on it)
- `TR/claude-sonnet-4.5`, `TR/claude-haiku-4.5` — ❌ 403 (the `TR` anthropic-compatible connection has no Claude access)
- `gemini/gemini-3-flash-preview` — ✅ PASS (gateway `gemini`, non-Kiro, ~1M context) — use as the stable escape hatch
FAIL in testing: `xai/grok-4` (400 invalid-argument on this account),
`gemini/gemini-3.1-pro-preview` (429 quota).

Kiro account note: many of the 13+ `kiro` accounts show `errorCode:402` /
`MONTHLY_REQUEST_COUNT` in their `data` JSON — disable those in the 9Router UI so the
router stops burning a 400+30s-lock on each dead account. Only Account 1 was `testStatus:active`.

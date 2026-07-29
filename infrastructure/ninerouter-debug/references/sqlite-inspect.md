# 9Router SQLite inspection

DB: `C:\Users\Pongo\AppData\Roaming\9router\db\data.sqlite`
CLI: `C:\Program Files\platform-tools\sqlite3`

## Tables
- `combos(id TEXT PK, name TEXT UNIQUE, kind TEXT, models TEXT NOT NULL, createdAt, updatedAt)`
- `providerConnections(id, provider, authType, name, email, priority, isActive, data TEXT, createdAt, updatedAt)` — `name` like "Account 1".."Account 12", `data` holds `{"accessToken":"..."}` JSON
- `providerNodes(id, type, name, data TEXT, ...)` — `type` e.g. `anthropic-compatible`
- `kv(scope, key, value)`
- `settings(id INTEGER=1, data TEXT JSON)` — global config: `providerStrategies`, `comboStrategies`, `cavemanEnabled`, `ponytailEnabled`, `cavemanLevel`, `ponytailLevel`, `tunnelEnabled`, `tunnelUrl`, `fallbackStrategy`, `comboStrategy`, etc.
- `requestDetails(id, timestamp, provider, model, connectionId, status, data TEXT)` — per-request log (the goldmine for diagnosis)

## Useful queries
List combos (named routes → model lists):
```sql
SELECT id,name,kind,models FROM combos;
```

Find a combo by name (e.g. the failing route):
```sql
SELECT * FROM combos WHERE name='kimi-kiro';
```
→ `kimi-kiro` maps to models `["kr/claude-sonnet-4.5"]`; `kr` is the internal
prefix that routes to the kiro provider.

List kiro accounts:
```sql
SELECT id,provider,name FROM providerConnections WHERE provider='kiro';
```

Read global settings (JSON blob):
```sql
SELECT data FROM settings;
```

## Count kiro failure reasons + body sizes (run via python3 — rows have embedded newlines)
```python
import sqlite3, json, collections
db = sqlite3.connect(r'C:\Users\Pongo\AppData\Roaming\9router\db\data.sqlite')
rows = db.execute(
    "SELECT data FROM requestDetails WHERE provider='kiro' ORDER BY rowid DESC LIMIT 80"
).fetchall()
reasons = collections.Counter(); sizes = []
for (data,) in rows:
    d = json.loads(data)
    err = str((d.get('response') or {}).get('error', ''))
    if 'MONTHLY' in err:        reasons['MONTHLY_REQUEST_COUNT'] += 1
    elif 'REQUEST_BODY_INVALID' in err: reasons['INVALID_JSON'] += 1
    elif err:                   reasons[err[:60]] += 1
    else:                       reasons['other/empty'] += 1
    req = d.get('request') or {}
    if isinstance(req, dict) and req.get('_originalSize'):
        sizes.append(req['_originalSize'])
print('REASONS:', dict(reasons))
if sizes:
    print('REQ SIZE min/max/avg:', min(sizes), max(sizes), sum(sizes)//len(sizes))
```

## Notes
- `requestDetails.data` is JSON with embedded newlines → parse per-row in python,
  do NOT shell-pipe `sqlite3 ... | grep` line-by-line (newlines break it).
- Large payloads are truncated in the log: `request._truncated=true` with
  `_originalSize` (real sent-body size in bytes) and `_preview` (first ~256 chars).
  `providerRequest` / `providerResponse` use the same truncate envelope.
- `request._originalSize` ≈ 250824–250825 (constant) in the kiro 400 incident →
  proof of an oversized, repeating payload, not a transient syntax glitch.

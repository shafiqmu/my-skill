# Roo/Cline 3.x MCP "Invalid MCP settings schema" — root cause + fix

## Where the config lives
`C:\Users\Pongo\.cline\data\settings\cline_mcp_settings.json`
(older forks: `%APPDATA%\Code\User\globalStorage\saoudrizwan.claude-dev\settings\cline_mcp_settings.json`)
Always back up first: copy to `cline_mcp_settings.json.bak`.

## Symptom
- Client shows **"Invalid MCP settings schema."** on open.
- MCP server list is **empty / servers silently gone** ("tb-tb hilang").
- Discovered on `rooveterinaryinc.roo-cline-3.54.0` (Roo Code fork of Cline).

## Root cause (Roo/Cline 3.x schema rule)
Every entry under `mcpServers` MUST contain BOTH:
- `disabled` (boolean)
- `autoApprove` (array)

…plus a transport: either `command`+`args`, or `type:"http"`+`url`.
If **any single** entry omits `disabled`/`autoApprove`, the **whole file** is rejected as
invalid → ALL servers drop. (One bad entry poisons the file.)

### This session's case
`github.com/GLips/Figma-Context-MCP` entry had only `command`+`args` (no `disabled`/`autoApprove`).
The other 3 entries (`@21st-dev/magic-mcp`, `supabase-mcp` http, `cipher`/`brv`) were complete.
Fix: add the two missing fields to the Figma entry.

## Fix (patch the offending entry)
```jsonc
"github.com/GLips/Figma-Context-MCP": {
  "command": "cmd",
  "args": ["/c", "npx", "-y", "figma-developer-mcp", "--figma-api-key=YOUR_FIGMA_API_KEY_HERE", "--stdio"],
  "disabled": false,
  "autoApprove": []
},
```

## Verify every entry (after edit) — Windows path pitfall
git-bash mangles `node -e` / `require('C:/...')`. Write a temp `.js` and run via `cmd /c`:
```js
const fs = require('fs');
const j = JSON.parse(fs.readFileSync('C:\\Users\\Pongo\\.cline\\data\\settings\\cline_mcp_settings.json','utf8'));
let bad = 0;
for (const [n,s] of Object.entries(j.mcpServers)) {
  const ok = ('disabled' in s) && ('autoApprove' in s) && Array.isArray(s.autoApprove)
            && ('command' in s || (s.type==='http' && 'url' in s));
  if (!ok) bad++;
  console.log((ok?'OK  ':'BAD ')+n);
}
console.log('TOTAL',Object.keys(j.mcpServers).length,'bad='+bad);
```
Expect `bad=0` → schema valid. (Ad-hoc check, not a suite.)

## After fix
Reload window: `Ctrl+Shift+P` → "Developer: Reload Window". Notif clears, servers reappear.

## Caveats that look like "still broken"
- `Figma` entry keeps `YOUR_FIGMA_API_KEY_HERE` placeholder → won't actually connect until a real key is set.
- `supabase-mcp` is an **HTTP remote** (`https://mcp.supabase.com/mcp`) → needs outbound network;
  if the 9Router/Cloudflare tunnel is up it can block/stall the connection.
- MCP server binaries (`brv`, `npx`, `node`) were all present in `PATH` this session — so a missing
  binary was NOT the cause; the schema was.

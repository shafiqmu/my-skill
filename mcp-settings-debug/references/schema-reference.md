# MCP server schema reference (extracted from bundles)

## Cline 4.0.6 (saoudrizwan.claude-dev) — `dist/extension.js`
Extracted identifiers: `Qbu` = `z.object({ mcpServers: z.record(Rpr) })`, `Rpr` = `Tr0()` union, `Ipr` = `"Server type must be one of: 'stdio', 'sse', or 'streamableHttp'"`.

```js
// base shared keys (hAt):
autoApprove: z.array(z.string()).default([]).optional()
disabled:    z.boolean().optional()
timeout:     z.number().min(1).max(3600).optional().default(60)
remoteConfigured: z.boolean().optional()

// union members (Rpr):
stdio:         { type: "stdio"|undefined, command: string(required), args?, cwd?, env?, url?:undefined, headers?:undefined }
sse:           { type: "sse", url: string().url() (required), headers?, command?:undefined, args?:undefined, env?:undefined }
streamableHttp:{ type: "streamableHttp", url: string().url() (required), headers?, command?:undefined, args?:undefined, env?:undefined }
```
- Note `transportType` also accepted and mapped to `type`.
- On invalid: `readAndValidateMcpSettingsFile()` calls `Jt.window.showMessage({type:0,message:"Invalid MCP settings schema."})` and returns undefined → all servers dropped.
- Path resolver: `getSettingsDirectoryPath` → `OJe()` → `B4t("settings")` → `sc.resolve(globalStorageFsPath, "settings")`. `gI(t)` joins `t + "/cline_mcp_settings.json"` and auto-creates `{"mcpServers":{}}` if missing.

## Roo Code 3.54.0 (rooveterinaryinc.roo-cline) — `dist/extension.js`
Extracted identifiers: `l2t` = `z.object({ mcpServers: z.record(u2t) })`, `u2t` = `JRa()` union, `IFe` = `"Server type must be 'stdio', 'sse', or 'streamable-http'"`.

```js
// base shared keys (s2t):
disabled:      z.boolean().optional()
timeout:       z.number().min(1).max(3600).optional().default(60)
alwaysAllow:   z.array(z.string()).default([])
watchPaths:    z.array(z.string()).optional()
disabledTools: z.array(z.string()).default([])

// union members (u2t):
stdio:         { type: "stdio"|undefined, command: string().min(1) (required), args?, cwd?, env?, url:undefined, headers:undefined }
sse:           { type: "sse", url: string().url() (required), headers?, command:undefined, args:undefined, env:undefined }
streamable-http:{ type: "streamable-http", url: string().url() (required), headers?, command:undefined, args:undefined, env:undefined }
```
- Migrates `cline_mcp_settings.json` → `mcp_settings.json` (rd.mcpSettings) on activation.
- Key divergence from Cline: http literal is `"streamable-http"` (WITH dash) and approve key is `alwaysAllow`.

## Common failure
`"type": "http"` is invalid in BOTH forks. Use `streamableHttp` (Cline/Kiro) or `streamable-http` (Roo).

# globalStorage config paths per assistant (Windows)

Each VS Code-based assistant stores its MCP config in its OWN `globalStorage`
profile. Editing the wrong one is the classic "still invalid after reload" bug.

## VSCode stable (Cline asli)
`%APPDATA%\Code\User\globalStorage\saoudrizwan.claude-dev\settings\cline_mcp_settings.json`

## Kiro  (built on Cline ⇒ Cline 4.x rules, `streamableHttp`)
`%APPDATA%\Kiro\User\globalStorage\saoudrizwan.claude-dev\settings\cline_mcp_settings.json`

## Cursor
`%APPDATA%\Cursor\User\globalStorage\saoudrizwan.claude-dev\settings\cline_mcp_settings.json`

## VSCode Insiders
`%APPDATA%\Code - Insiders\User\globalStorage\saoudrizwan.claude-dev\settings\cline_mcp_settings.json`

## Roo Code 3.x (rooveterinaryinc.roo-cline-<ver>)
`%APPDATA%\Code\User\globalStorage\rooveterinaryinc.roo-cline-<ver>\`  — file is `mcp_settings.json`
(migrated from `cline_mcp_settings.json`; http literal is `streamable-http`).

## Project / workspace MCP
`.mcp.json` at the workspace root — also validated by the running app. A single
bad entry here produces the same "Invalid MCP settings schema" error.

## Legacy / alternate
`~/.cline/data/settings/cline_mcp_settings.json` — older Cline layout; often NOT the
file the current app reads. Scan all candidates before patching.

### Discovery one-liner (cmd)
`dir /b %USERPROFILE%\.vscode\extensions | findstr /i "cline claude roo kiro"`
then grep each `dist\extension.js` for `cline_mcp_settings.json` to confirm the
resolver path and file name for that fork.

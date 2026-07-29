---
name: python-mcp-packaging
description: >
  Install, configure, launch, and validate third-party Python MCP servers from source or git repos.
  Covers optional extras, stdio vs HTTP/SSE transport, background terminal launch under Hermes,
  and strict JSON-RPC session verification over HTTP.
  Trigger: when the user mentions installing or testing a GitHub MCP repo,
  asserts 'MCP server' or 'tools/call' over HTTP, or needs to wrap search/AI tooling
  behind stdio/HTTP endpoints. Also triggers when package install fails due to missing optional deps like fastmcp.
---

# Python MCP Packaging

## Default Install Workflow

1. Use `pip install 'git+https://github.com/.../repo.git'` for git installs.
2. If the package offers MCP extras, install them:  
   `pip install 'git+https://github.com/.../repo.git[mcp]'`
3. Common missing optional dep for MCP servers: `fastmcp`.  
   Fix: `pip install fastmcp`.
4. Verify entry points:  
   - module entry: `python -m package.mcp.server`  
   - console script: `package-mcp --help`

## Launching

- Use local terminal, not npm or bash background wrappers.  
  In Hermes, use `terminal(background=true, notify_on_complete=true)` for servers.
- Stdio mode does **not** run interactive in terminal; it is meant for MCP clients.
- HTTP mode keeps the process attached:  
  `package-mcp --http --host 127.0.0.1 --port 8000 --log-level info`

## JSON-RPC over HTTP / SSE Verification

Use strict JSON-RPC over `/mcp`, not JSON-only.  
Client requirements:

- `Accept: application/json, text/event-stream`
- `Content-Type: application/json`
- Capture session from init response header: `mcp-session-id`
- Subsequent requests use header `Mcp-Session-Id: <session>`

Sequence to call tools from bash / requests:

```python
init = {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "test", "version": "1.0"}}}
r = requests.post(url, json=init, headers={ "Accept": "application/json, text/event-stream", "Content-Type": "application/json" }, timeout=120)
sid = r.headers["mcp-session-id"]

list_tools = {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}
h = { **headers, "Mcp-Session-Id": sid }
r2 = requests.post(url, json=list_tools, headers=h, timeout=120)

ask = {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "ask", "arguments": {"query": "..."}}}
```

Reading SSE stream: filter `event: message`, parse `data: <json>` lines.

## Pitfalls

- Calling `/mcp` without session header returns `400 "Missing session ID"`
- Calling without `Accept: application/json, text/event-stream` returns HTTP 406.
- `python -m brave_api.mcp` fails with "is a package and cannot be directly executed"; use `python -m brave_api.mcp.server`.
- `curl_cffi` missing shows as Python import error if not installed.
- Some console scripts are installed by pip but not discoverable in same shell if Python env changed; verify with `brave-api-mcp --help` or `<package>-mcp --help`.
- If optional MCP extras were installed but import still fails, bypass the bug by pinning `fastmcp` independently.

## Reference

- `references/brave-api-mcp.md` — verified brave-api MCP layout, HTTP bind, env vars, session-header/RPC constraints learned on Windows + Hermes venv.
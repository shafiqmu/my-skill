# brave-api MCP references

Source repo: `https://github.com/iqbalmh18/brave-api` (no published release artifacts)

Installed package from git: `brave-api==0.1.2`
Installed console script: `brave-api-mcp`

## MCP server entry points
- stdio module: `python -m brave_api.mcp.server`
- cli script: `brave-api-mcp`
- broken invocation: `python -m brave_api.mcp` -> "is a package and cannot be directly executed"

## HTTP transport
Default bind: `http://127.0.0.1:8000/mcp`

Flags:
- `--http`
- `--host HOST`
- `--port PORT`
- `--log-level {debug,info,warning,error,critical}`

## Tools exposed
- `ask` — full Brave AI answer + citations + followups
- `search` — web/news SERP, no AI answer
- `suggest` — autocomplete with rich entity suggestions

## Env vars on server side
- BRAVE_BASE_URL default `https://search.brave.com`
- BRAVE_COUNTRY, BRAVE_LANGUAGE, BRAVE_UI_LANG, BRAVE_GEOLOC
- BRAVE_SAFESEARCH: off/moderate/strict
- BRAVE_ENABLE_RESEARCH: true/false/1/0/yes/no
- BRAVE_REQUEST_TIMEOUT
- BRAVE_MAX_RETRIES
- BRAVE_MAX_CONCURRENT

## JSON-RPC over SSE session rules
- init request returns SSE stream; read `mcp-session-id` from init response headers
- follow-up calls require header `Mcp-Session-Id: <id>` exactly
- `/mcp` without session header -> 400 "Missing session ID"
- `/mcp` without `Accept: application/json, text/event-stream` -> 406

## Required headers for HTTP client
```
Accept: application/json, text/event-stream
Content-Type: application/json
Mcp-Session-Id: <from init>
```

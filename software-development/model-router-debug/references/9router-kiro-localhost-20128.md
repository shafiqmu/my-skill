# 9Router / Kiro localhost:20128 troubleshooting notes

## Observed setup
- Router binary/process: `C:\Users\Pongo\AppData\Local\Programs\Kiro\Kiro.exe`
- Router runtime/config dir: `C:\Users\Pongo\AppData\Roaming\9router\`
- Auth files found:
  - `auth/cli-secret` — hex secret used as router bearer credential candidate
  - `jwt-secret` — separate JWT signing secret
- Tunnel file: `tunnel/state.json` shows Cloudflare tunnel `image-utilities-travels-define.trycloudflare.com`
- Client config seen: `C:\Users\Pongo\.cline\data\settings\providers.json` references
  - `baseUrl: http://localhost:20128/v1`
  - `model: kimi-kiro`
  - `apiKey: sk-1ea...866a`

## Observed failure signature
`400 [kiro/claude-haiku-4.5] [400]: Bedrock error message: ... REQUEST_BODY_INVALID_JSON`

Meaning:
- Request reaches router
- Router decides upstream target
- Router sends payload to AWS Bedrock
- Bedrock rejects: payload is not valid JSON for Converse API

## Confirmed checks
- `sk-1ea...866a` → router returns `invalid_api_key`
- `cli-secret` value → router returns `invalid_api_key`
- Minimal `{"model":"kimi-kiro","messages":[...]}` without tools still reaches router, but auth resolution was not confirmed due to unknown accepted auth scheme

## Likely causes
1. Router/local auth scheme != Cline `apiKey` header format
2. `kimi-kiro` -> Bedrock model translation produces invalid payload
3. Tool-use/function-call schema from Cline not converted correctly for Bedrock by this router version

## References
- Router runtime: `runtime/package.json` references `9router-runtime` with `sql.js`
- Router stores persistent state in `db/data.sqlite`

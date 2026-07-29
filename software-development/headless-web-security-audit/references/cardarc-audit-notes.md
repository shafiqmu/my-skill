# Cardarc Audit Notes
Session-specific notes from auditing `https://cardarc.vercel.app` via ZAP 2.17.0 daemon on Windows.

## Environment
- ZAP Cross-platform v2.17.0 at `C:\Users\Pongo\tools\zap\ZAP_2.17.0`
- Java 21 via `winget install --id Oracle.JDK.21`
- API key: `changeme`
- Daemon port: `8090`
- Local `web-check` `node server.js` exited immediately on Windows; not a reliable local API path here.

## Scan results
- Total alerts: 166
- Medium: 80
- Low: 51
- Informational: 35

## Dominant alert groups
- CORS misconfiguration on static assets and routes due to `Access-Control-Allow-Origin: *`
- CSP failures: missing fallbacks, `unsafe-inline`, `unsafe-eval`
- Missing SRI on JS/CSS assets
- Cache-control informational notes across routes
- Timestamp disclosure and suspicious comments in web3 bundles

## Reporting heuristics
- Lead with Medium items in the audit report.
- Separate CORS, CSP, and SRI into distinct remediation sections.
- Treat Vercel/SPA build output as a likely cause for CSP noise before recommending deep rewrites.
- Do not claim high impact for CORS unless unauthenticated sensitive data or IP-gated access is actually exposed.

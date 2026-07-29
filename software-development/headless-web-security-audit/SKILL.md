---
name: headless-web-security-audit
description: >
  Use when auditing websites with headless ZAP plus HTTP/web tools. Covers daemon setup,
  scans, alert triage, and report drafting.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [security, zap, web-audit, headless]
    related_skills: [web-access-fallback, systematic-debugging]
---

# Headless Web Security Audit

Automate website security/health audits using headless ZAP daemon plus HTTP/web-intelligence tools.

## When to Use
- User asks to audit, review, pentest, scan, or check a website/URL.
- User asks for security, performance, headers, SSL, DNS, or tech-stack analysis.
- User asks to compare ZAP, web-check, Nuclei, or similar audit tools for practical use.

## Preflight
- Verify prerequisites: Java JDK for ZAP; Node.js only if you truly need `web-check` locally.
- If prerequisites are missing, install them before running scans.
- Do not claim local `web-check` is ready if the repo is oriented to static/hosted deployment. Treat that path as fallback.

## ZAP Daemon
- On Windows, prefer the Cross-platform zip.
- Start: `java -jar zap-2.17.0.jar -daemon -port 8090 -config api.key=changeme`
- Validate: `curl http://localhost:8090/JSON/core/view/version/?apikey=changeme`
- Expected warm-up: 15-30 seconds before API returns ready.

## Scan Sequence
- Spider: `JSON/spider/action/scan/?apikey=...&url=...`
- Wait: `JSON/spider/view/status/?scanId=0`
- Active scan: `JSON/ascan/action/scan/?apikey=...&url=...`
- Wait: `JSON/ascan/view/status/?scanId=0`
- Alerts: `JSON/alert/view/alerts/?apikey=...&baseurl=...&start=0&count=200`

## Pitfalls
- `Access-Control-Allow-Origin: *` often triggers many false-medium CORS alerts; do not overstate impact unless data is sensitive or authenticated.
- CSP alerts usually reflect framework build constraints; surface them, but do not rewrite CSP blindly.
- On Windows Git Bash, avoid `/tmp` heredocs; write scan output to `C:\tmp` or another guaranteed path.
- Local `web-check` may exit immediately under `node server.js` on Windows; prefer hosted/live URLs or ZAP API for stable automation.

## Recommended Report Shape
1. Scan summary: total alerts and risk counts.
2. Top findings grouped by topic: CORS, CSP, SRI, cache, low-hanging issues.
3. Per-finding: risk, affected paths, evidence, likely cause, remediation.
4. Prioritized action list, highest impact first.
5. Optional next step: broader recon with Nuclei or a curated crawl scope.

## Reference Files
- `references/zap-endpoints.md`: ZAP API endpoints and example request/response patterns.
- `references/cardarc-audit-notes.md`: session-specific patterns from a Vercel-hosted React/Web3 app audit.

# ZAP REST API Endpoints
Quick reference for headless scan workflows. Base URL example: `http://localhost:8090`. All calls need `apikey`.

## Core
- `GET /JSON/core/view/version/?apikey=...`
- `GET /JSON/core/view/mode/?apikey=...`

## Spider
- `GET /JSON/spider/action/scan/?apikey=...&url=<url>`
- `GET /JSON/spider/view/status/?apikey=...&scanId=0`

## Active Scan
- `GET /JSON/ascan/action/scan/?apikey=...&url=<url>&recurse=true&inScopeOnly=false`
- `GET /JSON/ascan/view/status/?apikey=...&scanId=0`

## Alerts
- `GET /JSON/alert/view/alerts/?apikey=...&baseurl=<baseurl>&start=0&count=200`

## Notes
- Spider may not open every route; combine with active scan for fuller coverage.
- `count=200` is a practical single-page maximum for most sites.
- If `baseurl` filtering misses some URLs, pull alerts without it and filter client-side.

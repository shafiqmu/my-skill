# Indonesian Government Site Access Notes

## Known Integrations
- MagangHub (`maganghub.kemnaker.go.id`) uses SIAPkerja (`app-skkni.kemnaker.go.id`) as identity provider.
- There is no public API documentation for MagangHub endpoints as of mid-2026.
- Recommended registration path: SIAPkerja account → MagangHub "Login dengan SIAPkerja" → complete MagangHub profile → select program.

## Cloudflare Behavior
- Government `.go.id` sites commonly use Cloudflare at the edge.
- Requests from cloud/data-center IP ranges are frequently blocked immediately.
- Local residential IPs or local browser automation (`computer_use`) are the reliable paths.
- `robots.txt` and API docs are often also blocked, so public reconnaissance from cloud tools is limited.

## Fallback Hierarchy
1. Local Edge/Chrome/Firefox window via `computer_use`
2. User manual browser + screenshots guided by assistant
3. Preparing next-step materials while waiting for manual access

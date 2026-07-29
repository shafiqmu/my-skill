# Windows cua-driver Setup Reference

## Install Steps Verified (Windows 11, Hermes Desktop)
1. `hermes computer-use install` installs `cua-driver` and adds it to PATH.
2. `cua-driver --version` should print the installed version.
3. `cua-driver doctor` should pass. Useful green signals:
   - `cua-driver ... on win32 — ok`
   - `session_active: MCP session is active.`
   - `ax_capability: UIAutomation is reachable`
   - `screen_capture_capability: D3D11 device reachable`
4. Add `mcp_servers.cua-driver` to Hermes `config.yaml`:
   ```yaml
   mcp_servers:
     cua-driver:
       command: "C:\\Users\\Pongo\\AppData\\Local\\Programs\\Cua\\cua-driver\\bin\\cua-driver.exe"
       args: ["mcp"]
   ```
5. Reload Hermes or run `/reload-mcp`.
6. Verify with `hermes mcp list` and `hermes tools list`.

## Pitfalls
- `cua-driver doctor` passing does NOT guarantee Hermes exposes `computer_use` tool.
- Windows UAC/admin may be needed for scheduled-task autostart registration.
- If `mcp_servers` key is rejected by Hermes, use Hermes Settings UI instead of direct file edit, then reload MCP.
- `list_apps` is available; `list-apps` with hyphen may not be recognized.

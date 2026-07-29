#!/usr/bin/env node
// verify-mcp.js — ad-hoc MCP config scanner/validator for VS Code AI assistants.
// Validates every cline_mcp_settings.json / *.mcp.json under candidate roots
// against the union schema (stdio|sse|streamableHttp) and reports offenders.
// Usage: node verify-mcp.js   (edit ROOTS below to widen/narrow the scan)
const fs = require('fs');
const path = require('path');

const BASE = process.env.USERPROFILE || process.env.HOME;
const ROOTS = [
  path.join(BASE, '.cline'),
  path.join(BASE, '.claude'),
  path.join(BASE, 'AppData', 'Roaming', 'Code'),
  path.join(BASE, 'AppData', 'Roaming', 'Cursor'),
  path.join(BASE, 'AppData', 'Roaming', 'Kiro'),
  path.join(BASE, 'AppData', 'Roaming', 'Code - Insiders'),
  path.join(BASE, 'Desktop'),
  path.join(BASE, 'Documents'),
  path.join(BASE, 'Downloads'),
  path.join(BASE, 'OneDrive'),
];
const SKIP = new Set(['node_modules', '.git', 'pnpm', 'cache', 'dist', 'build', 'out',
  'AppData\\Local\\pnpm', 'AppData\\Local\\Programs', 'AppData\\Local\\Temp']);

function isValidUrl(u){ try { new URL(u); return true; } catch { return false; } }

function validateServer(s) {
  const errs = [];
  const hasCmd = typeof s.command === 'string' && s.command.length >= 1;
  const hasUrl = typeof s.url === 'string' && isValidUrl(s.url);
  const t = s.type;
  if (t === undefined || t === 'stdio') { if (!hasCmd) errs.push('stdio requires command'); }
  else if (t === 'sse') { if (!hasUrl) errs.push('sse requires valid url'); }
  else if (t === 'streamableHttp' || t === 'streamable-http') { if (!hasUrl) errs.push(t + ' requires valid url'); }
  else errs.push('INVALID type "' + t + '" (allowed: stdio|sse|streamableHttp)');
  return errs;
}
function validateFile(file) {
  let raw; try { raw = fs.readFileSync(file, 'utf8'); } catch { return { status: 'UNREADABLE' }; }
  const o = raw.trim();
  if (!o || o === '{}' || o === '{"mcpServers":{}}') return { status: 'EMPTY_OK' };
  let n; try { n = JSON.parse(raw); } catch (e) { return { status: 'BAD_JSON', error: e.message }; }
  if (!n || typeof n !== 'object' || !n.mcpServers || typeof n.mcpServers !== 'object') return { status: 'NO_MCPSERVERS' };
  const all = [];
  for (const [name, s] of Object.entries(n.mcpServers))
    if (s && typeof s === 'object') { const e = validateServer(s); if (e.length) all.push(name + ': ' + e.join('; ')); }
  if (all.length) return { status: 'INVALID', error: all.join(' | ') };
  return { status: 'VALID', count: Object.keys(n.mcpServers).length };
}
function shouldSkip(p) {
  const rel = path.relative(BASE, p);
  for (const s of SKIP) if (rel.startsWith(s) || rel.split('\\').includes(s)) return true;
  return false;
}
const found = [];
(function walk(dir) {
  let ents; try { ents = fs.readdirSync(dir, { withFileTypes: true }); } catch { return; }
  for (const e of ents) {
    const full = path.join(dir, e.name);
    if (shouldSkip(full)) continue;
    if (e.isDirectory()) walk(full);
    else if (e.name === 'cline_mcp_settings.json' || e.name.endsWith('.mcp.json')) found.push(full);
  }
})(BASE);

console.log('=== MCP config scan (ad-hoc) ===\nFiles found: ' + found.length + '\n');
let problems = 0;
for (const f of found) {
  const short = f.replace(BASE + path.sep, '');
  const r = validateFile(f);
  if (r.status === 'VALID') console.log('PASS  ' + short + '  (' + r.count + ' servers)');
  else if (r.status === 'EMPTY_OK') console.log('PASS  ' + short + '  (empty)');
  else { problems++; console.log('FAIL  ' + short + '  [' + r.status + '] ' + (r.error || '')); }
}
console.log('\n' + (problems === 0
  ? 'SUMMARY: no invalid MCP config files found under scanned roots.'
  : 'SUMMARY: ' + problems + ' file(s) would trigger "Invalid MCP settings schema".'));
process.exit(problems === 0 ? 0 : 1);

// Ad-hoc verification script: 9Router gateway at localhost:20128 (e.g. Cline config).
// Run via:  cmd /c "node C:\Users\Pongo\AppData\Local\hermes\skills\software-development\model-router-debug\scripts\verify-9router-cline.js"
// Reads the REAL active key from the 9Router SQLite DB at runtime (never prints the raw key).
// Use ENV PORT=20129 etc. to override; ENV MODEL=kimi-kiro to override target model.

const os = require('os');
const path = require('path');
const DB_PATH = path.join(process.env.APPDATA, '9router', 'db', 'data.sqlite');
const BETTER_SQLITE = path.join(process.env.APPDATA, '9router', 'runtime', 'node_modules', 'better-sqlite3');
const BASE = 'http://localhost:' + (process.env.PORT || '20128') + '/v1';
const MODEL = process.env.MODEL || 'kimi-kiro';

let pass = 0, fail = 0;
function check(name, ok, detail) {
  console.log((ok ? 'PASS' : 'FAIL') + ' - ' + name + (detail ? ' :: ' + detail : ''));
  ok ? pass++ : fail++;
}

(async () => {
  let KEY = '';
  try {
    const D = require(BETTER_SQLITE);
    const db = new D(DB_PATH, { readonly: true });
    const row = db.prepare("SELECT key FROM apiKeys WHERE isActive=1 LIMIT 1").get()
            || db.prepare("SELECT key FROM apiKeys LIMIT 1").get();
    KEY = row ? row.key : '';
    const settings = db.prepare("SELECT data FROM settings LIMIT 1").get();
    const reqKey = settings ? JSON.parse(settings.data).requireApiKey : null;
    check('9Router requireApiKey gate', reqKey !== false, 'requireApiKey=' + reqKey);
  } catch (e) {
    check('9Router DB readable', false, e.message);
  }

  // 1) models
  try {
    const r = await fetch(BASE + '/models');
    const j = await r.json();
    const ids = (j.data || []).map(m => m.id);
    check('base URL /v1/models reachable', r.ok && ids.length > 0, 'models=' + ids.length);
    check('model "' + MODEL + '" present', ids.includes(MODEL));
  } catch (e) { check('base URL /v1/models reachable', false, e.message); }

  // 2) empty key -> rejected
  try {
    const r = await fetch(BASE + '/chat/completions', {
      method: 'POST',
      headers: { 'Authorization': 'Bearer ', 'Content-Type': 'application/json' },
      body: JSON.stringify({ model: MODEL, messages: [{ role: 'user', content: 'hi' }], max_tokens: 5 })
    });
    const j = await r.json();
    const err = (j.error && j.error.message) || '';
    check('empty key rejected', /[Ii]nvalid API key|[Mm]issing API key/.test(err), err || 'no error');
  } catch (e) { check('empty key rejected', false, e.message); }

  // 3) valid key -> success
  if (KEY) {
    try {
      const r = await fetch(BASE + '/chat/completions', {
        method: 'POST',
        headers: { 'Authorization': 'Bearer ' + KEY, 'Content-Type': 'application/json' },
        body: JSON.stringify({ model: MODEL, stream: false, messages: [{ role: 'user', content: 'reply exactly: OK' }], max_tokens: 5 })
      });
      const t = await r.text();
      const m = t.match(/"model":"([^"]+)"/);
      check('valid key -> chat succeeds (routes to ' + (m ? m[1] : '?') + ')', /"finish_reason"/.test(t), t.slice(0, 120));
    } catch (e) { check('valid key -> chat succeeds', false, e.message); }
  } else {
    check('valid key -> chat succeeds', false, 'no key found in DB');
  }

  console.log('\nSUMMARY: ' + pass + ' passed, ' + fail + ' failed');
  process.exit(fail === 0 ? 0 : 1);
})();

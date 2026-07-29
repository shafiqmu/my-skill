---
name: model-router-debug
description: >
  Debug local OpenAI-compatible model routers/proxies that return 4xx/5xx,
  schema/payload errors, or auth mismatches. Covers local 9Router/Kiro-style
  setups, Bedrock/Anthropic payload transformation failures, config inspection,
  and reproducible probe workflows. Use when the user sees “invalid_api_key”,
  “REQUEST_BODY_INVALID_JSON”, or model-routing errors coming from localhost
  router services.
tags:
  - local-model-router
  - proxy-debug
  - 9router
  - bedrock
  - openai-compatible
  - troubleshooting
tools:
  - terminal
  - execute_code
  - read_file
  - search_files
---

# Model Router Debug — Local OpenAI-Compatible Proxy Troubleshooting

Skill ini untuk menangani error dari **layanan router model AI lokal** (contoh: 9Router/Kiro),
yang biasanya mem-mapping request OpenAI-compatible ke backend lain (Bedrock, Gemini, dll).

## When This Skill Activates

Gunakan ketika:
- Curl/HTTP ke `localhost:<port>/v1/chat/completions`返回 `invalid_api_key` meskipun config IDE sudah diisi
- User nanya "apakah config Cline/IDE saya sudah benar?" dengan Base URL lokal + model lokal
- Mendapat error dari upstream provider seperti `REQUEST_BODY_INVALID_JSON`, `model not found`, schema mismatch
- Ada mismatch antara config aplikasi klien (Cline/Claude Code/Hermes) dan runtime lokal router
- User menyebutkan "localhost:20128", "9Router", "Kiro", "Bedrock", atau "model routing error"

## Reusable probe script
`scripts/verify-9router-cline.js` — jalankan dengan
`cmd /c "node <skill_dir>\scripts\verify-9router-cline.js"` (Windows git-bash mangling,
lihat Pitfall 6). Baca key dari DB di runtime, tes models + empty-key reject + valid-key
success, lalu report PASS/FAIL. Override via ENV `PORT`, `MODEL`, `APPDATA`.

## Diagnostic Protocol

### Phase 1: Minimal probe without auth
```bash
curl.exe -s http://localhost:<PORT>/v1/chat/completions   -H "Content-Type: application/json"   -d "{\"model\":\"<MODEL>\",\"messages\":[{\"role\":\"user\",\"content\":\"hi\"}]}"
```
Catat status code dan body.

Jika:
- `200` dengan response chat → router oke, masalah di auth header klien
- `401/403 invalid_api_key` → router membutuhkan credential berbeda dari config klien
- `400 invalid_json/body` → router menemukan payload rusak sebelum ke upstream

### Phase 2: Find router auth/config files
Cari konfigurasi lokal router:
```
%APPDATA%\\9router\\auth\\
%APPDATA%\\9router\\db\\
%APPDATA%\\<router>\\*.json|*.yaml|*.toml
```
Baca:
- `auth/cli-secret`, `jwt-secret`, atau token file lainnya
- Config model mapping: apakah model ID `kimi-kiro` benar-benar di-map ke model backend yang valid?

#### 9Router specifics (concrete, verified)
9Router (lokal, default port `20128`) menyimpan state di SQLite, BUKAN di file JSON:
- DB: `%APPDATA%\9router\db\data.sqlite`
- API key valid klien → tabel `apiKeys` (kolom `key`, `name`). Query:
  `SELECT key FROM apiKeys WHERE name='sa';`  (atau cek baris `isActive=1`)
- Gate auth diatur di tabel `settings` (kolom `data` JSON) → field `requireApiKey`.
  Jika `true`, gateway WAJIB API key valid, else 401.
- Model yang muncul di `/v1/models` ≠ backend asli. Contoh nyata:
  combo `kimi-kiro` di DB `combos` = alias ke `kr/claude-sonnet-4.5`
  (nama "kimi" menipu — route-nya Sonnet 4.5, bukan Kimi K2).
  Alias model ada di tabel `kv` (scope `modelAliases`) & `combos`.
- Baca DB via better-sqlite3 yg sudah ada di runtime router:
  `node -e "..."` GAGAL di git-bash (lihat Pitfall 6). Tulis script file lalu
  jalankan dengan `cmd /c "node C:\path\native.js"`.

**Error semantics yang sering salah dibaca:**
- `Missing API key` = header `Authorization` sama sekali tidak ada / kosong.
- `Invalid API key` = header ada tapi value ditolak (salah/kadaluarsa).
- `/v1/models` balik 200 ≠ chat jalan. SELALU lanjut tes `/v1/chat/completions`
  dengan key minimal (dan dengan key valid) sebelum klaim config "sudah benar".
- Config model mapping: apakah model ID `kimi-kiro` benar-benar di-map ke model backend yang valid?

### Phase 3: Probe with router auth
Gunakan credential yang ditemukan di Phase 2, bukan config klien:
```bash
curl.exe -s http://localhost:<PORT>/v1/chat/completions   -H "Content-Type: application/json"   -H "Authorization: Bearer <TOKEN_FROM_ROUTER_AUTH>"   -d "{\"model\":\"<MODEL>\",\"messages\":[{\"role\":\"user\",\"content\":\"hi\"}]}"
```

Jika probe ini error berbeda dari Phase 1 → masalahnya di auth mismatch antara klien dan router.
Jika probe ini lolos → masalahnya di format header auth dari aplikasi klien.

### Phase 4: Upstream payload failure
Jika minimal probe lolos, tapi request dengan tools/system prompt gagal:
- Kurangi request menjadi minimal: tanpa `tools`, tanpa `system`, tanpa `temperature`
- Tambah komponen satu per satu untuk isolasi field mana yang pecah
- Untuk Bedrock: pastikan router benar-benar mengonversi schema OpenAI → Bedrock Converse API
  tools biasanya jadi pemicu umum di router versi lama

### Phase 5: Model mapping verification
Cek apakah model ID yang dikirim klien (`kimi-kiro`) benar-benar ada di router.
Beberapa router langsung return `invalid_model` atau meneruskan nama yang tidak dikenal ke provider.

## PowerShell Quirks

- `curl` di PowerShell adalah alias `Invoke-WebRequest`, bukan curl asli.
- Gunakan `curl.exe` untuk semantics POSIX curl yang diharapkan skrip di atas.
- PowerShell不支持 `&&` chaining; gunakan `;` atau `cmd /c`.

## Evidence Bundle

Untuk setiap kesalahan router, catat:
- File konfigurasi yang terlihat
- Probe request dan response (tanpa credential sensitif)
- Model mapping apa yang aktif
- Header auth apa yang dikirim klien vs apa yang diterima router
- Langkah recover yang berhasil

## Recovery Actions

| Diagnosis | Recovery |
|---|---|
| Klien kirim auth salah | Set apiKey/baseUrl di IDE ke nilai yang seharusnya, atau disable auth jika router tidak membutuhkannya |
| Router auth berbeda | Update router untuk menerima auth klien, atau pasang bridge/middleware |
| Tools schema pecah | Matikan tools sementara, atau update router ke versi yang memperbaiki konversi tool schema |
| Model mapping salah | Tambahkan/konfirmasi model ID di konfigurasi router |
| Payload upstream invalid | Update router atau kurangi kompleksitas request sampai baseline lolos |

## Pitfalls

1. **Auth file bukan API key klien** — banyak router lokal punya `cli-secret`/`jwt-secret` terpisah dari `apiKey` klien. Jangan menganggap keduanya sama.
2. **PowerShell `curl` alias** — selalu gunakan `curl.exe` untuk debugging HTTP di PowerShell.
3. **Provider mismatch** — `kimi-kiro` mungkin di-route ke Bedrock, tapi nama itu bukan model ID Bedrock yang valid. Cek mapping di router.
4. **Tool-use schema conversion** —OpenAI `tools` ke Bedrock `Converse` tools conversion sering broken di router versi tua.
5. **Model ID menipu** — nama combo (mis. `kimi-kiro`) bisa jadi alias ke model
   sama sekali berbeda (Sonnet 4.5). Jangan asumsikan nama = backend. Cek tabel
   `combos`/`kv` di DB router, lalu konfirmasi dengan tes chat `stream:false`
   dan baca field `"model"` di response.
6. **Windows git-bash node path mangling** — terminal Hermes di Windows jalan di
   git-bash/MSYS. Menjalankan `node /c/Users/.../script.js` (atau path MSYS) bikin
   node salah-parse jadi `C:\c\Users\...` → `MODULE_NOT_FOUND`. FIX: tulis script
   ke path native (mis. `C:\Users\Pongo\foo.js`), lalu jalankan lewat
   `cmd /c "node C:\Users\Pongo\foo.js"`. Jangan pakai `-e` inline buat path Windows.
   (Urutan: write_file → cmd /c node <native path> → del file.)

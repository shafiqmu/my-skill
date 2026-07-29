---
name: reference-worthiness
description: >
  Evaluate whether a public artifact is worth using, citing, or adopting.
  Covers GitHub repos, curated lists, model cards, packages, docs, datasets,
  tools, and similar references. Produces structured verdicts with evidence,
  not just vibes. Use whenever the user asks "is this worth it?", "worth??",
  "apakah bagus?", "review this repo/resource/tool", "recommend or discard",
  or any judgment about a public reference’s reliability/usefulness.
category: research
tags:
  - review
  - reference
  - evaluation
  - verdict
  - github
  - curation
  - evidence
  - triage
  - research
tools:
  - terminal
  - execute_code
  - web_search
  - web_extract
  - browser_navigate
  - browser_snapshot
  - browser_vision
  - web_access-fallback
  - browser-access-fallback
  - deep-reasoning
  - llm-wiki
  - github-repo-management
  - arxiv
  - mega-research
  - critical-thinking
  - not
---

# Reference Worthiness — Structured Evaluation Protocol

Skill ini menjawab pertanyaan singkat dari user tentang apakah suatu repositori,
daftar curated, model, package, tools, atau referensi publik lain “worth” dipakai,
disitasi, atau diadopsi.

## Core rule

Verdict dulu, lalu narasi.
- Pertama: label singkat, misal `Worth`, `Worth sebagai starting point, tapi...`, `Tidak worth`, `Perlu verifikasi lebih lanjut`.
- Kemudian: poin-poin pendukung dengan evidence, bukan cuma “banyak star”.
- Jangan lebay. User sudah sinyal: lebih suka teks padat daripada essay.

## Evaluation taxonomy

Klasifikasikan artifact sebelum menilai:

| Class | Examples | Evaluation priority |
|---|---|---|
| Software/repo | GitHub repo, package, tool | Maintenance, license, issue health, binary/install path |
| Curated list | awesome-*, curated collections | Curation quality, maintenance, gaps, implicit criteria |
| Model card | HF, ModelScope, GGUF | Provider, license, eval evidence, hardware req |
| Dataset | Hugging Face dataset, Kaggle | Provenance, license, size, curation, contamination risk |
| Paper/arxiv | Preprint, published paper | Authors, venue, reproducibility, retraction status |
| API/SaaS | Cloud service, endpoint | Auth, rate limits, pricing, TOS, uptime |
| Guide/tutorial | Blog, docs, walkthrough | Author expertise, accuracy, recency, completeness |

## Evidence hierarchy for repos/software

Evaluasi cepat via GitHub API/probe:

```yaml
ref_meta:
  identity:
    full_name: ...
    owner: ...
    description: ...
    language: ...
    license: ...
    topics: [...]
  health:
    stars: N
    forks: N
    watchers: N
    network_count: N
    subscribers: N
    open_issues: N
    archived: yes/no
    disabled: yes/no
    fork: yes/no
    pushed_at: ...
    created_at: ...
    size_kb: N
  content:
    tree_depth: N
    primary_files: [README.md, pyproject.toml, ...]
    has_tests: yes/no
    has_ci: yes/no
    binary_release: yes/no
    installer_path: ...
  releases:
    latest_tag: ...
    latest_date: ...
    rc_count: N
    stability: stable | rc | dev
  risk_flags:
    - no_license
    - single_maintainer
    - sparse_readme
    - archived
    - high_issue_backlog
    - unsupported_platform
```

## Minimal quick-check workflow

Jika web extract/search diblokir billing:

1. `git ls-remote https://github.com/<owner>/<repo>.git HEAD`
2. `curl -sL https://api.github.com/repos/<owner>/<repo> | python3 -m json.tool` ambil meta
3. `curl .../git/trees/<default_branch>?recursive=1` lihat struktur file
4. `curl .../contents/README.md` lalu base64-decode untuk konten primer
5. Jika repo berfokus release: `curl .../releases?per_page=10`

Ini cukup untuk struktur, deskripsi, aktivitas, dan README tanpa perlu browser.

## Curated list evaluation checklist

Selain repo meta, tambahkan:

- Apakah kriteria kurasi tercantum? Jika tidak: 🔴
- Apakah ada timestamp per entri? Jika tidak: 🟡
- Berapa entri? Apakah terlalu tipis? Apakah terlalu luas?
- Apakah ada kontradiksi/overlap antar entri?
- Apakah entri menunjuk ke sumber canonical atau fork/mirror?
- Apakah ada kolom "security/audit/risk" untuk protocol/tools?

## Model card evaluation checklist

- Provider resmi vs komunitas
- License: Apache/MIT vs non-commercial vs no license
- Apakah ada model card resmi di HF/ModelScope?
- Apakah ada benchmark?
- Apakah ada catatan quantization/format yang didukung?
- Hardware requirement vs RAM/GPU user

## Verdict template

```
Worth / Worth sebagai X / Tidak worth / Perlu verifikasi lebih lanjut — singkat alasan.

Yang benar:
- ...

Yang kurang:
- ...

Jika kamu pakai sebagai [use-case], rekomendasi: ...
```

## Anti-patterns to avoid

- “banyak star = bagus” tanpa mempertimbangkan archived, maintenance, atau single maintainer.
- Menganggap curated list authoritative tanpa cek kriteria kurasi.
- Melihat README saja, tidak lihat struktur repo / releases / issue health.
- Mengulang seluruh isi repo ke user; cukup ringkasan + verdict.
- Tidak menyebutkan batasan platform/modal.

## Integration

- `deep-reasoning`: untuk analisis kontradiksi antar entri curated list atau argumentasi “worth vs not worth”
- `critical-thinking`: untuk memaksa premise dan bukti yang melandasiverdict
- `llm-wiki`: untuk menyimpan hasil evaluasi sebagai provenance untuk referensi di masa depan
- `mega-research`: bila evaluasi memperluas ke survey eksternal lebih luas
- `web-access-fallback` / `browser-access-fallback`: bila GitHub/providers diblok
- `github-repo-management`: untuk repo risk score + protection rules jika user ingin mengadopsi repo

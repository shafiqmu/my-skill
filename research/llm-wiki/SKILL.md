---
name: llm-wiki
description: >
  Upgraded knowledge-base engine: layered raw→compiled→schema architecture with
  provenance, contradiction tracking, confidence tagging, drift detection,
  temporal reasoning, cross-wiki synthesis, and linting heuristics.
  Builds on Karpathy's LLM Wiki pattern and turns it into an auditable,
  compounding research memory system.
triggers:
  - "buat wiki"
  - "buka wiki"
  - "tambah ke wiki"
  - "ingest"
  - "knowledge base"
  - "basis pengetahuan"
  - "lint wiki"
  - "health check wiki"
  - "cross-reference wiki"
  - "update wiki"
  - "wiki drift"
category: research
tools:
  - web_search
  - web_extract
  - read_file
  - write_file
  - search_files
  - execute_code
  - arxiv
  - openscience
  - deep-reasoning
---

# LLM Wiki — Upgraded Knowledge System

Skill ini mengubah wiki dari "catatan markdown" menjadi **sistem ingatan penelitian
yang teraudit, terautentikasi, dan terkompound**.

Kaset ini menggabungkan pola Karpathi dengan:
- provenance hash + drift detection
- contradiction tracking + confidence tagging
- temporal layer untuk他知道 berita update
- source-triad completeness scoring
- audit protocol untuk wiki integrity
- cross-wiki synthesis capability

## When This Skill Activates

Use when the user:
- creates, builds, opens, updates, or audits a wiki/knowledge base
- ingests URLs, PDFs, transcripts into their notes
- asks a query best answered by previously ingested sources
- needs contradiction detection or staleness metrics
- mentions "basis pengetahuan", "knowledge graph", "wiki", "catatan penelitian"

## Wiki Location

**Location:** Set via `WIKI_PATH` environment variable.

Default: `~/research-wiki` (changed from `~/wiki` to avoid accidental creation).

```bash
WIKI="${WIKI_PATH:-$HOME/research-wiki}"
```

## Architecture: Upgraded Four-Layer Design

```
research-wiki/
├── SCHEMA.md            # Layer 0: Meta-schema + conventions + policy
├── INDEX.md             # Layer 1c: Master catalog with triads, confidence, staleness
├── CHANGELOG.md         # Layer 1d: Append-only provenance log
├── MANIFEST.jsonl       # Layer 1e: Machine-readable ledger for automation
├── raw/                 # Layer 1: Immutable source receipts
│   ├── articles/        # Web articles, news, blogs
│   ├── papers/          # PDFs, arxiv papers
│   ├── transcripts/     # Meeting notes, interviews
│   ├── datasets/        # CSV, JSON, structured data
│   └── assets/          # Images, diagrams referenced by sources
├── compiled/            # Layer 2: Agent-written synthesis pages
│   ├── entities/        # People, orgs, products, models, laws
│   ├── concepts/        # Topics, theories, frameworks, methods
│   ├── comparisons/     # Side-by-side analyses with triad table
│   ├── timelines/       # Chronological evolution pages
│   └── queries/         # Filed query results worth keeping
├── meta/                # Layer 3: Cross-cutting analytics
│   ├── contradiction-map.md
│   ├── confidence-heatmap.md
│   ├── drift-log.md
│   ├── triad-coverage.md
│   └── topic-clusters.md
└── _archive/            # Superseded material, never deleted
```

### Design Changes from Base LLM Wiki

| Original | Upgraded | Rationale |
|---|---|---|
| `raw/` is entire Layer 1 | `raw/` stays Layer 1 but gains `MANIFEST.jsonl` | Machine-readable audit trail |
| Single `index.md` | `INDEX.md` + `meta/*` analytics | Discoverability + health monitoring |
| `log.md` | `CHANGELOG.md` + `MANIFEST.jsonl` | Human-readable + machine-readable |
| No staleness metric | `meta/staleness-metrics.md` | Active knowledge decay monitoring |
| Simple contradiction flag | `meta/contradiction-map.md` | Full contradiction graph |
| No drift detection | `meta/drift-log.md` with SHA-256 | Silent source-change detection |
| Single wiki assumption | Cross-wiki awareness via `deep-reasoning` integration | Multi-domain synthesis |

### Layer Policy (Strict)

- **Layer 1 (`raw/`)**: Immutable after ingest. Agent reads but never modifies.
  If a raw source is wrong, fix at Layer 2 and log the correction.
- **Layer 2 (`compiled/`)**: Agent-owned, continuously updated. May contradict
  other pages; contradictions are tracked in `meta/contradiction-map.md`.
- **Layer 3 (`meta/`)**: Generated from GitHub Actions or scheduled maintenance.
  Human-readable analytics.
- **Layer 0 (`SCHEMA.md`)**: Behaves as a policy document. Changes require user
  approval unless correcting a typo.

## Orientation Protocol (Mandatory Every Session)

Before ingesting or querying, the agent MUST:

```bash
WIKI="${WIKI_PATH:-$HOME/research-wiki}"
# 1. Read schema
read_file "$WIKI/SCHEMA.md"
# 2. Read index
read_file "$WIKI/INDEX.md"
# 3. Read changelog tail
read_file "$WIKI/CHANGELOG.md" offset=<last 50 lines>
# 4. Read manifest head+tail
read_file "$WIKI/MANIFEST.jsonl" offset=1 limit=50
# 5. Read contradiction map
read_file "$WIKI/meta/contradiction-map.md"
# 6. Re-index via search if needed for domain terms
```

Only after orientation may the agent ingest, query, or lint.

## SCHEMA.md — Upgraded Template

```markdown
# Wiki Schema

## Domain
[Specific domain. Be narrow. "AI policy regulation 2023-2026" not "tech".]

## Governance
- Curator: [human name, role]
- Agent policy: [read/write/query/lint permissions]
- Cross-wiki links: [allowed wiki paths if any]

## Conventions
- Files: lowercase, hyphens, no spaces, max 64 chars before extension
- Every page: YAML frontmatter with required + optional fields
- `[[wikilinks]]` minimum 2 outbound + 2 inbound recommended
- Update policy: newer > older; when contradictory, note both + flag
- No page > 180 lines; split and cross-link instead
- Provenance markers: `^[raw/articles/source.md]` on 3+ source claims
- Every action: log to CHANGELOG.md + append to MANIFEST.jsonl

## Frontmatter Schema

**Required:**
```yaml
---
title: Page Title
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: entity | concept | comparison | timeline | query | dataset | method
tags: [tag1, tag2]  # must be in taxonomy below
sources: [raw/papers/x.md, raw/articles/y.md]
---
```

**Optional (recommended for non-trivial pages):**
```yaml
# Epistemic quality signals
confidence: high | medium | low        # how well-supported
contested: true                        # set when unresolved contradictions
contradictions: [other-page-slug]      # pages this conflicts with
replication_status: replicated | unreplicated | mixed | N/A
population_scope: [demographic, geography, time window]
funding_sources: [org1, org2]         # conflicts of interest note
retraction_status: clean | corrected | retracted | disputed
---
```

## Tag Taxonomy
[10-20 top-level tags, enforced. New tags added here first.]

## Page Thresholds
- **Create** when entity/concept appears in 2+ sources or is central to one
- **Update** when new source adds meaningful information
- **Archive** when fully superseded → move to `_archive/`
- **Do NOT create** for passing mentions, domain-irrelevant entities

## Retention Policy
- `raw/`: keep indefinitely; never delete
- `_archive/`: reviewed yearly
- `CHANGELOG.md`: rotate yearly; old files preserved as `CHANGELOG-YYYY.md`
- `MANIFEST.jsonl`: append-only forever; compact quarterly into `MANIFEST-COMBINED.jsonl`

## Cross-Wiki Policy (Optional)
```yaml
external_wikis:
  - path: /path/to/other-wiki
    scope: economics-only  # restrict cross-links to this domain
    sync_frequency: weekly
```
```

## Raw Source Ingest — Upgraded Protocol

When ingesting a new source:

### Step 1: Raw Receipt with Provenance

Save to `raw/` with exact frontmatter:

```yaml
---
source_slug: descriptive-name-here
source_url: https://example.com/article
ingested: YYYY-MM-DD
ingested_by: agent-name
sha256: <hex digest of content body only, computed after ingest>
content_hash_algo: sha256
original_format: url | pdf | paste | transcript
retrieval_date: YYYY-MM-DD
language: id | en | ...
status: active | corrected | superseded
corrections: [raw/notes/correction-x.md]  # if any
---
```

Compute SHA-256 via `execute_code`:
```python
import hashlib
with open(path, 'rb') as f:
    body = f.read()
    # Split frontmatter if present
    content = body.split(b'---', 2)[-1]
    sha256 = hashlib.sha256(content).hexdigest()
print(sha256)
```

### Step 2: Triad Classification

Classify the source immediately:

| Class | Criteria | Action |
|---|---|---|
| Primary | Original data, first publication, peer-reviewed | Weight 5, create/update entities |
| Secondary | Reputable analysis, different institution | Weight 4, update compiled pages |
| Tertiary | Expert summary, review, trade press | Weight 3, corroborate only |
| Raw signal | Social media, anecdote, press release | Weight 1-2, file only if no better source |

### Step 3: Entity & Concept Extraction

Before writing, enumerate all entities/concepts this source touches.
Then `search_files` to find existing pages. This single step prevents 80% of duplicates.

### Step 4: Write/Update Compiled Pages

Rules:
- Every new or updated page gets `[[wikilinks]]` to and from 2+ existing pages
- Every claim synthesized from 3+ sources gets provenance markers: `^[raw/articles/source.md]`
- New claims default to `confidence: medium` until corroborated
- Contradictions with existing content are resolved per Update Policy below

### Step 5: Update Index + Manifest + Changelog

- `INDEX.md`: add new pages alphabetically under correct section
- `MANIFEST.jsonl`: append one JSON line per source processed
- `CHANGELOG.md`: append human-readable entry

**MANIFEST.jsonl format (one JSON per line):**
```jsonl
{"date":"2026-07-08","action":"ingest","source":"raw/articles/example.md","entities_touched":["AI","transformer"],"pages_created":1,"pages_updated":3}
{"date":"2026-07-08","action":"lint","issues_found":4,"severity":"medium"}
```

### Step 6: Report Delta

Report to user: files created, files updated, contradictions found, pages needing review.

## Contradiction Policy

When new evidence contradicts existing content:

1. **Do not silently overwrite**. Both positions are preserved.
2. Add `contradictions: [other-page-slug]` to BOTH pages' frontmatter.
3. Append to `meta/contradiction-map.md`:

```markdown
## [YYYY-MM-DD] C-042: [short title]

| Claim page | Contradicting page | Nature | Resolution | Date |
|---|---|---|---|---|
| `concepts/x` | `concepts/y` | Numeric claim differs | Both stated; flag for review | YYYY-MM-DD |

Sources:
- `C-042-A`: raw/articles/source-a.md — claim value
- `C-042-B`: raw/articles/source-b.md — conflicting claim
```

4. The user is notified. Resolution is never automatic for `confidence: high` pages.

## Drift Detection Protocol

On every session start and on demand:

```python
import hashlib, json, pathlib
wiki = pathlib.Path("$WIKI/raw")
manifest_path = wiki.parent / "MANIFEST.jsonl"

for raw_file in wiki.rglob("*.md"):
    # Read stored sha from frontmatter
    # Recompute sha from current body
    # Compare; if different: flag in meta/drift-log.md
```

Trigger re-ingest for:
- URL sources where hash changed
- Sources marked `status: corrected` but showing new content

## Lint Protocol

Run weekly or on demand. Output to terminal, append summary to `CHANGELOG.md`.

### Lint Checks

1. **Manifest drift**: SHA mismatch count
2. **Broken wikilinks**: `[[target]]` where `target` doesn't exist
3. **Orphan pages**: pages with zero inbound links from compiled pages
4. **Frontmatter violations**: missing required fields, tags not in taxonomy
5. **Staleness**: pages whose `updated` is >N days older than newest source touching same entities
   - Calibrate N by domain: breaking news = 7d, science = 90d, philosophy = 365d
6. **Page size**: flag any page > 180 lines
7. **Triad completeness**: pages claiming `confidence: high` without at least 1 primary + 1 secondary source
8. **Contradiction backlog**: pages with `contested: true` older than 30d without resolution
9. **Tag sprawl**: tags in files not present in SCHEMA.md taxonomy
10. **Cross-wiki health**: external wikilinks still valid (if cross-wiki enabled)

### Lint Output Format

```markdown
# Wiki Lint Report — YYYY-MM-DD

## Critical (fix before next ingest)
- [C-001] ...

## Warnings (fix this week)
- [W-001] ...

## Info (no action needed)
- [I-001] ...

## Metrics
- Total pages: N
- Total sources: N
- Orphan rate: X%
- Broken link rate: X%
- Contradiction count: N
- Avg staleness: Nd
- Triad coverage: X%
```

## Query Protocol

When user asks a question:

1. Read `INDEX.md` and `MANIFEST.jsonl` for relevant pages
2. Search content for keyword hits
3. Read candidate pages; prioritize by confidence, recency, triad completeness
4. Synthesize answer with explicit citations: `^[compiled/concepts/x.md]`
5. If answer spans pages with contradictions, surface them:
   "Note: `compiled/concepts/a.md` states X, while `compiled/concepts/b.md` states Y."
6. If answer quality would be 🟡 or 🔴, say so before answering
7. If the query reveals a gap, create a `queries/` page with what's known + what's missing

## Update Policy

| Scenario | Action |
|---|---|
| New source supports existing `high` claim | Add to evidence; bump `updated`; add provenance |
| New source adds nuance to `high` claim | Downgrade to `medium`; expand page |
| New source contradicts `high` claim | Do NOT overwrite; mark both `contested`; create contradiction entry; notify user |
| New source conflicts with `low` claim | Update claim; remove `contested` if resolved |
| Entity mentioned in 2nd source | Create/update entity page; add cross-links |
| Source updated in raw/* | Re-ingest; run drift hash check first; update compiled pages |

## Cross-Wiki Synthesis

When `external_wikis` is configured in `## SCHEMA.md`:

1. Load external `INDEX.md` via `read_file` or `web_extract` if served
2. Search for aligned entities across wikis
3. Surface cross-domain contradictions in `meta/cross-wiki-contradictions.md`
4. Be conservative: only link if entity is unambiguously the same object

## Obsidian Integration

- `[[wikilinks]]` work natively
- Dataview queries powered by YAML frontmatter
- `confidence` and `contested` fields support filters
- Set attachment folder to `raw/assets/`
- Install Dataview plugin for advanced queries

## Obsidian Headless (server use)

Same as base LLM Wiki, plus:
- Cross-wiki sync only if explicitly enabled
- Wiki integrity lint runs automatically before sync

## Pitfalls (Upgraded)

- **Immutable raw/ is non-negotiable** — corrections go to compiled/
- **Orientation is mandatory every session** — skipping creates duplicates
- **MANIFEST.jsonl is the audit trail** — never skip appending
- **SHA drift is a feature, not noise** — treating all changes as suspicious prevents source corruption
- **Contradictions compound** — unresolved contradictions become noise over time
- **Triad-incomplete pages cannot be confidence: high** — enforce this in lint
- **No orphan pages** — every page must link to ≥2 others
- **Ask before mass-update touching >10 pages**
- **Archive, don't delete** — research value often resurfaces
- **Provenance markers are mandatory on synthesis pages** — otherwise the wiki degrades into unsupported claims
- **Cross-wiki links are opt-in per entity** — do not aggressively link across domains

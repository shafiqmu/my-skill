---
name: blogwatcher
description: >
  Upgraded monitoring + research ingestion skill. Actively tracks blogs, RSS/Atom feeds,
  changelogs, and prerelease channels, then feeds signals into evidence tables,
  contradiction tracking, and knowledge-base updates. Use for continuous monitoring
  of research, packages, companies, markets, or any time-bound stream where
  drift matters.
category: research
tags:
  - monitoring
  - rss
  - research
  - ingestion
  - continuous-intelligence
  - evidence
  - live-monitoring
tools:
  - terminal
  - execute_code
  - web_search
  - web_extract
  - deep-reasoning
  - llm-wiki
  - arxiv
---

# Blogwatcher — Upgraded Monitoring & Continuous Intelligence

Blogwatcher bukan lagi tool pasif buat "refresh RSS". Ia adalah pipeline
intelijen berkelanjutan yang:
- Menangkap sinyal dari feed/blog/changelog
- Menormalisasi jadi evidence items
- Menyimpulkan tren, drift, dan anomali
- Meneruskan ke `llm-wiki` + `deep-reasoning` untuk sintesis

## When This Skill Activates

Use when the user:
- monitors publications, preprint servers, changelogs, blogs, news sites
- wants to watch a topic over time and detect shifts, retractions, or reversals
- asks to "track", "monitor", "watch", "follow", "ingest stream"
- needs to correlate live signals with prior knowledge or claims

## Design

```
Sources → Fetcher → Normalizer → Classifier → Evidence Updater → Wiki → Alert
```

## Source Types

| Source type | Examples | Fetcher strategy |
|---|---|---|
| RSS/Atom feeds | Substack, GitHub releases, arXiv category | `blogwatcher-cli` / curl |
| Blogs/news | Company blogs, lab blogs | `web_extract` + changelog diff |
| Preprint servers | arXiv, bioRxiv, SSRN | `arxiv` skill + RSS |
| Changelogs | npm, PyPI, GitHub Releases | GitHub API + blogwatcher |
| Social/blog signals | Research Twitter/X, mastodon | Periodic web_search + snapshot |

## Upgraded Monitoring Protocol

### Step 1: Register Feeds

Persist feed metadata locally (add to project or wiki config):

```yaml
watchlist:
  - name: "GRPO papers"
    kind: arxiv-category
    source: "cat:cs.LG+OR+cat:cs.AI"
    schedule: daily
    sink: llm-wiki
    conflict_of_interest_notes: ...
  - name: "OpenAI blog"
    kind: rss
    url: "https://openai.com/blog/rss.xml"
    schedule: hourly
    sink: evidence-table
  - name: "React releases"
    kind: github-releases
    repo: "facebook/react"
    schedule: on-event
    sink: changelog-diff
```

### Step 2: Fetch + Normalize

Normalize everything to canonical evidence record:

```yaml
evidence_item:
  id: BLW-YYYYMMDD-HHMMSS-<slug>
  captured_at: ISO8601
  source_name: ...
  source_url: ...
  source_type: rss | atom | html | api | pdf
  title: ...
  published: ISO8601
  author: ...
  summary: ...
  raw_excerpt: "..."       # verbatim ≤200 words
  topics: [topic, ...]     # matched to wiki tags
  entities: [entity, ...]  # matched to wiki entities
  signal_type:
    new_evidence: introduces new supporting or disconfirming evidence
    update: modifies prior claim strength
    correction: retracts or amends prior content
    announcement: product/policy/paper announcement
    : trend_shift: multiple-source pattern change
    signal_noise: likely noise, low trust
  priority: critical | high | medium | low
  confidence: 🟢🟡🔴⚪🔄
```

### Step 3: Drift + Contradiction Detection

Cross-reference new evidence against `llm-wiki`:

1. Load INDEX.md + meta/contradiction-map.md
2. For each new item with topics/entities, search compiled pages
3. If new evidence **supports** existing high-confidence claim → strengthen, log
4. If new evidence **contradicts** existing claim → add to contradiction map, downgrade confidence, notify user
5. If new evidence introduces **new entity** → create page if 2+ sources seen
6. If new source is higher quality than existing source → promote source, lower-confidence claim

### Step 4: Trend Analysis

When user asks for trends or summaries over a watched window:

1. Load all evidence items from window [T_start, T_end]
2. Cluster by topic/entity
3. Compute:
   - Volume trajectory: N posts/feeds per time bucket
   - Sentiment or framing shifts (qualitative — do not fake quantitative sentiment)
   - First-appearance dates for entities/concepts
   - Reversal points: where dominant narrative flipped
   - Citation/mention chains across sources
4. Output trend brief with explicit confidence per observation

### Step 5: Alerting

Define alert rules in `llm-wiki/SCHEMA.md` or local config:

```yaml
alerts:
  - trigger: contradiction_with_high_confidence_page
    action: notify_user
    priority: critical
  - trigger: source_retraction_detected
    action: notify_user + log + flag_wiki_page
    priority: critical
  - trigger: new_primary_source_for_gap
    action: auto_ingest_with_review
    priority: high
  - trigger: entity_first_seen
    action: create_stub_page
    priority: medium
  - trigger: weekly_summary
    action: deliver_weekly_digest
    priority: low
```

## Integration Contracts

### With deep-reasoning
- Blogwatcher produces evidence items
- deep-reasoning consumes them as input for multi-perspective synthesis
- Blogwatcher **never** does reasoning itself; it only surfaces and normalizes

### With llm-wiki
- Blogwatcher ingests new sources via wiki's ingest protocol
- Blogwatcher logs all captures to `CHANGELOG.md` + `MANIFEST.jsonl`
- Blogwatcher flags contradictions and staleness for lint

### With arxiv
- Blogwatcher uses arxiv RSS/search for preprint monitoring
- New arXiv papers matching watchlist topics trigger ingestion

## Upgrade: Source Quality Scoring

Every source is scored on ingestion:

| Score | Criteria | Weight |
|---|---|---|
| 5 | Peer-reviewed, pre-registered, replicable | High |
| 4 | Reputable organization, transparent methodology | High |
| 3 | Trade publication, expert blog, reputable journalist | Medium |
| 2 | Commentary, opinion, aggregator | Low |
| 1 | Social media, anonymous, marketing | Lowest |

Down-weight when:
- Source has known conflicts of interest
- Source has reversed position in past without acknowledgment
- Source is aggregator of lower-quality sources

## Upgrade: Bias & Noise Filters

| Filter | Rule |
|---|---|
| Duplicate suppression | If same URL/slug seen within 24h, dedupe |
| Syndication filter | Ignore boilerplate syndicators for low-value sources |
| Churn filter | Ignore sources that change content >3x/day without reason |
| Engagement bait filter | Down-weight titles with "shocking", "unbelievable", ALL CAPS |
| Paywall note | Flag paywalled sources; do not treat absence of evidence as evidence |
| Language filter | Note when source language differs from user preference |

## Upgrade: Output Formats

### Digest format
```markdown
# Watch Digest: [watchlist name]
Period: [T_start] to [T_end]
Sources hit: N | New items: N | Contradictions: N | Critical alerts: M

## Top signals
1. [entity/topic] — [direction] — [confidence] — [source]
2. ...

## Contradictions
- [claim] was previously [A], now [B] in [source] — confidence updated from 🟢 to 🟡

## Trend shifts
- [Topic] volume: [direction]
- First mention of [entity]: [date]
- Consensus shift: [old view] → [new view] starting [date range]

## Noise/low-trust
- [Items filtered or down-weighted and why]
```

## Upgrade: Continuous Intelligence Rules

1. **Always attach timestamp and source freshness**
2. **Always record the original exact phrasing** — paraphrase ruins auditability
3. **Do not wait for perfect coverage** — missing sources noted explicitly
4. **Do not re-infer conclusions** — report new evidence, let reasoning layer decide
5. **Surface null results** — "no new papers this week" is a valid digest item
6. **Preserve source intent** — do not lift quotes out of context

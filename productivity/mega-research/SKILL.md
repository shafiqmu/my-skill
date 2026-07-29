---
name: mega-research
description: >
  Multi-source parallel research framework — search, extract, inspect, delegate, and
  synthesize. Upgraded with evidence table contracts, source reliability scoring,
  cross-verification protocol, contradiction mapping, confidence calibration, and
  knowledge-base integration via llm-wiki.
category: research
tags:
  - research
  - synthesis
  - parallel
  - web
  - multi-source
  - literature
  - evidence
  - knowledge
tools:
  - web_search
  - web_extract
  - terminal
  - execute_code
  - read_file
  - write_file
  - deep-reasoning
  - llm-wiki
  - arxiv
  - openscience
  - blogwatcher
  - polymarket
  - plan
  - delegation
  - mega-research
  - critical-thinking
  - requesting-code-review
  - ocr-and-documents
---

# Mega-Research — Upgraded Multi-Source Evidence Synthesis Protocol

Skill ini adalah **framework penelitian paralel** untuk risiko tinggi:
- Multi-source parallel ingestion
- Evidence table contracts
- Reliability scoring per source
- Cross-verification protocol
- Contradiction mapping
- Confidence calibration
- Integration dengan llm-wiki untuk knowledge compounding

## When This Skill Activates

Trigger on:
- "riset", "research", "survey topik X", "bandingkan A vs B"
- "sumber apa saja?", "apa pendapat terbaru?", "evidence untuk X?"
- "literatur review", "state of the art", "apa yang sebenarnya terjadi?"
- Multi-entity comparison requiring combined evidence
- Any task where multiple sources + comparative judgment are needed

## Upgrade: Research Protocol

### Phase 1 — Research Brief

```yaml
research_brief:
  topic: ...
  research_type:
    exploratory | comparative | causal | predictive | systemic_review
  entities:
    - id: A
      label: ...
      type: person | org | event | concept | claim
    - id: B
      ...
  time_range: ...
  required_sources: [prioritized list]
  forbidden_sources: [...]
  output_format:
    - executive_summary
    - evidence_table
    - comparison_matrix
    - confidence_regions
    - falsifier
```

### Phase 2 — Parallel Source Ingestion

Use parallel web_search + web_extract + delegation:

```yaml
ingestion_plan:
  - source: web_search
    query: ...
    expected_output: [titles, urls, snippets]
    limit: N
  - source: web_extract
    urls: [...]
    expected_output: [content, metadata]
  - source: arxiv
    query: ...
    expected_output: [papers, abstracts, citations]
  - source: blogwatcher
    feeds: [...]
    expected_output: [recent_posts, changelogs]
  - source: delegation
    task: ...
    child_agent_focus: ...
```

Rules:
- Design sources so they **independently corroborate** each other
- Prefer primary sources over secondary
- Treat single-source claims as provisional until corroborated

### Phase 3 — Evidence Table Contract

Every claim extracted must populate:

```yaml
evidence_table:
  claim_id: MEGA-C001
  entity: [A|B|neutral]
  claim: "X"
  evidence:
    - source_id: SRC-001
      type: primary | secondary | expert | data | observation
      reliability: A | B | C | D | E
      quote: "..."
      location: [url | page | timestamp]
      date: ...
      confidence: 🟢🟡🔴⚪🔄
      notes: ...
    - source_id: SRC-002
      type: ...
      reliability: ...
      quote: "..."
      location: ...
      date: ...
      confidence: ...
      notes: ...
  verdict: supported | contradicted | disputed | unverified
  confidence: 🟢🟡🔴⚪🔄
  open_questions:
    - ...
```

### Phase 4 — Reliability Scoring

| Class | Criteria | Weight |
|---|---|---|
| A | Reproducible experiment, official data, expert peer-reviewed | High |
| B | Strong observational study, reputable institutional report | Medium-high |
| C | Single primary source, single reputable secondary | Medium |
| D | Anecdotal, single case, weakly correlated | Low |
| E | Unverified, anonymous, propaganda, single biased source | Reject |

Reject E-class unless user explicitly asks for it or it serves as counterexample.

### Phase 5 — Contradiction Mapping

```yaml
contradictions:
  - MEGA-C001 vs MEGA-C002
    claim_1: "..."
    claim_2: "..."
    parties: [SRC-A, SRC-B]
    severity: major | moderate | minor
    resolution: [favor_c001_with_updated_confidence | mark_disputed |
                 require_additional_research | synthesize_both]
```

### Phase 6 — Synthesis Protocol

Synthesis order:
1. Start from **most reliable evidence**
2. Aggregate support across sources
3. Calibrate confidence by source reliability
4. Stress-test via adversarial critique
5. Flag falsifier statements
6. Write compact executive summary

### Phase 7 — Falsifier Statement

Every synthesis must include:

```yaml
falsifier: >
  This synthesis holds unless [specific, testable condition falsifies it].
  If [event/data] becomes available, confidence should be re-evaluated to ...
```

## Upgrade: Confidence Framework

| Confidence | Definition |
|---|---|
| 🟢 | Multiple A/B sources, corroborated, no material contradictions |
| 🟡 | Mixed sources (B/C), or single A-source, or minor contradictions |
| 🔴 | Single C/D source, or serious contradictions, or suspect methodology |
| ⚪ | Found insufficient reliable evidence; hypothesis only |
| 🔄 | Regular update cycle: weekly/monthly/on-news |

## Upgrade: Output Format

FINAL OUTPUT must include:

```markdown
## Executive Summary
[3-4 sentences max; what is known, what is uncertain, what is next]

## Evidence Table
| Claim ID | Entity | Claim | Verdict | Confidence |
|---|---|---|---|---|

## Reliability Register
| Source ID | Type | Reliability Class | Date Used |
|---|---|---|---|

## Contradiction Register
| Claim 1 | Claim 2 | Severity | Resolution |
|---|---|---|---|

## Falsifier Statement
...

## Suggested Next Actions
1. ...
```

## Upgrade: Integration

- **llm-wiki**: research artifacts go into wiki as compiled entries
- **arxiv**: academic papers as primary sources
- **blogwatcher**: live/feed sources for temporal tracking
- **deep-reasoning**: adversarial stress test + assumption audit
- **polymarket**: probability calibration when relevant
- **web-search-bundle/web_extract**: primary ingestion tools

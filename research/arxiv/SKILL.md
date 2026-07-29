---
name: arxiv
description: >
  Upgraded academic research gateway: multi-API research workflow integrating
  arXiv, Semantic Scholar, OpenAlex, CrossRef, Europe PMC, and local PDF parsing.
  Adds citation network mapping, paper genealogy, reproducibility checks,
  retraction monitoring, and research-synthesis helpers.
  Triggers for academic paper search, citation analysis, literature review,
  research gaps, and paper ingestion.
triggers:
  - "cari paper"
  - "literatur"
  - "studi terdahulu"
  - "survey paper"
  - "meta analisis"
  - "sintesis penelitian"
  - "citation analysis"
  - "related work"
  - "arxiv"
  - "paper"
  - "jurnal"
category: research
tools:
  - terminal
  - execute_code
  - web_search
  - web_extract
  - read_file
  - search_files
  - deep-reasoning
  - llm-wiki
  - ocr-and-documents
  - blogwatcher
---

# arXiv — Upgraded Research Gateway

Skill ini diupgrade menjadi **saluran penelitian akademik utuh**, bukan cuma
pencari paper. Integrasi API akademik, citation network, paper genealogy,
retraction monitoring, dan sintesis literature review.

Perubahan utama:
- Research search engine chain: arXiv + Semantic Scholar + OpenAlex + CrossRef
- Citation network mapping + paper genealogy
- Paper quality + reproducibility scoring
- Retraction/withdrawal monitoring
- Literature review automation
- Integration dengan deep-reasoning untuk evidence extraction
- Integration dengan llm-wiki untuk knowledge compounding
- PDF extraction pipeline

## Research Search Chain (Recommended Order)

### 1. Discovery: arXiv + Semantic Scholar

```bash
# Step 1: Discover via arXiv (breadth)
SEARCH_QUERY="GRPO reinforcement learning"
curl -s "https://export.arxiv.org/api/query?search_query=all:$(echo $SEARCH_QUERY | tr ' ' '+')&max_results=20&sortBy=submittedDate&sortOrder=descending" \
  | python3 -c " ... parse XML ... "

# Step 2: Impact check via Semantic Scholar (depth)
# For top 5 results, fetch:
curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:<ID>?fields=title,authors,year,citationCount,influentialCitationCount,publicationVenue,fieldsOfStudy,abstract" | python3 -m json.tool

# Step 3: Citation forensics
curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:<ID>/citations?fields=title,authors,year,citationCount&limit=20" | python3 -m json.tool
curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:<ID>/references?fields=title,authors,year,citationCount&limit=20" | python3 -m json.tool
```

### 2. Breadth Expansion: OpenAlex + CrossRef

```bash
# OpenAlex — broader coverage, includes preprints + books
curl -s "https://api.openalex.org/works?search=<QUERY>&per-page=50&filter=from_publication_date:2024-01-01" | python3 -m json.tool

# CrossRef — DOI-resolution + metadata + funding info
curl -s "https://api.crossref.org/works?query=<QUERY>&rows=20&select=DOI,title,author,issued,type,is-referenced-by-count,funder" | python3 -m json.tool

# Europe PMC — biomedical + life sciences focus
curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/SEARCH?query=<QUERY>&resulttype=core&format=json&pageSize=25" | python3 -m json.tool

# PubMed Central — full-text open access biomedical
curl -s "https://www.ncbi.nlm.nih.gov/pmc/?term=<QUERY>&format=json" | python3 -m json.tool
```

### 3. Author & Institution Tracking

```bash
# Semantic Scholar author profile
curl -s "https://api.semanticscholar.org/graph/v1/author/search?query=<NAME>&fields=name,hIndex,citationCount,paperCount,affiliations" | python3 -m json.tool

# OpenAlex author works
curl -s "https://api.openalex.org/authors?search=<NAME>&per-page=10" | python3 -m json.tool

# Get all papers by author ID in Semantic Scholar
curl -s "https://api.semanticscholar.org/graph/v1/author/<AUTHOR_ID>/papers?fields=title,year,citationCount,venue&limit=50" | python3 -m json.tool
```

### 4. Citation Network Mapping

Generate citation graphs for key papers:

```python
import requests, json

def get_citation_tree(paper_id, depth=2, direction="both"):
    """
    direction: 'citations' = who cited this
                'references' = what this cites
                'both' = bidirectional
    Returns nested dict for network visualization.
    """
    base = "https://api.semanticscholar.org/graph/v1/paper"
    paper = requests.get(f"{base}/{paper_id}?fields=title,year,citationCount").json()

    tree = {
        "id": paper_id,
        "title": paper.get("title"),
        "year": paper.get("year"),
        "citationCount": paper.get("citationCount"),
        "children": []
    }

    if depth > 0:
        for endpoint in (["citations", "references"] if direction == "both" else [direction]):
            resp = requests.get(f"{base}/{paper_id}/{endpoint}?fields=title,year,citationCount,externalIds&limit=20",
                                headers={"x-api-key": "YOUR_KEY"} if API_KEY else {})
            for p in resp.json().get("data", []):
                child = {
                    "id": p.get("paperId"),
                    "arxiv_id": p.get("externalIds", {}).get("ArXiv"),
                    "title": p.get("title"),
                    "year": p.get("year"),
                    "citationCount": p.get("citationCount"),
                    "relation": endpoint
                }
                if depth > 1:
                    child["children"] = get_citation_tree(p["paperId"], depth-1, direction)
                tree["children"].append(child)
    return tree
```

### 5. Paper Quality + Reproducibility Scoring

For each paper, compute:

```python
paper_quality = {
    "peer_reviewed": bool,           # conference/journal/arXiv preprint
    "has_code": bool,                # GitHub linked
    "has_data": bool,                # data availability declared
    "pre_registered": bool,          # OSF, aspredicted, etc.
    "sample_size": int or None,
    "citation_count": int,
    "influential_citations": int,
    "retraction_status": "clean" | "corrected" | "retracted",
    "funding_sources": [],
    "author_affiliations": [],
    "conflict_of_interest": str or None,
    "replication_attempts": [],
    "quality_score": 1-5             # composite
}
```

Sources for replication checks:
- Semantic Scholar citation context
- Google Scholar search for "replication", "failed to reproduce"
- Open Science Framework
- pubpeer.com for post-publication review

### 6. Retraction/Withdrawal Monitoring

```bash
# Crossref retraction notice
curl -s "https://api.crossref.org/works?query.title=<TITLE>&filter=type:retraction" | python3 -m json.tool

# Europe PMC retraction filter
curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/SEARCH?query=HAS_SUPPLEMENT:retraction+<DOI>&resulttype=core" | python3 -m json.tool

# Check arXiv withdrawal in summary field
# "withdrawn" or "retracted" strings indicate this
```

## Research Synthesis Protocol

When asked to synthesize N papers:

### Step 1: Paper Registry

```
| ID | Title | Authors | Year | Venue | Citations | Retracted? | Reproducible? | Quality |
|---|---|---|---|---|---|---|---|---|
| P-001 | ... | ... | 2024 | NeurIPS | 42 | No | Partial | 4/5 |
| P-002 | ... | ... | 2023 | arXiv | 8 | No | Unknown | 3/5 |
```

### Step 2: Claim Extraction

For each paper, extract:
- **Claim C-XXX**: [verbatim claim]
- **Evidence type**: experiment | theory | simulation | survey | meta-analysis
- **Sample/Population**: N, demographics, setting
- **Effect size**: quantitative if available
- **Limitations stated by authors**: verbatim quotes
- **Conflicts**: funding, author COI

### Step 3: Cross-Paper Comparison Matrix

| Claim | P-001 | P-002 | P-003 | P-004 | Agreement? | Notes |
|---|---|---|---|---|---|---|
| X improves Y | supports | supports | mixed | null | 2/4 support | Geographic bias: all US/Europe |
| Z causes W | contradicts | null | supports | — | conflict | Different methodology |

### Step 4: Research Gap Identification

Generate gap report:
- **Unexplored questions**: explicitly not addressed in any paper
- **Understudied populations**: geographic, demographic, temporal gaps
- **Methodological gaps**: all papers use same method/measure
- **Replication failures**: papers cited as "building on" un-replicated work
- **Temporal gaps**: no recent update on older findings

## Literature Review Automation

### Review Protocol

```python
def literature_review(topic, max_papers=30, recency_bias="balanced"):
    """
    balanced: weight recent + classic equally
    recent: prefer last 2 years
    classic: prefer highly cited regardless of year
    """
    # 1. Search topics across APIs
    # 2. Deduplicate by title/DOI/arXiv ID
    # 3. Score by quality + relevance
    # 4. Cluster by subtopic
    # 5. Return structured review with citation chains
```

Output structure:
```markdown
# Literature Review: [Topic]

## Summary Stats
- Papers reviewed: N
- Date range: YYYY-YYYY
- Quality distribution: ...
- Citation range: X - Y
- Retractions in set: N

## Thematic Clusters
### Cluster A: [Theme]
Papers: P-001, P-005, P-012
Consensus: ...
Disagreements: ...
Gaps: ...

## Canonical Papers
[highest quality + highest impact, max 5]

## Emerging Directions
[recent preprints and workshop papers worth watching]

## Methodological Landscape
[what methods dominate, what's missing]

## Confidence Summary
🟢 High-confidence claims (3+ sources)
🟡 Medium-confidence claims (1-2 sources)
🔴 Controversial claims (conflicting sources)
⚪ Unknown (no direct evidence)
```

## PDF Processing Pipeline

For full-text analysis, use the upgraded PDF pipeline:

### Step 1: Download
```bash
curl -L "https://arxiv.org/pdf/<ID>" -o paper.pdf
```

### Step 2: Extract
Use `ocr-and-documents` skill:
- `pymupdf` for text extraction
- `marker-pdf` for complex layouts

### Step 3: Annotate
```python
# Add provenance to extracted text
provenance_header = f"Extracted from arxiv {arxiv_id} on {date}\n"
```

### Step 4: Chunk
Split into sections for `llm-wiki` ingestion.

## Integration dengan Deep Reasoning

Jangan mencari paper untuk mencari paper. Setiap paper retrieval
harus diikuti evidence extraction lewat deep-reasoning protocol:

1. **Retrieve**: arxiv + Semantic Scholar
2. **Extract**: deep-reasoning Phase 3 evidence table per paper
3. **Synthesize**: deep-reasoning Phase 6 — combined evidence
4. **Compile**: upload finding ke llm-wiki compiled/
5. **Verify**: re-check citation chains + retraction status quarterly

## Upgrade: Retraction Watch

Schedule monthly checks:

```bash
# Semacol via Crossref
curl -s "https://api.crossref.org/works?filter=type:retraction&rows=50&sort=issued&order=desc" | python3 -m json.tool

# Europe PMC retractions
curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/SEARCH?query=HAS_SUPPLEMENT:retraction&resulttype=core&pageSize=50&sort=issued:desc" | python3 -m json.tool
```

Log matches to `meta/retraction-watch.md` in wiki.

## Rate Limits (Respect Them)

| API | Rate | Auth |
|---|---|---|
| arXiv | ~1 req / 3s | None |
| Semantic Scholar | 1 req/s (100/s with key) | Optional key recommended |
| OpenAlex | polite pool: 1 req/s with mailto | Recommended |
| CrossRef | 50 req/s | Polite: email in User-Agent |
| Europe PMC | 4 req/s | Optional apiKey |

## API Keys Configuration

Recommended but not mandatory:
```bash
# In Hermes .env or shell rc
SEMANTIC_SCHOLAR_API_KEY=...
CROSSREF_MAILTO=...
EUROPEMC_API_KEY=...
OPENALEX_MAILTO=...
```

## Upgrade: Paper Ingestion Checklist

Before ingesting a paper into wiki:

- [ ] Checked retraction status
- [ ] Checked latest version on arXiv
- [ ] Extracted funded-by + author COI
- [ ] Identified replication status
- [ ] Computed quality score
- [ ] Linked to at least 2 existing wiki pages
- [ ] Added provenance markers
- [ ] Logged to CHANGELOG.md + MANIFEST.jsonl

## With This Upgrade

arxiv becomes a **research-grade academic gateway** with:
- multi-source search
- citation intelligence
- quality scoring
- reproducibility tracking
- retraction monitoring
- literature synthesis
- compounding via llm-wiki

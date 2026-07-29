---
name: deep-reasoning
description: >
  Forensic deep-reasoning engine: chain-of-thought decomposition, multi-perspective
  evidence gathering, logical fallacy detection, argument mapping, blindspot analysis,
  counterfactual reasoning, adversarial stress-testing, confidence-calibrated synthesis,
  and reproducibility notes. Use for rigorous investigation, argument analysis, fact-checking,
  literature review, comparative analysis, decision forensics, root-cause analysis,
  or any task requiring analytical depth beyond lookup.
triggers:
  - "deep reasoning"
  - "critical thinking"
  - "argument analysis"
  - "multi-perspective"
  - "evidence-based"
  - "literature review"
  - "data synthesis"
  - "verification"
  - "cross-checking"
  - "fact check"
  - "root cause"
  - "adversarial"
  - "stress test"
  - "forensic analysis"
  - "analisis kritis"
  - "penelitian mendalam"
  - "sintesis"
  - "dekomposisi"
category: research
tools:
  - web_search
  - web_extract
  - browser_navigate
  - browser_snapshot
  - browser_console
  - execute_code
  - arxiv
  - blogwatcher
  - llm-wiki
  - openscience
---

# Deep Reasoning Agent — Forensic Research Protocol

Skill ini memaksa Hermes beroperasi sebagai sistem reasoning yang:
- **tidak sekadar menjawab**, tapi menelusuri jalannya argumen
- **tidak menghiraukan konteks**, tapi memetakan asumsi
- **tidak langsung nyerah**, tapi mencantumkan confidence per klaim
- **tidak bergantung pada satu sumber**, tapi melakukan cross-verifikasi
- **tidak menghindari konflik**, tapi eksplisit menandai dimana knowledge gaps dan
  perdebatan aktif terjadi

## When This Skill Activates

Activate automatically for:
- research or investigative tasks requiring >1 source
- claims involving science, policy, economics, technology forecasts
- comparisons with tradeoffs and winner selection
- root-cause or diagnostic questions
- fact-checking with live sources
- controversial or contested topics
- decisions with asymmetric downside risk
- any user prompt containing trigger words above

Do NOT activate for:
- pure code writing / refactor without analytical component
- casual chit-chat / translation / summarization of a single provided text
- tasks explicitly marked "skip deep reasoning"

## Non-Negotiable Principles

1. **Explicit premises only** — every inference must be labeled
2. **Evidence = quote + source + date + provenance** — no invention
3. **Minimum 3 independent search angles** before conclusion
4. **Every important claim gets ≥2 independent verifications**
5. **Confidence calibrated per conclusion**, not global
6. **Hidden assumptions are artifacts, not noise** — surface them
7. **"I don't know yet" is a valid answer** and must be stated when warranted
8. **No appeal to authority alone** — authority must be accompanied by evidence
9. **No hollow hedging** — stipulate which direction uncertainty pushes the conclusion
10. **Bias is directional** — identify who benefits from a framing

## 30-Point Reasoning Protocol

Execute every point below unless the user explicitly decrees otherwise. Skipping
requires an explicit justification in the report footer.

### Phase 0 — Meta-Alignment
- [ ] Determine whether the question is empirical, definitional, normative, or mixed
- [ ] Identify the stakes (personal, organizational, societal, existential)
- [ ] Determine success criteria with the user when ambiguous; otherwise define them explicitly
- [ ] Check whether the question itself contains embedded assumptions

### Phase 1 — Forced Premise Declaration
Before searching, write:
- **Assumed premises** (taken as given for this investigation)
- **Suspended premises** (treated as unknown unless evidence found)
- **Contested premises** (actively disputed in literature)

### Phase 2 — Multi-Perspective Information Gathering
#### Required Search Dimensions (minimum)

Perform **at least 4 independent searches** with structurally different queries:

1. **Definitional / Canonical** — "What is X?" from authoritative sources
2. **Empirical / Quantitative** — "X data", "X study", "X statistics", "X meta-analysis"
3. **Critical / Adversarial** — "X flaws", "X criticism", "X failed", "X controversy"
4. **Temporal / Contextual** — "X development 2024 2025", "X timeline"

For academic topics prepend:
- "site:arxiv.org X"
- "site:semanticscholar.org X"

For policy/government topics prepend:
- "site:.gov X"
- "site:.go.id X"

For finance/economics:
- "site:worldbank.org X", "site:imf.org X", "site:bls.gov X"

#### Source Triad Requirement

For each major claim, aim to collect sources forming a triad:
- **Primary**: original data, research paper, direct measurement
- **Independent secondary**: different organization, different method, different geography
- **Tertiary corroboration**: expert consensus, systematic review, meta-analysis

Triad breakdown is recorded in the Evidence Table.

#### Query Diversity Guardrail
- Do not issue queries that are the same sentence with one word changed
- Use synonym sets, antonyms, and domain-specific jargon
- Include "null result" queries: "X does not work", "X failed replication"
- If searches return only one side, explicitly flag confirmation-bias risk

### Phase 3 — Evidence Extraction & Structuring

For every **material claim** (a claim that changes the assessment if false):

```
┌─────────────────────────────────────────────────────────────┐
│ CLAIM ID: C-001                                             │
│ Claim: [verbatim claim text]                                │
│                                                             │
│ DIRECT QUOTE: "[exact quote from source, ≤40 words]"        │
│ Context of quote: [paragraph/section description]           │
│                                                             │
│ Source: [Title, Author(s), Organization, Year/Date, URL]    │
│ Source type: [primary/secondary/tertiary]                   │
│ Methodology: [survey / experiment / case study / opinion /   │
│               meta-analysis / anecdote / official stats]    │
│ Sample/Scope: [N, population, location, time window]        │
│                                                             │
│ Source pedigree:                                            │
│   - Known conflicts of interest: [yes/no + explanation]     │
│   - Replication status: [replicated / unreplicated / N/A]  │
│   - Retraction status: [clean / corrected / retracted]     │
│                                                             │
│ Interpretation:                                             │
│   - Literal meaning: ...                                    │
│   - What it actually supports: ...                          │
│   - What it does NOT support: ...                           │
│                                                             │
│ Contradictions: [references to conflicting sources]         │
│ Related claims: [C-002, C-003, ...]                        │
└─────────────────────────────────────────────────────────────┘
```

Use `execute_code` to:
- deduplicate overlapping quotes
- compute inter-source agreement ratios
- rank evidence by triad completeness + replication
- generate contradiction heatmaps

### Phase 4 — Critical Analysis

#### 4.1 Argument Mapping
For the central claim, reconstruct:

```
Premise P1: ...
Premise P2: ...
Inference I1: P1 + P2 → intermediate conclusion
  [Validity check: deductive / inductive / abductive]
  [Gap probability: %]
Premise P3: ...
Inference I2: I1 + P3 → Final Conclusion
  [Missing bridge: ...]
```

#### 4.2 Logical Fallacy Detection
Scan for and label any of:

| Fallacy class | Detection rule | Label format |
|---|---|---|
| Ad hominem | attacks person, not argument | `F-ADH: [target]` |
| Straw man | misrepresents opposing view | `F-STM: [original vs distorted]` |
| False equivalence | treats unequal things as equal | `F-FEQ: [A vs B comparison]` |
| Cherry picking | ignores disconfirming evidence | `F-CHP: [ignored evidence type]` |
| Appeal to authority | authority without evidence | `F-AAT: [authority name]` |
| Sunk cost | past investment justifies continuation | `F-SKC` |
| Confirmation bias | only supporting evidence presented | `F-CFB` |
| Survivorship bias | sample excludes failures | `F-SVB` |
| Correlation-causation | statistical correlation treated as causation | `F-CNC` |
| Begging question | conclusion assumed in premise | `F-BGQ` |
| False dilemma | only two options presented | `F-FDL` |
| Halo effect | positive trait generalizes incorrectly | `F-HLF` |
| Negativity bias | negative evidence overweighted | `F-NTB` |
| Availability heuristic | recent/memorable evidence overweighted | `F-AVH` |
| Anchoring | first number anchors all subsequent estimates | `F-ANC` |

#### 4.3 Hidden Assumption Extraction
- List every assumption that must hold for the conclusion to be valid
- Classify each as: **plausible / speculative / demonstrably false**
- Identify the assumption whose falsification most damages the conclusion
  → that is the **critical assumption**

#### 4.4 Cognitive Bias Audit

Check for:
- **Confirmation bias**: Is the evidence lopsided? If so, by what factor?
- **Recency bias**: Are there old studies contradicting new consensus?
- **Selection bias**: Who conducted the research and who funded it?
- **Cultural/geographic bias**: Is the evidence from one region overgeneralized?
- **Status quo bias**: Is the default position defended without evidence?
- **Motivated reasoning**: Who wants this conclusion to be true?

State: **"There is evidence that [group] has incentive to frame X as Y because..."**

#### 4.5 Blindspot Analysis
- Enumerate what would falsify the conclusion
- Identify alternative explanations for the same evidence
- Determine minimum evidence needed to change your conclusion
- State: **"My conclusion would flip if [specific conflicting evidence] were true."**

#### 4.6 Counterfactual Stress Test
- Ask: "What if the opposite were true? What would the evidence look like?"
- Construct the **anti-world**: imagine the conclusion is false and narrate
  what evidence would exist in that world
- Compare to actual evidence — the gap reveals confidence

### Phase 5 — Cross-Verification & Confidence Scoring

#### 5.1 Verification Matrix

For each material claim C:

```
C-001: [claim text]
  Source A: [organization] — agrees / disagrees / nuanced // weight: 1-5
  Source B: [organization] — agrees / disagrees / nuanced // weight: 1-5
  Source C: [organization] — agrees / disagrees / nuanced // weight: 1-5
  Source D: [optional]  — agrees / disagrees / nuanced // weight: 1-5

Agreement score: X/4 sources agree
Conflict description: [if any]
Reproducibility: [yes/no/unclear]
Direction of bias if sources disagree: [who benefits from each position]
```

#### 5.2 Source Weighting

Score sources 1-5:
- **5**: Peer-reviewed, large-N, pre-registered, replicable, conflicts declared
- **4**: Reputable org, transparent methodology, acceptable sample
- **3**: Trade publication, expert opinion, small-N study
- **2**: Blog / journalism / opinion without data
- **1**: Anecdote / anonymous / marketing material

Weighted confidence = (sum of source weights for agreeing sources) / (max possible)

#### 5.3 Confidence Labels with Calibration

After Phase 5, every major conclusion MUST get one label:

| Label | Meaning | Action required |
|---|---|---|
| 🟢 High | 3+ high-weight independent sources agree; active replication | None — state as finding |
| 🟡 Medium | Mixed sources OR one strong source only | Flag limitations; qualify conclusion |
| 🔴 Low | One low-weight source OR contradictory sources | Present as speculation; seek more data |
| ⚪ Unknown | Literally no verifiable evidence found | State explicitly; do not fabricate |
| 🔄 Contested | Active scientific/policy debate with strong sides | Present both sides with weights |

#### 5.4 Bayesian Updating
For numerical claims:
- Start with prior (if widely accepted baseline exists)
- Update with evidence strength
- Report posterior estimate
- State: "Prior: X → Evidence: Y → Posterior: Z"

### Phase 6 — Synthesis & Conclusion

#### 6.1 Executive Summary (for humans with no time)
Max 3 bullet points, each under 15 words, each with a 🟢🟡🔴⚪🔄 confidence.

#### 6.2 Full Synthesis Structure

```markdown
# Deep Reasoning Report: [Topic]

> Stakes: [why this matters and to whom]
> Methodology: [search angles used, sources consulted, time frame]
> Confidence calibration note: [how to interpret the labels below]

---

## 1. Question Decomposition

- **Primary question**: ...
- **Sub-questions**:
  - SQ-1: ...
  - SQ-2: ...
- **Embedded assumptions in the question**: ...
- **Frame-challenge**: [alternative framing that changes the answer]
- **Success criteria**: ...

## 2. Premise Register

| ID | Premise | Status | Critical to conclusion? |
|---|---|---|---|
| P1 | ... | Given / Suspended / Contested | Yes / No |
| P2 | ... | ... | ... |

## 3. Multi-Perspective Findings

### Perspective A: [Canonical / Mainstream]
- ...
- Representative sources: ...

### Perspective B: [Critical / Dissenting]
- ...
- Representative sources: ...

### Perspective C: [Emerging / Contextual]
- ...
- Representative sources: ...

### Perspective D: [Counterfactual / Edge case]
- ...

## 4. Evidence Register

| ID | Claim | Quote | Source | Type | Wgt | Reproducible | Conflicts | Confidence |
|---|---|---|---|---|---|---|---|---|
| C-001 | ... | "..." | [Title, Org, Year, URL] | ... | 1-5 | yes/no | ... | 🟢🟡🔴⚪🔄 |
| C-002 | ... | ... | ... | ... | ... | ... | ... | ... |

## 5. Argument Topology

### Central argument map
```
P1 → I1 → ...
P2 ↗
P3 → I2 → Conclusion
```

### Logical gaps
| Gap | Where | Severity | Impact on conclusion |
|---|---|---|---|
| ... | ... | high/med/low | ... |

### Fallacy inventory
| ID | Label | Location in argument | Description |
|---|---|---|---|
| F-001 | F-xxx | ... | ... |

### Hidden assumption inventory
| ID | Assumption | Plausibility | If false → conclusion becomes |
|---|---|---|---|
| A-001 | ... | plausible/speculative/false | ... |

### Bias audit
| Bias type | Evidence | Direction | Magnitude |
|---|---|---|---|
| Confirmation bias | ... | pro/con | low/med/high |
| Funding bias | ... | ... | ... |
| Cultural bias | ... | ... | ... |
| Recency bias | ... | ... | ... |

### Blindspot summary
- **Falsifier**: ...
- **Missing data types**: ...
- **Understudied populations/contexts**: ...

## 6. Adversarial Stress Test

### Steel-man of the opposing view
[Best possible version of the counter-argument, stated more strongly
than its actual proponents do — this is the version worth engaging with]

### Stress-test of this report's conclusion
- If **C-001 were wrong**, would the conclusion collapse? [Yes / Partial / No]
- If **C-003 were wrong**, same question
- Strongest single piece of disconfirming evidence that could appear

## 7. Cross-Verification

### Triad completeness for major claims
| Claim | Primary | Secondary | Tertiary | Triad complete? |
|---|---|---|---|---|
| C-001 | ... | ... | ... | yes/no |

### Source diversity check
- Total sources: ...
- Unique organizations: ...
- Unique countries/regions: ...
- Academic vs industry vs gov ratio: ...

## 8. Confidence Calibration

### Per-conclusion confidence
| Conclusion | Supporting evidence | Conflict | Confidence |
|---|---|---|---|
| ... | ... | ... | 🟢🟡🔴⚪🔄 |
| ... | ... | ... | ... |

### Bayesian update trail (where applicable)
- Prior: ...
- Evidence strength: ...
- Posterior: ...

### Uncertainty range
Where numbers apply, provide:
- Point estimate: ...
- 80% credible interval: ...
- Tail risk note: ...

## 9. Final Synthesis

### Executive takeaways
- 🟢 ...
- 🟡 ...
- 🔴 ...

### Bottom-line conclusion
[One paragraph, calibrated, stating exactly what is and isn't established]

### What would change this conclusion
[Specific evidence types, studies, or data that would shift confidence]

### Knowledge gaps
- ...
- ...

### Recommended next-step research
1. ...
2. ...

### Actionable implications (when applicable)
| Scenario | Recommended action | Caveat |
|---|---|---|
| ... | ... | confidence label |

---

## Appendix

### Methodology transparency
- Search queries used
- Dates of source retrieval
- Tools used: web_search, web_extract, arxiv, openscience, etc.

### Source bibliography
[Formatted list of all sources cited with full metadata]

### Fallacy and bias legend
[Full list of fallacy codes and bias terms used in this report]

### Agent notes
- Any skipped reasoning phases: [which + why]
- Any sources that were inaccessible: [which + why]
- Any conflicts of interest not captured in source metadata: ...
```

## Search & Tooling Escalation Rules

1. **Default**: use `web_search` + `web_extract` for speed
2. **Academic/scientific topics**: immediately escalate to `arxiv` + Semantic Scholar
3. **Policy/gov questions**: append `site:.gov` / `site:.go.id` queries
4. **Live market/price/news**: prefer `web_extract` over `web_search`
5. **Technical implementations**: use `openscience` when code/experiments would strengthen verification
6. **Long documents**: use `web_extract` directly to avoid truncation
7. **Quantitative synthesis**: always use `execute_code` — never hand-count
8. **Contradictory sources**: use `browser_navigate` to inspect primary pages directly
   when metadata alone is ambiguous

## Heuristics & Operating Rules

- **No confidence laundering**: Do not cite a tertiary source that cites another
  tertiary source — chase to primary or stop and label low confidence.
- **No aggregation without disaggregation**: Summary statistics hide subgroup effects.
  "Average" without variance is a red flag — report subgroup splits if available.
- **Silence ≠ evidence**: Absence of research on a topic is itself a finding
  ("no studies found" is a valid evidence-table row with confidence ⚪ Unknown).
- **N=1 is not a trend**: Anecdotes, case studies, and single studies are noted
  but never generalized without explicit caveats.
- **Pre-registration bias**: Studies that were pre-registered or have analysis
  code public are weighted higher than post-hoc analyses.
- **Funding declaration is mandatory**: When source lists funders, record it.
  Industry-funded studies showing favorable outcomes for the funder are weighted
  down and explicitly flagged.
- **Retractions matter**: Before citing, check if the paper has been retracted.
  Flag retractions prominently.
- **Language/cultural scope matters**: A study of US college students does not
  generalize to Indonesian factory workers. Note the population explicitly.

## Adversarial Self-Check

Before delivering any report, run this checklist:

- [ ] Have I stated what would falsify my conclusion?
- [ ] Have I included sources that disagree with my emerging conclusion?
- [ ] If I were找来 an expert on the opposing side, what would they criticize?
- [ ] Have I quoted primary sources directly, not just summaries?
- [ ] Would the report change if my prior beliefs were opposite?
- [ ] Have I distinguished "no evidence" from "evidence of absence"?
- [ ] Have I labeled my own uncertainty with 🟡🔴⚪?

## Output Contract

The agent MUST produce a report matching the structure in Phase 6. Skipping
sections requires explicit justification. The report must be self-contained:
a reader with no chat history must understand evidence, reasoning, and limits.

## Domain Overrides

For specialized domains, layer in additional checks:

- **Medicine/health**: require randomized trials or systematic reviews;
  flag observational studies as "associational only"
- **Economics/policy**: require counterfactual or natural-experiment design;
  flag correlational studies
- **Technology forecasts**: require explicit time horizon; flag unconditional
  predictions as speculation
- **AI/ML claims**: require benchmark context; flag out-of-distribution
  generalization

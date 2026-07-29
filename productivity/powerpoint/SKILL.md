---
name: powerpoint
description: >
  Upgraded presentation engineering skill: forensic structure design, narrative arc
  construction, slide-by-slide evidence mapping, accessibility compliance, formatting
  preservation, provenance logging, and multi-format export awareness.
  Use when creating, reading, editing, or auditing .pptx decks, slides, notes, and templates.
category: research
tags:
  - presentation
  - slides
  - pptx
  - powerpoint
  - narrative
  - design
  - communication
  - accessibility
tools:
  - terminal
  - execute_code
  - read_file
  - write_file
  - web_search
  - web_extract
  - deep-reasoning
  - llm-wiki
  - notion
  - google-workspace
  - plan
---

# PowerPoint — Upgraded Presentation Engineering Protocol

Skill ini mengoperasikan presentasi bukan sebagai "susun slide", tapi sebagai
**rekayasa komunikasi terstruktur**:
- Narrative arc terukur per slide
- Evidence mapping
- Speaker notes sebagai konten utama, bukan metadata
- Accessibility compliance
- Provenance + audit trail untuk konten
- Format preservation antar platform

## When This Skill Activates

Use when user:
- creates, updates, audits, reads, or exports PPTX files
- asks for slides, deck, presentation, pitch
- needs to convert notes/outline into structured slides
- needs to review existing deck quality
- mentions "presentasi", "slide", "decks", "powerpoint", "pptx"

## Upgrade: Presentation Engineering Protocol

### Phase 1 — Audience & Strategy Alignment

Before touching a deck:

```yaml
presentation_brief:
  audience: ...
  decision_required: yes/no
  success_criteria:
    - ...
  time_limit_minutes: N
  slide_count_target: N
  tone: formal | business | academic | storytelling | technical
  constraint: [no animations, minimal text, data-heavy, printable]
  forbidden_patterns: [full sentences, wall-of-text, data dumps without insight]
```

Use `deep-reasoning`:
- What is the **single message** the audience must remember?
- What would make the audience **act** differently after this presentation?
- What is the **minimum viable slide set** that still persuades?

### Phase 2 — Narrative Arc Design

Every presentation has a mandatory narrative structure:

1. **Opening** (1-2 slides)
   - Problem statement or opportunity hook
   - Why this matters now
   - Preview of roadmap

2. **Context** (1-3 slides)
   - Background audience needs
   - Prior state or baseline
   - Framing without jargon

3. **Evidence** (N slides, typically 40-60% of deck)
   - One claim per slide
   - Evidence supporting claim: data, quote, demo, diagram
   - Source attribution on slide or in notes
   - Confidence per claim 🟢🟡🔴⚪🔄

4. **Synthesis** (1-2 slides)
   - What evidence means together
   - No new claims — only interpretation of prior slides
   - Counterarguments addressed

5. **Decision/Action** (1-2 slides)
   - Explicit ask or recommendation
   - Next steps with owner + timeline if available
   - Risk acknowledgment

6. **Appendix** (as needed)
   - Backup data, detailed methodology, references
   - Not shown unless requested

Rules:
- **One claim per slide**: a slide with 3 distinct claims becomes 3 slides
- **Claim → Evidence pairing**: no unsupported assertion slides
- **Notes are content**: speaker notes explain context, sources, delivery cues
- **Appendix is optional**: all critical content must fit in main deck

### Phase 3 — Slide Content Rules

| Element | Rule |
|---|---|
| Headline | Complete sentence stating the claim, not a vague title |
| Body | 1-3 bullets max; each bullet a supporting point |
| Data | One chart per slide; labeled axes, source credited |
| Quote | Short (<30 words), attributed, context explained in notes |
| Diagram | Labeled; described in notes for accessibility |
| Image | Relevant, captioned, permission confirmed |
| Source | On-slide or in notes; no floating uncredited numbers |

### Phase 4 — Speaker Notes Protocol

Speaker notes are not filler. They are:

```yaml
notes:
  slide_context: ...
  delivery_cues:
    - emphasis: "[pause]"
    - gesture: "[gesture to chart]"
    - interaction: "[ask audience: ...]"
  source_detail: "[Full citation; data source URL in notes if truncated on-slide]"
  counterargument_handling: "[If challenged, direct audience to Appendix slide X]"
  timing_hint: "..."
  accessibility:
    - alt_text_for_images: "..."
    - table_reading: "..."
```

Rules:
- Notes must be complete sentences the presenter can read verbatim
- Notes contain exact figures/quotations so presenter has no ambiguity
- Notes contain redirect to appendix if questioned

### Phase 5 — Evidence Table Per Deck

```yaml
deck_evidence:
  slide_num: 3
  claim: "Adoption grew 40% YoY"
  source: "Internal dashboard Q2 2026"
  confidence: 🟢
  verification: "checked against finance CSV 2026-07-08"
  caveat: "Q2 data may include trial users; final number after invoice audit"
```

Every quantitative claim in the deck must have an evidence-row.

### Phase 6 — Accessibility & Compliance

Mandatory checks:
- All images have alt text or are decorative
- Tables have headers + reading order
- Color contrast ≥4.5:1 for text
- No information conveyed by color alone
- Font size ≥ 18pt for body copy in standard 16:9
- Animations only used if they convey information, not decoration
- Presenter notes contain same content as slide for screen readers

### Phase 7 — Provenance & Audit

For each deck:
- List all data sources in notes or appendix
- Record date range of source data
- Flag interpolated, estimated, or modeled values explicitly
- Flag missing data intervals
- For reused templates: record original template name + modifications made

### Phase 8 — Export Awareness

| Format | Use | Caution |
|---|---|---|
| PPTX | Standard | Best fidelity with animations |
| PDF | Sharing/printing | Animations lost; verify pagination |
| Images | Social/embed | Text may become unreadable; ensure font embedding |
| HTML | Web | Limited support for advanced features |

Generate all exports from same source deck; do not mix edits across formats.

## Upgrade: Common Anti-Patterns To Block

| Anti-pattern | Detection | Correction |
|---|---|---|
| Wall of text | >50 words per slide | Strip to key claim + bullets |
| Data dump without insight | Chart without interpretation | Add insight sentence above chart |
| Orphaned slide | Slide not referenced in narrative | Remove or integrate |
| Vague title | "Results" / "Update" | Rewrite as claim sentence |
| Missing source | Figure with no origin | Add source or remove |
| Too many fonts/colors | >3 typefaces or colors per deck | Standardize via template |
| Appendix-only content | Critical claim moved to appendix | Promote to main deck |
| Unreadable text | < 18pt in 16:9 | Increase size |

## Upgrade: Integration

- **deep-reasoning**: Structure narrative, design evidence tables, detect weak claims
- **llm-wiki**: Record deck provenance and audience feedback for compounding
- **plan**: When deck is a milestone of larger project, align with project plan
- **google-workspace**: Embed Sheets charts; verify live-updating during presentation
- **figma / design tools**: [Optional; design-tool integration if available]

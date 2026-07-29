---
name: teams-meeting-pipeline
description: >
  Upgraded Teams meeting intelligence pipeline: structured meeting capture, transcript
  quality assessment, action item extraction with owner/deadline, decision tracking,
  sentiment drift analysis, cross-meeting synthesis, and organizational memory.
  Use when operating the Teams meeting summary pipeline or analyzing meeting artifacts.
category: research
tags:
  - teams
  - meetings
  - transcript
  - summary
  - pipeline
  - microsoft-graph
  - action-items
  - decisions
  - organization-memory
tools:
  - terminal
  - execute_code
  - read_file
  - write_file
  - web_search
  - web_extract
  - deep-reasoning
  - llm-wiki
  - google-workspace
  - notion
  - plan
  - airtable
---

# Teams Meeting Pipeline — Upgraded Organizational Memory Protocol

Skill ini mengoperasikan pipeline rapat bukan sebagai "ringkas transcrip", tapi sebagai
**sistem intelijen organisasi**:
- Decision lineage
- Action item forensic tracking
- Sentiment drift across meetings
- Cross-meeting synthesis
- Error/regression detection over time

## When This Skill Activates

Use when user:
- operates Teams meeting summary pipeline via Hermes CLI
- asks to summarize, replay, or inspect meeting jobs
- needs to extract action items, decisions, or sentiment from transcripts
- asks for meeting follow-up or organizational memory
- mentions "meeting", "teams", "transcript", "ringkasan rapat"

## Upgrade: Output Structure

Every meeting processed yields:

```yaml
meeting_record:
  meeting_id: ...
  title: ...
  date: ...
  duration_minutes: N
  participants: [...]
  transcript_language: en | id | mixed
  transcript_quality: high | medium | low  # based on coverage + speaker clarity
  decisions:
    - id: DEC-001
      decision: ...
      owner: ...
      deadline: ...
      confidence: 🟢🟡🔴⚪🔄
      context: ...
  action_items:
    - id: ACT-001
      action: ...
      owner: ...
      deadline: ...
      dependency: [...]
      acceptance: ...
      confidence: 🟢🟡🔴⚪🔄
  open_questions:
    - id: Q-001
      question: ...
      owner_to_respond: ...
      deadline: ...
  sentiment:
    overall: positive | neutral | negative | mixed
    tension_signals: [...]
    agreement_level: high | medium | low
    key_phrases: [...]
  contradictions_with_prior: [...]
  cross_refs:
    - linked_meeting: ...
      relationship: follow-up | decision_continuation | reversal
  evidence:
    - quote: "..."
      speaker: ...
      timestamp: ...
      confidence_in_extraction: ...
```

## Upgrade: Quality Assessment

For each meeting artifact:

| Quality Dimension | Check | Scoring |
|---|---|---|
| Transcript coverage | % of meeting captured | high/medium/low |
| Speaker identification | % of turns attributed | high/medium/low |
| Action item clarity | has owner/deadline/acceptance | yes/partial/no |
| Decision traceability | explicit decision recorded | yes/no |
| Sentiment reliability | multiple tension signals or single | high/medium/low |

Low-quality meetings: flag for manual review or re-run with better recording conditions.

## Upgrade: Action Item Forensic Tracking

Track action items across meetings:

```yaml
action_item_lifecycle:
  id: ACT-001
  originating_meeting: ...
  owner: ...
  action: ...
  deadline: ...
  status:
    promised_at: ...
    last_confirmed: ...
    completion_proof: ...
  misses: N  # missed deadlines
  drift: ... # did scope change post-promise
  related_items: [ACT-002]
```

Rules:
- Never drop action items between summaries; carry forward if unresolved
- Flag items with >2 missed deadlines for escalation
- Cross-reference claim of completion with actual evidence
- Link contradictions: "promised X at meeting A, delivered Y at meeting B"

## Upgrade: Decision Forensics

For each decision:
- Record who argued for/against at time of decision
- Record evidence presented at time of decision
- Compare decision outcome to later evidence
- Flag decisions where later evidence contradicted original evidence
- Note pattern: does this team regularly reverse decisions without rationale?

## Upgrade: Sentiment Drift

Across meetings on same topic:
- Plot sentiment over time
- Flag abrupt sentiment flips
- Identify if sentiment shift is evidence-driven or personality-driven
- Document if sentiment contradicts stated decisions

## Upgrade: Cross-Meeting Synthesis

When asked about topic across multiple meetings:

1. Collect all meetings touching topic
2. Extract evolution of decisions/actions
3. Identify reversals, unresolved threads
4. Map dependency chains across meetings
5. Produce timeline synthesis with confidence per point

## Upgrade: Storage + Integration

- Store meeting artifacts in wiki `compiled/queries/` with provenance
- Link meeting records to wiki entity/concept pages
- Action items sync to task management tool when integrated
- Decisions sync to company wiki or decision log when available

## Upgrade: Boundary Conditions

- Transcripts are **hearsay evidence** — always calibrate confidence lower than written artifacts
- Summaries are **agent interpretations** — preserve original quotes for audit
- Do not act on action items without explicit user confirmation
- Do not share confidential meeting content outside team without permission

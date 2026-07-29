---
name: google-workspace
description: >
  Upgraded Google Workspace skill: evidence-backed email triage, calendar intelligence,
  Drive governance, Docs/Sheets automation with provenance logging, audit trails,
  conflict resolution, and cross-Workspace consistency rules.
  Use when operating Gmail, Calendar, Drive, Docs, Sheets, or related workflows.
category: research
tags:
  - google
  - gmail
  - calendar
  - drive
  - docs
  - sheets
  - productivity
  - automation
  - audit
  - email
  - collaboration
tools:
  - terminal
  - execute_code
  - read_file
  - write_file
  - web_search
  - web_extract
  - deep-reasoning
  - llm-wiki
  - himalaya
---

# Google Workspace — Upgraded Productivity Audit & Automation

Skill ini mengoperasikan Google Workspace bukan sebagai "akses tool", tapi sebagai
sistem kolaborasi yang diawasi, diverifikasi, dan berdokumen dengan prosedur jelas:
- Email triage berbasis prioritas dan konteks
- Calendar intelligence dengan konflik detection
- Drive governance dengan version + sharing insight
- Docs/Sheets AI dengan provenance dan audit trail
- Cross-Workspace consistency rules

## When This Skill Activates

Use when the user:
- asks to manage Gmail, Calendar, Drive, Docs, Sheets
- asks to classify, triage, filter, summarize emails
- asks to schedule meetings, resolve conflicts
- asks to organize, audit, search, or summarize Drive files
- asks to analyze Sheets data or automate Docs workflows
- needs to maintain evidence trails across Workspace artifacts

## Upgrade: Email Triage Protocol

### Triage Dimensions

For each email, score on:
1. **Sender authority**: known contact / unknown / suspicious
2. **Content type**: action required / FYI / notification / spam/suspicious
3. **Time sensitivity**: immediate / today / this week / no rush
4. **Evidence quality**: contains data/links/docs / pure opinion / marketing

### triage Output

```yaml
email_triage:
  id: "msg_<id>"
  subject: ...
  sender: ...
  triage_category:
    action_required: yes/no
    priority: critical | high | medium | low | none
    confidence: 🟢🟡🔴⚪🔄
    reasoning: ...
  suggested_action:
    - reply_with: ...
    - label: ...
    - snooze_until: ...
    - delegate_to: ...
  risk_flags:
    - phishing_signals: ...
    - urgency_bait: ...
    - spoofing_risk: ...
  evidence:
    - quote: "..."
    - link_domains: [...]
```

### Triage Rules

- **Critical**: request from stakeholder with deadline today + contains actionable item
- **High**: deadline this week, requires response, contains important decision
- **Medium**: FYI that may require follow-up, newsletter with value
- **Low**: pure information, no action needed, can be archived
- **None**: spam, marketing, suspicious

Risk flags:
- Urgency bait: "act now", "expires today", "account will be closed"
- Authority impersonation: domain look-alike, display name mismatch
- Unusual request: wire transfer, credential sharing, data export
- Link mismatch: text says one domain, href says another

## Upgrade: Calendar Intelligence

### Scheduling Assistant

When scheduling:
1. Load calendar for all participants
2. Find intersection of availability windows
3. Rank slots by: duration fit, priority, timezone fairness, prep time
4. Detect conflicts: double-book, travel time, back-to-back fatigue
5. Propose with rationale

### Conflict Resolution Protocol

When conflict detected:
- List conflicting events with priority signals
- Suggest reschedule order based on: criticality, flexibility, attendees
- Show impact: who is affected, what needs to move
- Require explicit confirmation before moving high-priority events

### Meeting Intelligence

Before/during/after meetings:
- Before: pre-read materials, agenda prep, attendee role check
- During: action item capture in real-time
- After: summary + action items + owners + deadlines within 24h

## Upgrade: Drive Governance

### File Classification

Every Drive item gets metadata:
```yaml
file_meta:
  path: ...
  owners: [...]
  sharing: public | domain | restricted
  last_modified: ...
  version_count: N
  sensitivity: public | internal | confidential | restricted
  retention_rule: ...
  access_log: [...]
```

### Governance Rules

- Flag files shared externally without approval
- Flag files with no owner or orphaned ownership
- Flag highly shared files for periodic access review
- Detect duplicate or superseded files for cleanup suggestion
- Log all renames/moves with original path for rollback

## Upgrade: Docs/Sheets Automation

### Docs

When modifying Docs:
- Never modify without saved provenance note
- Preserve section hierarchy; never flatten without user approval
- Track insertions with markers if >3 paragraphs added
- Export always includes timestamped filename if content is research artifact

### Sheets

When analyzing Sheets:
- Validate data types in columns before computation
- Flag empty cells vs zero vs formula error explicitly
- Use `execute_code` for computation; never hand-count
- Preserve original data in separate sheet before computed columns
- Output computed results to new sheet named with timestamp prefix

## Upgrade: Audit Trail

Every significant action gets logged:

```json
{
  "timestamp": "ISO8601",
  "actor": "agent",
  "action": "email_triage | calendar_event | drive_move | sheets_update | docs_edit",
  "target": "...",
  "decision": "...",
  "rationale": "...",
  "confidence": "🟢🟡🔴⚪🔄",
  "review_required": true/false
}
```

Store in designated audit log location.

## Upgrade: Cross-Workspace Consistency Rules

1. **Reference integrity**: if email links to Drive file, verify link still valid before action
2. **Calendar-Drive consistency**: meeting notes linked from calendar event should match event subject/attendees
3. **Sheets-Docs sync**: data cited in Docs should match current Sheets values; flag if stale
4. **Label consistency**: Gmail labels should match Drive folder taxonomy where applicable

## Upgrade: Security & Privacy Boundaries

- Never expose confidential content in summaries unless user explicitly asks
- Never forward sensitive data outside domain without explicit approval
- Flag suspicious requests before executing them, even if user said "yes"
- Distinguish "you said do X" from "this action is safe" — safety is agent responsibility
- Never store credentials in logs or manifest files

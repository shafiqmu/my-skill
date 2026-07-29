---
name: github-issues
description: >
  Upgraded GitHub issue protocol: structured triage, defect taxonomy, evidence gathering,
  dependency mapping, label/assignment rules, lifecycle enforcement, and cross-issue
  consistency checks. Use when creating, triaging, labeling, assigning, or analyzing
  GitHub issues.
category: research
tags:
  - github
  - issues
  - triage
  - bug-tracking
  - project-management
  - evidence
  - audit
tools:
  - terminal
  - execute_code
  - read_file
  - write_file
  - web_search
  - web_extract
  - deep-reasoning
  - llm-wiki
  - github-auth
  - github-pr-workflow
  - github-code-review
  - github-repo-management
---

# GitHub Issues — Upgraded Structured Triage & Lifecycle Protocol

Skill ini mengoperasikan GitHub Issues sebagai sistem manajemen permasalahan
yang terdokumentasi:
- Triage berbasis bukti dan dampak
- Taxonomy dan label hierarchy
- Evidence table integration
- Dependency mapping
- Lifecycle enforcement
- Audit + trend analysis

## When This Skill Activates

Use when user:
- creates, triages, labels, assigns, or closes issues
- asks to audit issue quality or health
- needs to map issue dependencies
- asks for issue triage, backlog grooming, or sprint planning
- mentions "issue", "bug", "ticket", "backlog", "github issues"

## Upgrade: Issue Quality Standard

Before creating or accepting any issue, verify:

| Criterion | Required? | Standard |
|---|---|---|
| Clear title | always | One-line statement of problem/feature |
| Reproduction steps | for bugs | Numbered, testable |
| Expected vs actual | for bugs | Explicit |
| Environment | for bugs | OS, versions, config |
| Acceptance criteria | for features | "Done when ..." statement |
| Scope boundary | recommended | What's included/excluded |
| Evidence attachments | recommended | Screenshots, logs, links |

Quality gate: if bug report lacks reproduction steps, mark as "needs info" and request before accepting.

## Upgrade: Triage Protocol

### Triage Scorecard

For each issue, compute:

```yaml
triage:
  issue_id: ...
  severity:
    p0: user_data_loss | auth_bypass | financial |              # immediate fix
    p1: core_feature_broken | security_adjacent                  # next release
    p2: regression | non-critical_error                          # schedule soon
    p3: enhancement | nice_to_have | docs                        # whenever
  priority:
    high: blocks other work | customer_visible | regulatory
    medium: notable impact | scheduled_soon
    low: minor | edge_case | future
  impact_scope:
    all_users | most_users | subset_specific | internal_only
  confidence:
    well_reported: reproduction + evidence
    likely: strong signal but no repro
    suspected: single report, no repro
    unclear: insufficient information
  decision:
    accept | needs_more_info | duplicate | wont_fix | out_of_scope
  rationale: ...
```

### Triage Actions

| Status | Action |
|---|---|
| needs_more_info | Label + comment requesting specific missing info |
| duplicate | Link to canonical issue; close with dup reference |
| wont_fix | Document why; link to discussion/long-term roadmap |
| out_of_scope | Suggest separate project/repo or future consideration |
| accepted | Assign milestone, labels, priority; add to backlog |

## Upgrade: Defect Taxonomy

Labels follow hierarchical taxonomy:

```yaml
type:
  - bug: behavior != specification
  - enhancement: feature request
  - task: maintenance work
  - question: support request
  - documentation: doc fix/improvement

area:
  - frontend | backend | api | infra | ci/cd | security | accessibility
  - [domain-specific tags for repo]

severity: p0 | p1 | p2 | p3
priority: high | medium | low
status: open | in_progress | blocked | review | testing | done | closed
```

Rules:
- All issues must have at least one `type:` label
- All issues must have `severity:` and `priority:`
- Only one `status:` label at a time
- State transitions follow: open → in_progress → ... → done/closed/blocked

## Upgrade: Evidence Integration

Attach evidence table to issue when applicable:

```yaml
issue_evidence:
  claim_id: ISS-001-C001
  claim: "Login fails with 'Invalid credentials' for valid users"
  evidence:
    - source: reporter_screenshot
      quote: "[screenshot description]"
      confidence: 🟡
    - source: log_file
      quote: "ERR_INVALID_CREDENTIALS at auth.service.ts:45"
      confidence: 🟢
  related_issues: [ISS-002, ISS-005]
  duplicates_check: ...
```

## Upgrade: Dependency Mapping

Map issue relationships:

```yaml
issue_dependencies:
  issue: ISS-001
  blocks: [ISS-010, ISS-015]
  blocked_by: [ISS-005]
  related_to: [ISS-002, ISS-003]
  parent_of: [ISS-020, ISS-021]
  child_of: ISS-000
  discovered_in: ISS-000
  fixes: [ISS-050]
```

Visualize as graph for complex dependencies.

## Upgrade: Lifecycle Enforcement

Automated checks:
- Block close if linked PRs are failing CI
- Block close if acceptance criteria not met
- Require `tested` label before `done`
- Require `security-review` label for security-tagged issues before priority >P2
- Auto-close stale issues with warning after N days inactive

## Upgrade: Audit & Metrics

Track:

```yaml
issue_metrics:
  open_by_type: {bug: N, enhancement: N, ...}
  open_by_priority: {high: N, ...}
  aging: {avg_open_days: N, p90_open_days: N}
  reopen_rate: X%
  duplicate_rate: X%
  triage_time_avg: Nh
  resolution_time_avg: Nh by priority
```

Generate triage health report weekly.

## Upgrade: Integration

With github-pr-workflow:
- Linked PR status shown in issue
- Issue labeled `ready_for_review` when PR is created
- Issue labeled `merged` when PR merges
- Issue closed + linked PR referenced

With github-code-review:
- Code review findings link back to originating issue
- Security findings create follow-up issues automatically

With llm-wiki:
- Issue trends influence wiki meta pages
- Recurring issue patterns documented as systemic findings

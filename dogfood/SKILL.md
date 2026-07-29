---
name: dogfood
description: >
  Exploratory QA of web apps: find bugs, evidence, reports.
  Use when QA-testing, UX-reviewing, or auditing web apps for defects.
  Enforces reproducibility, evidence-first reporting, and severity discipline.
category: research
tags:
  - qa
  - web
  - testing
  - ux
  - bug-reporting
  - evidence
  - audit
  - dogfood
  - exploratory
tools:
  - terminal
  - execute_code
  - read_file
  - write_file
  - web_search
  - web_extract
  - browser_navigate
  - browser_snapshot
  - browser_vision
  - browser_click
  - browser_type
  - browser_console
  - browser_press
  - browser_scroll
  - browser_get_images
  - browser_console
  - browser_vision
  - cua-driver
  - headless-web-audit
  - deep-reasoning
  - llm-wiki
  - critical-thinking
  - systematic-debugging
  - web-access-fallback
  - browser-access-fallback
  - github-issues
  - plan
  - mega-research
---

# Dogfood / Exploratory QA & UX Audit Protocol

Skill ini digunakan untuk penilaian aplikasi web eksploratif, UX audit, dan
pengumpulan bukti bug berulang:

## Evidence-First Reporting

### Standard Bug Report

```yaml
bug_report:
  id: DOG-001
  title: "..."
  severity: critical | major | minor | cosmetic | enhancement
  priority: p0 | p1 | p2 | p3
  environment:
    os: ...
    browser: ...
    viewport: ...
    network: ...
  reproduction_steps:
    - ...
  expected: ...
  actual: ...
  evidence:
    - type: screenshot | video | log | network-trace | console-error
      path/link: ...
      timestamp: ...
  root_cause_hypothesis: "..."
  confidence: 🟢🟡🔴⚪🔄
  suggested_fix: "..."
  user_impact: "..."
```

### Severity Taxonomy

| Severity | Criteria |
|---|---|
| critical | data loss, auth bypass, payment failure, crash-loop |
| major | core flow broken for most users |
| minor | edge case, non-critical path broken |
| cosmetic | visual, copy, spacing |
| enhancement | missing feature or improvement request |

### UX Audit Protocol

Audit focuses:
- User flow clarity: does the user know where to go?
- Error handling: are errors actionable?
- Feedback: does the system respond to actions?
- Accessibility: keyboard nav, contrast, alt text, screen reader
- Performance: load times, jank, long tasks
- Consistency: terminology, layout, component reuse
- Trust signals: privacy notices, error explanations, help proximity

## Upgrade: Structured Exploratory Sessions

```yaml
exploratory_session:
  session_id: ...
  date: ...
  target_app: ...
  scope: [login, onboarding, dashboard, checkout, ...]
  session_goals: [...]
  test_ideas:
    - id: T-001
      hypothesis: "If X > 50 chars, Y breaks"
      result: confirmed | rejected | inconclusive
      evidence: ...
  defects_found: N
  evidence_collected: N files
```

Rules:
- Duplicate reports → consolidate, keep highest-quality evidence
- Do not file the same defect twice; link duplicates
- Record all defects with reproduction evidence, not just summary

## Upgrade: Blocked Environments

When WAF/Cloudflare/bot-filter blocks access:
- Use browser-access-fallback / web-access-fallback
- Document block evidence with screenshots and responses
- Do not attempt repeated bypass without user direction

## Upgrade: Non-Invasive Principle

Only inspect what a normal user can access. Do not:
- Inspect staff-only admin routes without explicit access
- Load-test or stress-test without permission
- Enumerate API endpoints beyond what's needed for reproduction
- Assume credentials or test accounts beyond provided scope

## Upgrade: Audit Trail

```yaml
qa_audit:
  timestamp: ...
  session: ...
  urls_visited: [...]
  tests_run: [...]
  defects_found: N
  evidence_collected: N
  coverage_estimation: ...
  next_steps: [...]
```

## Upgrade: Linkage

- **systematic-debugging**: share root-cause hypotheses
- **deep-reasoning**: share findings for adversarial review
- **mega-research**: export findings to research artifacts
- **llm-wiki**: log recurring issues as knowledge base entries
- **github-issues**: create issue from bug report link

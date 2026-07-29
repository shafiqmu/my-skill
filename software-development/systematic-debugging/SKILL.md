---
name: systematic-debugging
description: >
  Upgraded 4-phase root-cause debugging with evidence-based triage, hypothesis testing,
  experiment design, reproducibility checks, and forensic reporting. Integrates deep
  reasoning for assumption surfacing, cross-verification of causes, and production
  incident postmortem generation.
category: research
tags:
  - debugging
  - root-cause
  - troubleshooting
  - forensics
  - incident
  - postmortem
  - reliability
tools:
  - terminal
  - execute_code
  - read_file
  - write_file
  - web_search
  - web_extract
  - deep-reasoning
  - llm-wiki
  - plan
  - browser_navigate
  - browser_snapshot
  - browser_console
---

# Systematic Debugging — Upgraded 4-Phase Root-Cause Protocol

Skill ini meningkatkan debugging dari "coba-coba" menjadi investigasi ilmiah.
Base 4-fase tetap, tapi setiap fase sekarang memiliki:
- Evidence harvesting requirements
- Hypothesis testing protocol
- Cross-verification
- Reproducibility checklist
- Forensic reporting output

## When This Skill Activates

Use when:
- code fails at runtime
- build fails
- tests fail unexpectedly
- behavior is wrong/undefined
- user says "bug", "error", "broken", "tidak jalan", "error"
- production incident requires investigation
- flaky behavior needs root cause

### Do NOT use for:
- Feature implementation (use plan + TDD)
- Pure code style issues (use lint/formatters)
- "I have a feeling this should work differently" without a concrete failing observation

## Upgrade: Debugging Protocol v2

### Phase 1 — Evidence Gathering & Triage

Before changing anything, collect:

**Observable evidence:**
- Exact error message + stack trace
- Reproduction steps that guarantee the failure
- Frequency: always / sometimes / first-time-only
- Environment: OS, versions, config, recent changes
- Recent git history: what changed recently?

**Context evidence:**
- Read recent commits in affected area
- Read related tests — are they passing/failing?
- Search issue tracker for matching reports
- Search logs for preceding events

**Document in evidence table:**
```
E-001
  Observation: ...
  Source: logs, error message, console
  Frequency: ...
  Environment: ...
  Timestamp: ...
```

Use `deep-reasoning`:
- Frame: what is the actual observable failure, not the presumed cause?
- What would falsify each plausible hypothesis?
- What is the critical assumption we're making?

### Phase 2 — Hypothesis Generation & Testing

Generate ≥3 structurally distinct hypotheses:
- **Environmental**: config, environment, dependency, platform
- **Code path**: logic error, missing case, race condition
- **Data/input**: invalid input, corrupted state, boundary condition
- **Interaction**: timing, ordering, resource contention

For each hypothesis:
1. State it as falsifiable claim
2. Design minimal reproduction experiment
3. Define expected outcome if hypothesis is correct
4. Define expected outcome if hypothesis is incorrect
5. Execute experiment
6. Record result + confidence update

```
H-001: [falsifiable claim]
  Prediction if true: ...
  Prediction if false: ...
  Test: ...
  Result: ...
  Confidence update: prior → posterior
```

Use `execute_code` for:
- Minimal reproduction scripts
- Variable state dumps
- Diff between working/breaking state
- Timing and profiling

### Phase 3 — Root Cause Confirmation

When hypothesis is strongly supported:

1. Identify the **minimal change** that would fix the issue
2. Verify fix does not break adjacent behavior
3. Run affected test suite
4. Document exact mechanism: how does the bug manifest from root cause to symptom?
5. Check for similar bugs elsewhere in codebase

Root cause confirmation output:
```
RC-001
  Hypothesis: H-002 confirmed
  Root cause: [exact mechanism]
  Symptom chain: root cause → intermediate state → observable failure
  Fix: [exact change]
  Confidence: 🟢
  Side effects checked: [list]
```

### Phase 4 — Forensic Postmortem

Generate structured postmortem:

```markdown
# Debug Postmortem: [Issue]

## Incident Summary
- Symptom: ...
- Severity: ...
- First observed: ...
- Duration: ...
- Blast radius: ...

## Timeline
- T+0h: ...
- T+Xh: ...

## Evidence
| ID | Observation | Source |
|---|---|---|
| E-001 | ... | logs |

## Hypothesis Tree
| ID | Hypothesis | Test | Result | Still possible? |
|---|---|---|---|---|
| H-001 | ... | ... | ... | yes/no |
| H-002 | ... | ... | ... | ... |

## Root Cause
- Confirmed hypothesis: H-XXX
- Mechanism: ...
- Evidence strength: ...

## Fix
- Change: ...
- Why it works: ...
- Verification: ...

## Prevention
- Monitoring to add: ...
- Test to add: ...
- Process change: ...
```

## Upgrade: Debugging Heuristics

| Heuristic | Application |
|---|---|
| Binary search | Divide codebase/halves to isolate failure region |
| Rubber duck | State hypothesis aloud or to file; gaps become obvious |
| Last known good | Identify last working state; diff from current |
| Minimal reproduction | Strip everything unrelated; smallest failing case wins |
- Assume last change | Recent commits are prime suspects; bisect if needed |
| Environmental check | "Works on my machine" → diff environments systematically |
- Static first | Inspect code/state before running; less noise than dynamic |
- Logging injection | Add granular logging; rerun; analyze |
| Time travel | Check git blame for when behavior changed |

## Upgrade: Common Pitfalls to Avoid

| Pitfall | Detection | Avoidance |
|---|---|---|
| Treating symptom as cause | Fix works but original cause unknown | Always explain mechanism |
| Cherry-picking evidence | Only looking at confirming observations | Deep-reasoning bias audit |
| Rushing to fix | Fix applied before hypothesis confirmed | Require falsifiable prediction |
| Scope creep | Fix becomes refactor | Stay contained to actual fault |
- Ignoring flaky tests | "Works sometimes" accepted | Investigate flakiness as signal |
| Band-aid fixes | Mask symptom without fixing mechanism | Document root cause separately |
| Overgeneralization | One fix applied to all similar code | Re-evaluate per location |

## Upgrade: Integration with Other Skills

- **deep-reasoning**: hypothesis falsification, bias checking, cross-verification
- **llm-wiki**: file postmortem + similar past incidents
- **plan**: when fix requires multi-step plan
- **github-issues**: file issue with postmortem evidence
- **github-code-review**: if fix needs PR review

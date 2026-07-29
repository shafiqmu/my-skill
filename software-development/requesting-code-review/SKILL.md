---
name: requesting-code-review
description: >
  Upgraded pre-commit review protocol with evidence-based static analysis, security
  scanning, quality gate enforcement, automatic fix proposals, and report drafting.
  Integrates deep-reasoning for défense rationale and llm-wiki for review history.
  Use for pre-commit or pre-PR review before code enters shared history.
category: research
tags:
  - code-review
  - security
  - quality
  - pre-commit
  - static-analysis
  - audit
  - evidence
tools:
  - terminal
  - execute_code
  - read_file
  - write_file
  - web_search
  - web_extract
  - deep-reasoning
  - llm-wiki
  - arxiv
  - github-code-review
  - github-pr-workflow
  - plan
---

# Requesting Code Review — Upgraded Pre-Commit Evidence Protocol

Skill ini mengoperasikan pre-commit review bukan sebagai "lint dulu", tapi sebagai
**quality gate with evidence**:
- Deterministic + heuristic scan kombinasi
- Security spotting dengan context
- Quality gates dengan explicit thresholds
- Automatic fix proposals when safe
- Review report drafted before human sees code
- Provenance log untuk audit

## When This Skill Activates

Use when:
- user asks to review code before commit/PR
- before pushing to shared branch
- audits security-sensitive changes
- checking for accidental credential leak
- enforcing project-specific quality standards

## Upgrade: Review Protocol

### Phase 1 — Scan Types

Combine deterministic + heuristic:

**Deterministic:**
- Lint violations
- Format deviations
- Type errors (if type hints present)
- Unused imports/variables
- Complexity thresholds exceeded

**Heuristic:**
- Surface anti-patterns not caught by linters
- Spot unclear naming that future-you will regret
- Spot missing error handling in IO boundaries
- Spot missing null/undefined checks at system boundaries
- Spot missing tests for changed logic

### Phase 2 — Security Review

Focus:
- Credential exposure: API keys, tokens, passwords in code/comments
- Injection vectors: SQL, command, template, LDAP, path traversal
- Unsafe defaults: permissive CORS, debug mode enabled, hardcoded secrets
- Authz/authn gaps: missing checks, role confusion
- Data handling: PII in logs, unencrypted storage

Report security findings as:
```
SEC-001
  Severity: critical|major|minor
  Type: OWASP category / CWE ID
  File: path
  Pattern: [code pattern detected]
  Impact: [what attacker gains]
  Fix: [specific replacement]
  Confidence: 🟢🟡🔴⚪🔄
  Source: [OWASP Top 10 | CWE | SANS | internal policy]
```

### Phase 3 — Quality Gates

Enforce explicit thresholds:

| Gate | Threshold | Action |
|---|---|---|
| Max cyclomatic complexity | 15 | Flag for review |
| Max nesting depth | 4 | Flag |
| Test coverage delta | >-5% | Require explanation |
| New external deps | >2 | Block unless approved |
| Lint errors | >0 | Block |
| Security findings | >0 minor OR any major+ | Block |
| Commit message quality | Conventional commits | Block |

### Phase 4 — Automatic Fixes

For safe fixes, apply automatically:
- Remove unused imports
- Fix obvious lint issues with standard rules
- Normalize formatting
- Remove commented-out code blocks >5 lines
- Update version pins for known vulnerabilities (if safe)

For unsafe fixes, propose only:
- Complex refactors
- Logic changes
- Dependency upgrades that may break API

### Phase 5 — Evidence Report

```markdown
# Pre-Commit Review: [branch/scope]

## Scan Summary
| Tool | Findings | Blocking? |
|---|---|---|
| Lint | N errors | yes/no |
| Complexity | N functions exceed threshold | yes/no |
| Security | N critical, N major, N minor | yes/no |
| Tests | coverage: X% (delta: ±Y%) | yes/no |
| Dependencies | N new, N outdated | yes/no |

## Security Findings
| ID | Severity | Pattern | Fix |
|---|---|---|---|
| SEC-001 | ... | ... | ... |

## Quality Findings
| ID | Type | File | Line | Description |
|---|---|---|---|---|
| Q-001 | complexity | ... | ... | ... |

## Proposed Fixes
| ID | Type | Auto-fixable | Fix |
|---|---|---|---|
| FIX-001 | lint | yes | ... |

## Decision
- [ ] PASS — no issues above threshold
- [ ] PASS with auto-fixes applied
- [ ] HOLD — issues require human review
- [ ] BLOCK — do not commit until resolved

## Evidence Source
- Linters used: ...
- Security rules: OWASP Top 10 / CWE / ...
- Lint baseline: ...
```

### Phase 6 — Post-Fix Verification

After auto-fixes applied:
- Re-run scan suite
- Confirm no new issues introduced
- Confirm existing fixes still hold
- Update report

## Upgrade: Integration

- **github-code-review**: combine pre-commit findings with PR review
- **llm-wiki**: log recurring patterns for team improvement
- **plan**: if fixes require multi-step changes, escalate to plan protocol
- **spike**: if unsure about fix safety, spike first

## Upgrade: Boundary Enforcement

- Block commit if any critical security finding unresolved
- Block commit if any major security finding and author cannot justify acceptance
- Block commit if >3 new deps without approval
- Flag but do not block: minor stylistic issues, subjective complexity
- Never silently skip a security finding; escalate to human always

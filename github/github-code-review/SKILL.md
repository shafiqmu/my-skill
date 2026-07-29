---
name: github-code-review
description: >
  Upgraded forensic code review protocol. Not just diff inspection, but evidence-based
  review integrating deep-reasoning argument mapping, security scanning, quality gates,
  automated fix suggestions, dependency risk analysis, and report drafting.
  Use when reviewing PRs or preparing review artifacts.
category: research
tags:
  - github
  - code-review
  - security
  - quality
  - pr
  - review
  - forensics
  - evidence
tools:
  - terminal
  - execute_code
  - read_file
  - web_search
  - web_extract
  - deep-reasoning
  - llm-wiki
  - arxiv
  - github-auth
  - github-issues
  - github-pr-workflow
---

# GitHub Code Review — Upgraded Forensic Review Protocol

Skill ini mengubah code review dari aktivitas opsional menjadi standar minimum:
- Argument mapping pada setiap perubahan
- Evidence-based approval/rejection
- Security + correctness + maintainability scoring
- Automated fix proposals
- Dependency risk + API contract audit
- Archivable review report dengan provenance

## When This Skill Activates

Use when:
- reviewing a PR
- user mentions "review code", "review PR", "audit code", "check PR"
- preparing automated review comments
- analyzing code quality trends across repo
- summarizing review artifacts for a team

## Upgrade: 7-Point Review Protocol

### Step 1 — Context Collection

Before viewing any diff, collect:
- PR title/description via `gh pr view`
- Linked issues via `gh issue list` + `gh pr view --json`
- CI status from check runs
- Author history: how many PRs merged recently, acceptance rate
- Review history on this repo: what patterns do reviewers enforce?
- Related PRs: is this part of a series?

Use `deep-reasoning`:
- What is this change trying to establish?
- What would falsify "this change is safe to merge"?
- What is the author likely assuming about the codebase?

### Step 2 — Diff Decomposition with Evidence

Read diff as structured argument:
- Each change is a claim: "this edit improves X"
- Each removal is a claim: "this was unnecessary/broken"
- Each new import is a claim: "this dependency is acceptable"

Document in review evidence table:

```
Review finding R-XXX
  - File: path
  - Lines: L123-L145
  - Claim by author: [implied claim from change]
  - Assessment: approved | concerns | rejected
  - Evidence: [quote from diff + supporting or refuting context]
  - Severity: critical | major | minor | nit
  - Confidence: 🟢🟡🔴⚪🔄
  - Suggested fix: [specific]
```

### Step 3 — Security Review

Audit every change for:
- Input validation gaps
- Authentication/authorization bypass potential
- Injection vulnerabilities (SQL, command, template, LDAP, etc.)
- Cryptographic misuse
- Secrets/credentials in code or comments
- Unsafe deserialization
- Path traversal
- SSRF possibilities
- Race conditions / atomicity issues
- Eval/exec dynamic code
- Unsafe defaults

Security finding format:
```
SEC-001
  Severity: critical/major/minor
  File: ...
  Pattern: CWE-XXX (CWE ID if known)
  Description: ...
  Impact: ...
  Fix: ...
  Confidence: 🟢🟡🔴⚪🔄
  Source: OWASP Top 10 / CWE / SANS Top 25 / internal policy
```

Use automated scanning:
- `semgrep` / `bandit` / `gitleaks` when available
- Manual inspection for logic-level security issues

### Step 4 — Correctness Review

For each change:
- Is the logic sound?
- Are edge cases handled?
- Are errors handled explicitly?
- Are assumptions documented?
- Are types safe / conversions explicit?
- Does it match documented API contract?
- Are tests sufficient?

Use `deep-reasoning` Phase 4 argument mapping here. Document as:
```
ARG-001
  Premises: ...
  Inference: ...
  Conclusion: ...
  Gap probability: ...
  Missing test coverage: ...
```

### Step 5 — Maintainability Review

- Naming: intentional, domain-driven?
- Complexity: cyclomatic complexity, nesting depth
- Duplication: copy-paste detected?
- Documentation: inline comments explain why, not what
- API surface: new public API reviewed for naming consistency
- Error messages: actionable for caller
- Logging: structured, appropriate level, minimal secrets

### Step 6 — Review Report Assembly

Output report:

```markdown
# Code Review: [PR Title]

PR: [#123](url)
Author: @author
Reviewer: Hermes (forensic protocol)
Date: YYYY-MM-DD

## Summary
[2-3 sentences: what changed, overall assessment]

## Decision
- [ ] Approve
- [ ] Approve with conditions
- [ ] Request changes
- [ ] Block

Conditions (if any):
...

## Security Findings
| ID | Severity | File | CWE | Description | Fix |
|---|---|---|---|---|---|
| SEC-001 | ... | ... | ... | ... | ... |

## Correctness Findings
| ID | Severity | File | Issue | Fix |
|---|---|---|---|---|
| COR-001 | ... | ... | ... | ... |

## Maintainability Findings
| ID | Severity | File | Issue |
|---|---|---|---|
| MNT-001 | ... | ... | ... |

## Argument Mapping
[Central claims tree + gaps found]

## Dependency & Risk
- New deps: ...
- Risk elevation: yes/no
- API contract changes: ...

## Evidence Table
| Claim | Evidence | Assessment |
|---|---|---|
| "X fixed" | Test added passing | 🟢 |
| "Y improved" | No test, no benchmark | 🔴 |

## Approval Conditions
1. ...
2. ...

## Recommended Next Reviews
- Related file: ...
- Future review: architecture of ...

## Appendices
- CI run logs
- Automated scan results
- Diff excerpt with annotations
```

### Step 7 — Actionable Comments

Format every review comment:
```
**[severity]** [category] at `file:line`

`[exact code snippet]`

Assessment: [concise]
Evidence: [quote from diff or related code]
Suggested fix: [concrete patch hint, not vague advice]

Confidence: 🟢🟡🔴⚪🔄
```

## Upgrade: Review Styles

| Style | When | Focus |
|---|---|---|
| Forensic | High-risk PRs, security-related | Full 7-point protocol |
| Lightweight | Docs, config, trivial fixes | Correctness + maintainability only |
| Academic | Algorithm-heavy, ML/research | Correctness + experiment design + reproducibility |
| Maintenance | Legacy cleanup, refactor | Maintainability + regression risk |
| Security-only | Auth, payment, PII-related | Security findings primary, others secondary |

## Upgrade: Automated Hooks (Recommended)

If repo supports:
- Run `semgrep` on PR diff for OWASP patterns
- Run dependency audit for new imports
- Run test coverage check; flag PRs lowering coverage without explanation
- Run linter/formatter; flag style changes only

## Upgrade: Multi-Reviewer Merging

When multiple reviewers exist:
- Aggregate findings by severity
- Surface conflicting assessments explicitly
- Resolve via `deep-reasoning` cross-verification
- Do not average severity — present both views with rationale

---
name: github-pr-workflow
description: >
  Upgraded PR lifecycle management with research-backed branching, commit discipline,
  CI awareness, merge risk analysis, rollback planning, and release coordination.
  Handles branch, commit, CI monitoring, merge, conflict resolution, and post-merge
  verification with explicit quality gates and risk scoring.
category: research
tags:
  - github
  - pr
  - workflow
  - branching
  - ci
  - merge
  - release
tools:
  - terminal
  - execute_code
  - read_file
  - web_search
  - web_extract
  - github-auth
  - github-issues
  - github-code-review
  - github-repo-management
  - deep-reasoning
  - llm-wiki
  - plan
---

# GitHub PR Workflow — Upgraded Research-Driven Lifecycle

Skill ini menjalankan PR sebagai **prosedur terdokumentasi, bukan sekadar Git ops**:
- Branch naming convention drives intent declaration
- Commit messages reconstruct research trace
- CI results treated as evidence, not gated passes
- Merge decisions with explicit risk calculation
- Post-merge verification protocol
- Release risk scoring

## When This Skill Activates

Use when user:
- asks to create, open, monitor, merge, or resolve a PR
- mentions workflow stages: branch, commit, push, review, CI, merge, release
- needs branching strategy guidance
- wants rollback/revert procedures
- asks to coordinate release with PR merge

## Upgrade: PR Lifecycle Protocol v2

### Phase 0 — Research & Planning

Before any branch/commit:
- [ ] Review linked issue(s)
- [ ] Review existing code in target area
- [ ] Identify related recent PRs for consistency
- [ ] Run `github-code-review` protocol on target base branch if needed
- [ ] Identify risks: breakage, migration, downtime, security
- [ ] Document acceptance criteria

Output: PR brief covering scope, risks, verification steps.

### Phase 1 — Branch Strategy

Use branch naming as metadata:

```
<type>/<ticket-id>-<short-description>
```

Types:
- `feat/` — new capability (user-visible)
- `fix/` — bug fix
- `chore/` — maintenance, no user impact
- `docs/` — documentation only
- `refactor/` — code structure change without behavior change
- `perf/` — performance improvement
- `security/` — security fix
- `test/` — test-only change
- `release/` — release preparation

For task branches off mainline: `<type>/<description>` is acceptable.

### Phase 2 — Commit Discipline

Every commit must have a message that reconstructs the change's research trace:

```
<type>(<scope>): <verb phrase>

Longer body explaining:
- What changed
- Why it changed (link to issue)
- What risk it introduces
- How it was verified
- What testing was done
- Known limitations

References: #123
Evidence: [link to CI run / benchmark result / manual test notes]
```

Type must follow Conventional Commits specification.
References line links to GitHub issues by number.

### Phase 3 — PR Draft Execution

```bash
# Create feature branch
git checkout -b feat/1234-authentication-fix main

# Work... commit following discipline above...

# Push + create PR
git push -u origin feat/1234-authentication-fix
gh pr create --title "fix(auth): ..." --body "..."
```

PR body template:
```markdown
## What / Why
[2-3 sentences on the change]

## Scope
- In scope:
- Out of scope:
- Acceptance criteria:

## Risk Assessment
| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Auth regression | medium | high | Staging verification + rollback plan |
| ... | ... | ... | ... |

## Verification
- [ ] Manual test steps completed
- [ ] Automated tests added/updated
- [ ] CI green
- [ ] Performance impact measured (if any)

## Related
- Issue: #123
- Related PR: #456 (lightweight dependency)
- Blocked by: #789 (merge order)

## Rollback
- Revert PR: gh pr revert ...
- Hotfix alternative: ...
- Data migration reversal: yes/no / steps
```

### Phase 4 — CI Monitoring as Evidence

Treat CI results as evidence, not binary pass/fail:

| Check | Result | Weight | Action |
|---|---|---|---|
| Build | ✅ | 5 | None |
| Lint | ✅ | 5 | None |
| Unit tests | ✅ 95% coverage | 4 | Note coverage |
| Integration tests | ⚠️ 1 failure | 3 | Investigate if related |
| Security scan | ❌ medium severity | 1 | Address before merge |
| Performance benchmark | ✅ baseline | 3 | Record baseline |
| E2E tests | ❌ critical failure | 1 | Block merge |

Interpret failures via deep-reasoning:
- Is the failure caused by this PR or pre-existing?
- If caused, is it the same risk category?
- Is the failure consistent or flaky?

### Phase 5 — Merge Decision

For each PR, compute risk score:

```yaml
merge_risk:
  change_size: small | medium | large  # lines touched / files
  test_coverage: yes | partial | no
  ci_health: green | yellow | red
  security_findings: none | minor | major | critical
  review_status: approved | changes_requested | pending
  rollback_ready: yes | no
  breaking_change: yes | no
  risk_score: 1-10
  merge_decision: approve | conditional | hold | reject
```

Rules:
- Risk score ≤ 3 with green CI + approval + no critical findings → merge
- Risk score 4-6 → conditional on addressing items
- Risk score 7+ → hold for additional review or refactor

### Phase 6 — Conflict Resolution Protocol

When merge conflicts occur:

1. Analyze conflict regions: logic conflicts vs whitespace vs dependencies
2. Classify as:
   - Trivial: whitespace, format, unrelated edits
   - Semantic: two changes to same logic path; requires reasoning
   - Structural: incompatible architectural changes
3. For semantic conflicts, use deep-reasoning to adjudicate
4. Resolve with explicit conflict markers + comment in PR explaining decision
5. Never auto-resolve semantic conflicts silently

### Phase 7 — Post-Merge Verification

Within 1 hour of merge:
- Verify target branch CI is green post-merge
- Verify no immediate rollback by others
- Confirm no emergency alerts firing
- Check staging/production for anomalies if applicable

### Phase 8 — Release Coordination

If PR is part of release:
- Confirm release branch merged
- Verify changelog updated
- Verify version bumped correctly
- Verify release notes drafted
- Coordinate with dependent teams via linked issues

## Upgrade: Rollback Procedures

### Revert PR
```bash
gh pr revert <number>
# Automatically creates revert PR; add review explaining reason
```

### Hotfix from main
```bash
git checkout main
git pull
git checkout -b hotfix/1234-regression main
# Fix... commit... push... PR
```

### Cherry-pick to release branch
```bash
git checkout release/1.2
git cherry-pick -x <commit-hash>
# Resolve conflicts if any
git push
```

Document which approach was used and why.

## Upgrade: Quality Gates (Automated)

Gate PR merge on:
- [ ] CI green on all required checks
- [ ] No critical security findings
- [ ] At least one approval (if repo has CODEOWNERS)
- [ ] No unresolved review threads by required reviewers
- [ ] Up-to-date base branch (auto-merge or manual rebase)
- [ ] No merge conflicts

## Upgrade: Evidence Log

Every PR operation logs to `.hermes/pr-log/`:
```
<TIMESTAMP>_<PR_NUMBER>_<SHORT_TITLE>.jsonl
  - action: create | comment | approve | request_changes | merge | revert
  - branch
  - ci_status
  - risk_score
  - review_comments_count
  - merge_commit
  - time_to_merge_minutes
  - blockers
```

This becomes analysis material for process improvement.

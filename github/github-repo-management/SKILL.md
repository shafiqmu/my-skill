---
name: github-repo-management
description: >
  Upgraded GitHub repository management skill: evidence-based repo setup, access policy
  enforcement, protection rule proposals, fork/merge-workflow recommendations,
  release archiving, and cross-repo consistency checks. Use when cloning, creating,
  forking, managing remotes, tags, releases, or analyzing repositories.
category: research
tags:
  - github
  - repo
  - repository
  - management
  - git
  - access-control
  - release
  - governance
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
  - github-issues
  - plan
---

# GitHub Repo Management — Upgraded Repository Governance Protocol

Skill ini mengoperasikan GitHub bukan sebagai tool Git remote, tapi sebagai
**sistem governance repositori**:
- Access policy enforcement
- Protection rules + merge strategy recommendations
- Release archaeology
- Cross-repo consistency
- Repo-level risk assessment

## When This Skill Activates

Use when user:
- clones, creates, forks, or manages repos
- manages remotes, tags, releases
- audits repo settings, access, or security
- asks for best repo setup, branching strategy, or governance
- mentions "repo", "remote", "repository", "git remote", "release", "tag", "archive"

## Upgrade: Repo Setup Protocol

### Initialization Parameters

```yaml
repo_config:
  name: ...
  visibility: public | private | internal
  default_branch: main | master
  branch_protection:
    require_reviews: N
    dismiss_stale_reviews: true/false
    require_status_checks: true/false
    enforce_admins: true/false
    required_signatures: true/false
  access:
    admins: [...]
    maintainers: [...]
    triagers: [...]
    contributors: [...]
    external_collaborators: []
  settings:
    issues: enabled | disabled
    projects: enabled | disabled
    wiki: enabled | disabled
    discussions: enabled | disabled
    allow_squash_merge: true/false
    allow_merge_commit: true/false
    allow_rebase_merge: true/false
    delete_branch_on_merge: true/false
```

### Branching Strategy Recommendation

Derive from repo type:

| Repo type | Recommended strategy |
|---|---|
| OSS / public | PR-based; maintainers merge; require reviews + CI |
| Internal / team | trunk-based with short-lived feature branches |
| Library | versioned tags; release branches |
| Infrastruktur/ops | main protected; branches by environment |
| Research / paper | main + experiments + figure branches |

## Upgrade: Access Policy Framework

### Minimum Permission Principle

| Role | Permissions |
|---|---|
| Maintainer | write + manage issues/PRs + manage settings |
| Contributor | write to non-protected branches |
| Triage | manage issues/PRs, no write to code |
| Reporter | issue creation only |
| Outside collaborator | limited per-invitation basis |

Rules:
- Force-push only on feature/maintenance branches, never on default branch
- Default branch requires PR + 1+ approval + green CI
- Admin access limited to N individuals
- Audit logs for permission changes

## Upgrade: Protection Rules

For default branch:

```yaml
branch_protection:
  - rule: require_pull_request_reviews
    params:
      required_approving_review_count: 1
      dismiss_stale_reviews: true
      require_code_owner_reviews: false
      required_review_thread_resolution: true
  - rule: require_status_checks
    params:
      required_status_checks: ["ci/build", "ci/test", "security/scan"]
      strict: true
  - rule: restrict_pushes
    params:
      allowed_push_users: []
      allowed_push_restrictions: []
  - rule: require_signatures
    params: {}
  - rule: enforce_admins
    params: {}
```

Recommendation provided only; never apply without user confirmation.

## Upgrade: Release Archaeology

When analyzing releases:

```yaml
release_analysis:
  repo: ...
  releases: [...]
  timeline:
    - version: "v1.2.0"
      date: ...
      commit_count: N
      authors: [...]
      breaking_changes: yes/no
      security_fixes: [...]
  tag_integrity:
    signed: yes/no
    annotated: yes/no
    points_to: commit_sha
  release_gap_analysis:
    time_since_last: Nd
    expected_frequency: ...
    anomaly_detected: yes/no
```

Sign rules:
- Annotated tags preferred over lightweight
- Signed tags for security-sensitive/OSS repos
- Release notes should reference issue/PR numbers

## Upgrade: Cross-Repo Consistency

When user manages multiple repos:

```yaml
cross_repo_rules:
  - same_org_standard_config: compare protection rules across org repos
  - shared_workflow_consistency: actions/workflows alignment
  - cross_repo_dependencies: submodule/subtree usage audited
  - topic_standardization: topics/tags consistent across related repos
```

## Upgrade: Audit Trail

Every repo operation:

```yaml
repo_audit:
  timestamp: ...
  operation: clone | create | fork | delete | archive | settings_change
  repo: ...
  actor: ...
  parameters: {...}
  confirmation: user_approved | automated_safe | system
```

## Upgrade: Risk Assessment

For each repo:

```yaml
repo_risk:
  visibility: public|private|internal
  has_secrets_in_history: yes/no  # check git history for accidentally committed secrets
  default_branch_protected: yes/no
  ci_cd_enabled: yes/no
  dcoa_enabled: yes/no  # dependabot, security advisories
  orphaned: yes/no  # no recent commits
  stale_dependencies: yes/no
  risk_score: 1-10
  recommended_actions: [...]
```

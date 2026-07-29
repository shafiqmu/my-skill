---
name: plan
description: >
  Upgraded planning as executable research-driven roadmap. Replaces squishy planning
  with structured decomposition, assumption testing, dependency mapping, risk scoring,
  and reversibility analysis. Every plan is research-backed, traceable to evidence,
  and reviewable before execution.
category: research
tags:
  - planning
  - roadmap
  - project-management
  - decomposition
  - risk-analysis
tools:
  - read_file
  - write_file
  - terminal
  - execute_code
  - web_search
  - web_extract
  - deep-reasoning
  - llm-wiki
  - arxiv
  - openscience
---

# Plan — Upgraded Research Protocol for Actionable Planning

Skill ini tidak lagi hanya "tulis rencana markdown". Ia adalah siklus perencanaan
yang:
- Menggunakan `deep-reasoning` untuk decomposisi masalah
- Membuat roadmap berbasis bukti, bukan asumsi
- Menandai asumsi berisiko tinggi dengan falsifier
- Menghitung dependency graph + critical path
- Menyediakan rollback triggers + exit criteria
- Menyimpan hasilnya di `.hermes/plans/` dengan provenance

## When This Skill Activates

Use when the user:
- asks to plan, design, roadmap, architect, break down a task
- needs to decompose a complex problem into executable steps
- wants to identify risks and dependencies before executing
- needs a plan that is itself a hypothesis to be tested
- asks: "gimana caranya...", "rencananya apa...", "langkah-langkah..."

## Upgrade: Planning Protocol v2

### Phase 0 — Frame Alignment
Before decomposition, establish:
- **Desired end state** in opsional measurable terms
- **Constraints**: time, budget, tech, regulation, ethics
- **Non-goals**: things explicitly out of scope
- **Stakeholders and failure modes**: who is hurt if this goes wrong

### Phase 1 — Deep Decomposition with Evidence

Use `deep-reasoning` Phase 1 directly:
- Sub-question decomposition
- Premise declaration: what is assumed vs what must be verified
- Frame challenge: reframe to find simpler path

Output: structured problem tree with nodes tagged:
- `verified` — supported by evidence
- `assumed` — reasonable but unverified
- `unknown` — active research needed

### Phase 2 — Option Space Generation

Generate ≥3 distinct approaches:
- **Conservative**: low risk, minimal change, proven path
- **Balanced**: moderate risk, best tradeoffs
- **Ambitious**: high risk, high reward, novel approach

For each approach, score on:
- Expected effort (person-days)
- Confidence of success
- Reversibility
- First-mover advantage vs follow-the-leader

### Phase 3 — Dependency & Critical Path

Build dependency graph and identify:
- Blockers: tasks that gate everything downstream
- Parallel tracks: tasks that can run simultaneously
- Critical path: longest dependency chain
- Key person/skill dependencies

### Phase 4 — Risk Register + Falsifiers

For each risky task:

```yaml
risk:
  task: ...
  assumption: ...
  probability: low | medium | high
  impact: low | medium | high | existential
  falsifier: "[specific evidence that invalidates this path]"
  mitigation: ...
  rollback_trigger: "[condition that forces retreat]"
  rollback_action: ...
```

Rules:
- High-impact + high-probability risks must have explicit rollback triggers
- Any assumption labeled as `plausible` that gates the critical path becomes a pre-flight verification task

### Phase 5 — Sequencing & Milestones

Convert to execution plan:

```yaml
milestone:
  id: M-001
  name: ...
  tasks:
    - id: T-001
      title: ...
      deliverable: ...
      acceptance_test: ...
      estimated_duration: ...
      dependencies: [T-000]
      risks: [...]
      verification_method: ...
```

### Phase 6 — Evidence Appendices

Every plan references:
- Sources consulted (`web_search` queries, `web_extract` URLs)
- Assumptions that became verified facts
- Assumptions still suspended and what would verify them

### Output Contract

```
# Plan: [Project/Goal Name]

## 0. Frame
- End state:
- Constraints:
- Non-goals:
- Stakeholders + failure modes:

## 1. Problem Tree
- Decomposition:
- Assumptions (verified / assumed / unknown):

## 2. Option Comparison
| Approach | Effort | Confidence | Risk | Reversibility | Notes |
|---|---|---|---|---|---|
| A | ... | ... | ... | ... | ... |
| B | ... | ... | ... | ... | ... |

Selected: [A/B/C] — rationale

## 3. Dependency Graph
- Critical path:
- Blockers:
- Parallel tracks:

## 4. Risk Register
| ID | Task | Risk | P | I | Falsifier | Mitigation | Rollback trigger | Rollback action |
|---|---|---|---|---|---|---|---|---|
| ... | ... | ... | ... | ... | ... | ... | ... | ... |

## 5. Milestone Plan
| Milestone | Task | Deliverable | Acceptance test | Depends on | Duration | Risks |
|---|---|---|---|---|---|---|
| M-001 | T-001 | ... | ... | ... | ... | ... |

## 6. Evidence Sources
| Query/URL | Used for | Finding |
|---|---|---|
| ... | ... | ... |

## 7. Executable Script
[optional] A `run.sh` or script that can execute the plan with
checkpoint and rollback hooks.
```

## Upgraded Behaviors

- Plans are stored under `.hermes/plans/<slug>-YYYYMMDD.md`
- Every plan has a "review before execution" gate unless user explicitly waives
- Plans referencing external data include retrieval dates
- Plans with >3 concurrent parallel tracks get a Gantt-style dependency map
- Plans for non-trivial projects include a "kill criteria" section:
  conditions under which execution should stop

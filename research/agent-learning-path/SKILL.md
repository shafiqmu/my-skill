---
name: agent-learning-path
description: "Structured agent engineering curriculum: filtered reading paths from masamasa59/ai-agent-papers, implementation checklists, gap fillers, and hands-on exercises for building/deploying agents with Hermes and cua-driver."
version: 1.0.0
author: Hermes Agent
---

# Agent Learning Path

Fill the gap between "paper collection" and "working agent". This skill turns
`masamasa59/ai-agent-papers` into an actionable engineering curriculum.

## Source Material

Primary source: https://github.com/masamasa59/ai-agent-papers
Categories used:
- agent-frameworks
- capability-papers (tool-use, planning, memory, reasoning, self-evolution)
- application-papers (gui-agents, web-agents, software-agents)
- lectures/2025_trend.md

## Learning Lanes

Pick one primary lane + one secondary lane.

| Lane | Focus | Primary repo category |
|------|-------|----------------------|
| **A. Desktop/GUI Automation** | Build agents that control local apps via cua-driver | capability-papers/tool-use, application-papers/gui-agents |
| **B. Deep Research Agent** | Long-running research with planning + memory | capability-papers/planning, memory, search; application-papers/research-agents |
| **C. Code/Software Agent** | Autonomous coding, debugging, repo work | application-papers/software-agents, capability-papers/self-correction |
| **D. Multi-Agent Orchestrator** | Specialized agents coordinated by orchestrator | agent-frameworks/multi-agents, capability-papers/self-evolution |

## Phase 1 — Foundational (Week 1-2)

Goal: Understand what an agent really is, beyond buzzwords.

### Required Reading

1. **Survey**: "A Survey on AI Agents" — pick any recent survey from repo's agent-frameworks
2. **Architecture**: Single-agent vs multi-agent — read both sections in `agent-framework.md`
3. **Tool Use**: "Tool Use in Large Language Models" — from capability-papers/tool-use.md
4. **Memory**: "Memory in the Age of AI Agents: A Survey" — from repo's 2025 highlights

### Hands-On

- Build 1 minimal Hermes agent that: receives task → searches web → writes summary to file
- No cua-driver needed yet. Just Hermes core + web_search + read_file/write_file

### Verification

Can you explain, in 3 sentences, the difference between:
- A tool-using agent
- A planning agent
- A memory-augmented agent

## Phase 2 — Domain Specialization (Week 3-4)

Choose based on your lane.

### Lane A: GUI/Desktop Agents

**Reading order:**
1. `application-papers/digital-agents.md` → GUI Agents section only
2. `capability-papers/tool-use.md` → focus on UI interaction papers
3. `capability-papers/perception.md` → screen understanding (relevant for cua-driver)
4. Find 1 paper specifically about computer control (e.g., CogAgent, ScreenAgent)

**Hands-On:**
- Use cua-driver's `launch_app`, `click`, `type_text` via Hermes to automate 1 simple task
- Example: open Notepad, type a sentence, save file
- Log each action, screenshot each step

### Lane B: Deep Research Agent

**Reading order:**
1. `capability-papers/planning.md` → focus on task decomposition
2. `capability-papers/memory.md` → external memory patterns
3. `capability-papers/search.md` → agentic search vs RAG
4. Read: "How Far Are We from Genuinely Useful Deep Research Agents?" (from repo highlights)

**Hands-On:**
- Build a research loop: Hermes receives topic → fans out 3 web searches → synthesizes into markdown
- Implement file-based memory: save findings to `~/.hermes/research/<topic>.md`
- Add retrieval: before new search, check if topic already researched

### Lane C: Software/Code Agent

**Reading order:**
1. `application-papers/software-agents.md` → full section
2. `capability-papers/self-correction.md` → debugging loops
3. `capability-papers/evaluation.md` → how to benchmark your agent
4. GitHub Copilot agent papers (from awesome-copilot repo)

**Hands-On:**
- Give Hermes a repo path and task: "Read README, identify 1 bug, propose fix"
- Implement review step: after code write, have Hermes read it back and critique

### Lane D: Multi-Agent Orchestrator

**Reading order:**
1. `agent-frameworks/agent-framework.md` → Multi-Agents section
2. `capability-papers/self-evolution.md` → learning from experience
3. `agent-frameworks/agent-ops.md` → observability + production
4. Read: "Towards a Science of Scaling Agent Systems" (from repo highlights)

**Hands-On:**
- Spawn 2 Hermes instances with different roles via `delegate_task`
- Example: instance 1 = researcher, instance 2 = writer
- Orchestrator (you) merges outputs

## Phase 3 — Advanced Integration (Week 5-6)

Goal: Combine multiple capabilities into one system.

### Reading Order

1. `capability-papers/reasoning.md` → chain-of-thought, tree-of-thought, self-consistency
2. `capability-papers/ideation.md` → brainstorming + selection
3. `capability-papers/safety.md` → guardrails for production
4. Read: "Measuring Agents in Production" (from repo highlights)

### Hands-On Project

Pick one:

**A. Autonomous Researcher**
- Input: research topic
- Output: cited markdown report
- Uses: planning → search → extract → verify → synthesize → save

**B. Desktop Automation Agent**
- Input: "Register me on site X"
- Uses: browser/desktop control → form filling → screenshot verification

**C. Code Review Agent**
- Input: git diff
- Output: review comments + severity scores
- Uses: read_file → reasoning → write_file → self-critique

## Gap Fillers (Papers We Should Add)

These are missing from the repo but critical for your use case:

1. **Computer Control Agents**: CogAgent, ScreenAgent, OS-Copilot, AppAgent
2. **GUI Grounding**: papers about element detection from screenshots
3. **Agent Safety/Guardrails**: refusal tuning, action verification, human-in-the-loop
4. **Latent Space Planning**: HRM/TRM-style hierarchical planning for long tasks
5. **Trajectory Optimization**: reinforcement learning for tool sequences
6. **Memory-Activated Retrieval**: which memories to load when, and when to write them

## Paper-to-Practice Translation

For each paper you read, fill this template:

```
Paper: [Title]
Core idea: [1 sentence]
Key insight: [bullet]
Code available: [yes/no + link]
Adaptation to Hermes: [how would you implement this today?]
Priority: [P0 foundational / P1 useful / P2 nice-to-have]
```

## Implementation Sprint Template

When you want to implement a paper's idea fast:

```
Sprint goal: [1 sentence]
Related papers: [2-3 papers]
Tools needed: [Hermes tools, external libs]
Success criterion: [measurable]
Time box: [hours/days]
Step 1: [specific]
Step 2: [specific]
Step 3: [verify + log result]
```

## Verification Checklist

Before declaring a capability learned:

- [ ] Can explain the core concept without jargon
- [ ] Can identify the paper's limitation
- [ ] Can implement a minimal version in <1 hour
- [ ] Can compare 2 papers in same subfield and say which is stronger

## Maintenance

Update this skill when:
- New seminal papers appear (especially in tool-use, planning, GUI agents)
- You discover new Hermes capabilities that map to new papers
- You complete a hands-on project and want to capture lessons learned

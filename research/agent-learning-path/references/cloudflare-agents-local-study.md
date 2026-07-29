# cloudflare/agents — Local Study Notes

Repo path: C:\Users\Pongo\Desktop\cloudflare-agents
Source: https://github.com/cloudflare/agents
License: MIT

## Install Notes
- Tooling: pnpm@11.9.0, Node 22+
- Install command from repo root: pnpm install --no-frozen-lockfile --ignore-scripts
- Full build requires Windows postinstall binaries which may fail on Windows. For study-only use, source reading is enough without build.

## Relevance to Learning Lanes
- Lane A — inspect examples/mcp and examples/playground for browser/MCP tool orchestration patterns applicable to cua-driver workflows.
- Lane B — review packages/agents/src/tests/ for prompts, state machines, recovery flows.
- Lane C — study packages/codemode/ and packages/shell/ for sandboxed execution patterns.
- Lane D — study workspace orchestration patterns in AGENTS.md; compare with delegate_task model.

## High-Value Directories
- packages/agents/AGENTS.md — core SDK architecture and exports
- packages/ai-chat/ — higher-level chat agent
- examples/playground/ — React + Vite demo with all SDK features
- examples/mcp/ — MCP server example
- guides/human-in-the-loop/ — human-in-the-loop patterns
- design/ — architecture decision records

## Study Exercise
Translate 1 pattern from this repo into a Hermes-side implementation and log result in agent-learning-path sprint template.

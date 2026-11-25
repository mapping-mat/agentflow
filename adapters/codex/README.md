# Codex adapter: suggested v0.1 usage

- In this standalone scaffold, Codex reads skill folders under `.agents/skills/` and custom subagent TOML files under `.codex/agents/`.
- The main Codex conversation can exercise Visionary, Experience Designer, Architect, Planner, Orchestrator and Adjudicator as separate **functions**. This does not mechanically isolate those contexts.
- `af-tactician`, `af-tester` and `af-critic` also have optional custom agent definitions.
- `AGENTS.md` is concise policy; it does not replace approval controls.
- **Nothing here installs itself into another repo.** For a pilot, copy only reviewed files, inspect `.codex/config.toml` for conflicts, and establish a separate worktree / permissions policy.
- Skills and subagents are conventions, not security sandbox settings. A custom agent inherits parent permissions and available MCP servers.
- Before enablement: inspect current version of Codex IDE multi-agent support and configure permitted shell/file/network access outside these instructions.

Docs: https://developers.openai.com/codex/subagents and https://developers.openai.com/codex/skills

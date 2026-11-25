# Codex adapter — v0.2 guided bootstrap

The simplest installation is a generated `.agentflow/` folder plus a carefully merged root `AGENTS.md`; see `bootstrap/README.md`. Codex uses root instructions to locate the Conductor, reads role procedures from `.agentflow/roles/`, and stores mode in `.agentflow/state.json`. **Only explicit developer activation** enables guided workflow mode.

This baseline does not register native skill directories or custom subagents; they require discovered paths `.agents/skills/` and `.codex/agents/`. Optionally expose the canonical role files there through a separately reviewed installation procedure (copy or link as appropriate to platform). Do not overwrite other custom agents/skills or `.codex/config.toml`.

The three profiles in this source repository are optional, not required for v0.2 Conductor UX. A main agent using role instructions is not an independently isolated Tester or Adjudicator. Codex subagents inherit parent permissions; configure runtime sandbox, tools, branches, cost and approval controls separately.

Validate actual VS Code extension behavior and session continuity before pilot. Root instruction files do not start background services.

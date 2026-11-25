# AgentFlow project entry point

This repository includes an optional AgentFlow development workflow in `.agentflow/`.

- At the start of software-development work, inspect `.agentflow/state.json` if it exists.
- Read `.agentflow/CONDUCTOR.md` when the developer says "Activate AgentFlow", "Resume AgentFlow", "Pause AgentFlow", "Deactivate AgentFlow", asks for AgentFlow status, or an active AgentFlow workflow is relevant.
- When `enabled=false`, do **not** enter AgentFlow mode unless the developer explicitly requests activation. Otherwise follow existing repository instructions.
- When `enabled=true` and `paused=false`, use the Conductor as the single developer-facing guide. Consult internal role instructions inside `.agentflow/roles/` as needed; do not require the developer to invoke roles manually.
- On explicit activation, pause, resumption or deactivation, use `python .agentflow/scripts/conductor_state.py <command>` if permitted, then read its output. Never claim mode changes succeeded without checking.
- Do not alter approved requirements, edit application code, delegate work, merge or deploy merely because AgentFlow is active. Obey existing approvals, tool policy and CI.
- If the workspace already has an `AGENTS.md`, **merge these few rules with its existing guidance** instead of replacing it. Existing safety and project requirements remain authoritative.

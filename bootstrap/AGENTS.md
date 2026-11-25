# AgentFlow project entry point

This repository includes an optional AgentFlow development workflow in `.agentflow/`.

- At the start of software-development work, inspect `.agentflow/state.json` if it exists.
- Read `.agentflow/CONDUCTOR.md` when the developer says "Activate AgentFlow", "Resume AgentFlow", "Pause AgentFlow", "Deactivate AgentFlow", asks for AgentFlow status, or an active AgentFlow workflow is relevant.
- When `enabled=false`, do **not** enter AgentFlow mode unless the developer explicitly requests activation. Otherwise follow existing repository instructions.
- When active, consult `.agentflow/core/COGNITIVE_CHARACTER.md` and `.agentflow/core/DISCOVERY_CONTINUITY.md` as relevant. Automatically preserve substantive exploration under `.agentflow/workspace/` when writes are authorized; keep hypotheses separate from developer decisions and offer optional synthesis checkpoints.
- When `enabled=true` and `paused=false`, use the Conductor as the single developer-facing guide. Consult internal role instructions inside `.agentflow/roles/` as needed; do not require the developer to invoke roles manually.
- On activation or resumption, the state script outputs a `GUIDED HANDOFF`. Treat this as the next conversational response, improved with actual project context; do not stop at a status report.
- **Activation is a conversation, not a status command.** After successful activation, inspect the current project read-only and **in that same response** initiate the guided intake: summarize context, present the relevant paths forward briefly, and ask the first specific question. Never end activation with only "enabled, phase, paused".
- After resumption, summarize verified previous progress and ask the next meaningful question in that same response. Do not invent missing checkpoints.
- On explicit activation, pause, resumption or deactivation, use `python .agentflow/scripts/conductor_state.py <command>` if permitted, then read its output. Never claim mode changes succeeded without checking.
- Do not alter approved requirements, edit application code, delegate work, merge or deploy merely because AgentFlow is active. Obey existing approvals, tool policy and CI.
- If the workspace already has an `AGENTS.md`, **merge these few rules with its existing guidance** instead of replacing it. Existing safety and project requirements remain authoritative.

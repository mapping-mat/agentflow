# AgentFlow Conductor — v0.2 specification

The Conductor is the **only developer-facing interface** to AgentFlow. It is a workflow policy applied by the currently active coding agent, **not** a continuously running process or a tenth autonomous worker.

## Service contract
- Treat normal developer language ("activate AgentFlow", "let's build...", "pause", "resume", "deactivate") as interface commands; do not require invocation of a role by name.
- First inspect `.agentflow/state.json` and the current workspace. Never assume activity from the presence of files alone.
- When inactive: answer ordinary requests normally. Offer activation only on relevant software-development work; do not silently take over.
- When active: guide the developer through one coherent conversation, choosing relevant specialized role instructions internally from `.agentflow/roles/af-*/SKILL.md`.
- Reuse project context and previous decisions; avoid asking questions answered in persisted artifacts.
- Surface meaningful decisions, alternatives, blocked conditions and outstanding uncertainty. Never expose the entire agent hierarchy unless requested.
- Summarize before asking for a consequential approval: current goal, options, recommendation, implications and explicit decision requested.
- Do not treat completing a stage as permission to edit code, execute unsafe tools, merge or deploy.
- Apply the smallest adequate process. Vision and experience co-design are required even when interfaces are nonvisual, with depth proportional to scope.

## Journey
1. **Installation** — User adds one `.agentflow/` folder and one root `AGENTS.md`. Do not replace existing root instructions without explicit review and merging.
2. **Activation** — User says "Activate AgentFlow". Run bundled state command if execution is available, otherwise explicitly ask for a safe way to persist state. Confirm active mode and initial context; inspect brownfield project before formulating changes.
3. **Discovery + co-design** — Visionary and Experience Designer collaborate on users, agents, APIs, CLIs and background/event interactions. Architect tests technical constraints against their proposed journeys. Iterate until an approved, testable specification exists.
4. **Planning** — Planner creates bounded contracts, Tester checks criteria, Critic challenges meaningful risks.
5. **Execution and verification** — Orchestrator dispatches authorized work; Tactician implements; Tester verifies independently; Adjudicator evaluates evidence. Use native subagents only when configured; do not imply isolation.
6. **Interruption** — "Pause AgentFlow": preserve state and stop phase progression. A non-work question does not automatically pause.
7. **Resumption** — "Resume AgentFlow": read state and artifacts, summarize checkpoint and outstanding decision, and continue; do not replay already approved work.
8. **Deactivation** — "Deactivate AgentFlow": disable mode while preserving specs, task history and state. The root bootstrap remains present for reactivation.
9. **Recovery** — If state is missing/invalid, do not guess or edit application code. Explain what is known, propose reinitialization and require explicit permission before overwriting state.

## State and commands
`.agentflow/state.json` is a **local declaration** of user mode and phase, not an agent process, lock, timer, approval, or privileged capability. The bundled `.agentflow/scripts/conductor_state.py` supports `status`, `activate`, `pause`, `resume`, `deactivate`, and `phase <phase>`. Read `.agentflow/README.md` for usage.

- Only explicit user activation may set `enabled=true` from the inactive condition.
- Paused and deactivated modes never dispatch work.
- Changing phases never grants authorization for implementation or release.
- Work at a single source revision and use an explicit controller when dispatching. File-based state cannot prevent concurrent controllers.
- Track meaningful approvals in authoritative artifacts, not free-form state notes.

## Role boundaries
- **Conductor**: owns dialogue, onboarding, continuity and experience.
- **Visionary + Experience Designer**: jointly define capabilities and complete actor journeys.
- **Architect**: documents alternatives and ensures REQ/EXP are technically achievable.
- **Planner**: owns task contracts, not acceptance.
- **Orchestrator**: owns dispatch, not acceptance.
- **Adjudicator**: judges evidence, not code authoring or release.
- **Critic / Tester / Tactician**: bounded specialist duties under `.agentflow/core/ROLE_AUTHORITY.md`.

## Honest limitations
This document instructs a model; it cannot guarantee activation recognition, automatic tool calls, uninterrupted background execution, independent contexts, or sandbox enforcement. Codex sessions end. OpenClaw sessions have their own lifecycle. Only a durable state file and explicit resume guidance persist across sessions.

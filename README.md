# AgentFlow v0.2 — experience-first Conductor prototype

**Status:** design-stage and testable local bootstrap; not a continuously running or independently verified autonomous development system.

AgentFlow is a portable, contract-first, experience-driven and evidence-driven engineering methodology. Codex inside VS Code is the initial guided runtime, OpenClaw a secondary target, and tool-independent orchestration a long-term goal.

## The developer-facing principle
**One AgentFlow, not nine manually invoked specialists.** The Conductor guides discovery, experience design, architecture, planning, implementation and verification. The Experience Designer encompasses GUI, CLI, API, SDK, conversational and agent-first interaction flows.

## Build a copyable bootstrap
```bash
python scripts/build_bundle.py --output ./dist/agentflow-bundle
python -m unittest discover -s tests -v
python scripts/validate.py --self-test
```
The distribution has exactly `AGENTS.md` and `.agentflow/` at its root. Copy `.agentflow/` into a target repository and copy or carefully merge the root `AGENTS.md`. **Do not overwrite existing project guidance.** No user repository is modified by the builder.

In a Codex session say **"Activate AgentFlow"**. Later use "Pause AgentFlow", "Resume AgentFlow", or "Deactivate AgentFlow". State is persisted in `.agentflow/state.json`; this is *not* background execution or a permission boundary.

See `core/CONDUCTOR.md`, `core/CONDUCTOR_EXPERIENCE.md` and `docs/V0_2_CONDUCTOR_DESIGN.md`.

## Source layout
- `.agents/skills/`: nine canonical, role-specific skills.
- `.codex/agents/`: optional native Codex worker/tester/critic profiles.
- `bootstrap/`: root instructions for zero-install, two-entry distribution.
- `core/`: portable role authority, experience standard, lifecycle, contracts and templates.
- `scripts/build_bundle.py`: creates a deployable copy without touching application repositories.
- `scripts/conductor_state.py`: validates and persists activation, pause, resume, deactivation and phase.
- `tests/`: contract and bootstrap tests.
- `adapters/`: optional platform-native enhancements, not the core source of truth.

## Critical limitations
Native subagents are not automatically installed by copying only the two root entries. Prompts are not enforcement. AgentFlow needs actual Codex and OpenClaw tests; task evidence is not cryptographically verified; file-based controller declarations are not locks; no automatic merge, deployment or privileged tool execution is authorized.

# v0.2 — experience-first Conductor design proposal

## Decision
Prefer **one entry point, one framework folder, one active guided workflow** over making developers manually invoke nine specialist roles. Preserve all nine roles as portable procedures.

## Distribution contract
`python scripts/build_bundle.py --output <new-directory>` produces only:
```text
AGENTS.md
.agentflow/
  CONDUCTOR.md
  CONDUCTOR_EXPERIENCE.md
  README.md
  state.json
  roles/af-*/SKILL.md
  core/...
  scripts/conductor_state.py
```
The source repo has `core/`, `.agents/skills/` and tests; generated distribution is an intentionally different, copyable form. No existing project repo is modified by the build.

## Invocation
1. Root `AGENTS.md` always presents lightweight bootstrap guidance.
2. A user says "Activate AgentFlow"; main coding assistant reads `CONDUCTOR.md`, persists `state.json`, inspects project context read-only, **then asks the first relevant intake question in the same response**. Status-only replies violate EXP-AF-011.
3. Conductor loads role instructions as needed; roles are not required to be discoverable as native skills in the zero-install baseline.
4. Developer can pause/resume/deactivate conversationally; state utility has explicit commands for deterministic persistence.

## Boundary and tradeoff
**This design sacrifices native tool and subagent auto-discovery in exchange for two-file-system-entry install.** A Codex adapter may later expose the same roles in `.agents/skills/` and subagents in `.codex/agents/` after a separate reviewed setup step. Do not duplicate or fork role logic in adapters.

AgentFlow is not always running. "Active" means the repository's instruction-guided workflow will be consulted on subsequent relevant sessions. No background process, scheduler, reliable triggers, sandbox or task lock is installed.

## Experience Designer is upstream, downstream and reflexive
Visionary, Experience Designer, and Architect must iterate as a triad. Experience requirements include GUI, CLI, API, SDK, conversational and agent-first interactions. The Conductor itself must satisfy `core/CONDUCTOR_EXPERIENCE.md`; the main assistant should challenge usability before requesting developers to operate internal roles.

## Risks and exit gates
- Prompt compliance is not guaranteed by state. Test actual VS Code/Codex activation and behavior.
- An existing root `AGENTS.md` requires merge, not overwrite.
- State persistence is local; concurrent Codex/OpenClaw controllers require a real lock before shared execution.
- Reject fake proof; existing contract validator remains intentionally partial.
- Run `python -m unittest discover -s tests -v` and `python scripts/validate.py --self-test`.
- Gate approval on a scripted walkthrough and developer acceptance; do not call this autonomous orchestration.

The builder rewrites installed skill references from `core/` to `.agentflow/core/` to retain their meaning outside the source repository.

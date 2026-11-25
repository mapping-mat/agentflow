# AgentFlow v0.1 — methodology scaffold

**Status: pre-pilot scaffold, not an autonomous development system.** No installation into another repository, external tool configuration, or deployment has been performed.

AgentFlow is a portable, contract-first, evidence-driven software development methodology. The core is platform independent; Codex (VS Code) is the first intended execution adapter and OpenClaw is a secondary adapter.

## The experience designer is not a GUI-only role
The `af-experience-designer` skill covers every software interaction surface: web/mobile/desktop UI, CLI, API, SDK, conversation, agent-first tool use, autonomous background workflows and human-in-the-loop operations. Projects without GUIs still require an experience specification for their callers. Review `core/EXPERIENCE_STANDARD.md` and `core/templates/experience.md`.

## Quick start (without touching another repository)
1. Open this scaffold as its own folder in VS Code with Codex, or simply read `core/PRINCIPLES.md` and `core/LIFECYCLE.md`.
2. Try a *paper exercise*: describe a hypothetical software change, invoke `af-visionary`, then `af-experience-designer`, then `af-architect` on the example. Do not modify a real repo.
3. Read `docs/PRE_PILOT_CHECKLIST.md` and `docs/DECISIONS_TO_RESOLVE.md` before enabling implementation agents.
4. Run `python scripts/validate.py --self-test` to validate included sample task, evidence and decision contracts.
5. For later adoption, copy `.agents/skills/`, chosen `.codex/agents/` files and project guidance into a target repo only after review. `adapters/codex/README.md` explains a conservative path; `adapters/openclaw/README.md` explains a later port.

## Repository map
- `.agents/skills/`: nine independent Agent Skills with reusable procedures.
- `.codex/agents/`: optional Codex worker, tester and critic subagent definitions. They are NOT auto-invoked merely by existing.
- `core/`: authority model, lifecycle, experience standard, schemas and authoring templates.
- `examples/`: fictional, non-project task/evidence/decision data to exercise the validators.
- `scripts/`: dependency-free contract validation and local tests.
- `adapters/`: platform integration notes; no secrets or automatic installation scripts.

## Non-goals in v0.1
- No autonomous cross-platform orchestration runtime or distributed locks.
- No automatic merge, push, deploy, credential access, or privilege management.
- No claim that separate subagents are security isolation.
- No claim that JSON schema shape equals behavioral correctness.

## Suggested study
Start by evaluating the **experience-design handoff** on a hypothetical API-plus-agent interface. Challenge whether the experience contract actually influences architecture and testing. Then experiment with one bounded task in a disposable repository before choosing a real pilot.

**Experience guardrail:** Every task must declare `experience_impact` with a reason. Tasks changing an interaction must reference one or more EXP identifiers; the offline validator checks this invariant.

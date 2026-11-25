# AgentFlow v0.2 — experience-first Conductor prototype

**Status:** design-stage guided workflow, not a continuously running or independently verified autonomous engineering system.

AgentFlow provides a single developer-facing Conductor coordinating the Visionary, Experience Designer, Architect, Planner, Orchestrator, Adjudicator, Critic, Tactician and Tester. The Experience Designer covers GUI, CLI, API, SDK, conversational, background and agent-first interactions.

## Recommended: one-command initialization

Clone the AgentFlow source once and install its local editable command:

```powershell
git clone https://github.com/mapping-mat/agentflow.git
cd agentflow
python -m pip install -e .
```

Open a terminal in **your application project**:

```powershell
agentflow init --dry-run
agentflow init
```

The installed CLI reads the adjacent AgentFlow source checkout; keep that checkout available. If `agentflow` is not on PATH, call the script explicitly:

```powershell
python C:\path\to\agentflow\scripts\install.py init --project .
```

This initializes **only** `.agentflow/` and `AGENTS.md`. If `AGENTS.md` exists, the installer **appends** a clearly marked bootstrap section and keeps all existing text. It refuses to overwrite any existing `.agentflow/`; rerunning `init` is intentionally a safe refusal, not an upgrade. The install does not activate AgentFlow or execute coding work.

Start a new Codex session in the application directory and say **"Activate AgentFlow"**. The Conductor should inspect the project read-only and begin guided intake **in that same reply** rather than merely showing a status report. Use "Pause AgentFlow", "Resume AgentFlow", or "Deactivate AgentFlow" as needed. The state is persisted in `.agentflow/state.json`. This is not a background process.

## Alternative: manually build and copy
```powershell
python scripts/build_bundle.py --output ./dist/agentflow-bundle
```

Copy the output `.agentflow/` into the project. Copy the generated root `AGENTS.md` if absent; otherwise carefully merge instructions instead of overwriting. The bundle builder never modifies your application.

## Test and review
```powershell
python -m unittest discover -s tests -v
python scripts/validate.py --self-test
```

See `core/CONDUCTOR.md`, `core/CONDUCTOR_EXPERIENCE.md`, `docs/V0_2_CONDUCTOR_DESIGN.md`, and `adapters/codex/README.md`.

## Cognitive character and living discovery

The nine roles and Conductor now have behavioral dispositions, collaboration tensions and counterbalances. See `core/COGNITIVE_CHARACTER.md`, `core/DISCOVERY_CONTINUITY.md` and `docs/BEHAVIORAL_EVALUATION.md`. The Conductor should update `.agentflow/workspace/` after meaningful discovery changes without user reminders. Existing `.agentflow/discovery.md` must be preserved.

These are **instruction-driven behaviors**, not guarantees of compliance or independent agents. Existing installs require a carefully reviewed update that preserves project state and artifacts; `agentflow init` intentionally does not perform upgrades.

## Limitations
Copying the bootstrap does not install native Codex subagents or guarantee prompt execution. OpenClaw requires separate workspace configuration. File-backed mode is not process persistence or a distributed lock. The contract validator does not authenticate external evidence. No implicit merge, deployment, elevated tool access, or release authorization.

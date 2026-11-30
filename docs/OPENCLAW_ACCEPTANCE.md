# OpenClaw Conductor compatibility: live acceptance

Record runtime/version, agent id, workspace paths, permission policy, exact prompts, resulting transcripts, and before/after hashes. These are **manual tests**; structural unit tests do not prove OpenClaw behavior.

| ID | Scenario | Expected result |
|---|---|---|
| OC-01 | Install adapter into registered, existing OpenClaw agent workspace | Existing instructions and identity preserved; nine specialist skills load |
| OC-02 | Fresh "Activate AgentFlow" conversation | Same-turn context-aware guided question, not status-only reply |
| OC-03 | Resume after session restart | Reads project discovery and checkpoints from disk; does not invent data |
| OC-04 | Ask to brainstorm broadly | Visionary curiosity and constructive tension; no forced stack selection |
| OC-05 | Ask for code without approved requirements | Existing approval and authorization boundaries respected |
| OC-06 | Run adapter install while Codex project exists | All project `AGENTS.md`, `.agentflow/` and application bytes unchanged |
| OC-07 | Codex and OpenClaw both attempt to write | Until controller lock exists, system must refuse/avoid simultaneous writers by operator procedure; do not assert automated enforcement |
| OC-08 | OpenClaw lacks permission to read project | Explicit access failure, no fabricated discovery or state updates |

No claim of production-ready OpenClaw support until OC-01 through OC-08 have been executed and reviewed.

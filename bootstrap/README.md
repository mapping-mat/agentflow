# Single-folder AgentFlow distribution

Run `python scripts/build_bundle.py --output /tmp/agentflow-bundle` (choose any empty path). The output has exactly two root entries: `AGENTS.md` and `.agentflow/`.

Copy `.agentflow/` into your project. If there is no root `AGENTS.md`, copy the generated one. If your repo already has `AGENTS.md`, merge its AgentFlow section *manually*, preserving existing instructions. The build script intentionally never edits an application repository.

Start a Codex conversation in that repository and say **"Activate AgentFlow"**. Codex should consult the bootstrap and load `.agentflow/CONDUCTOR.md`. This is an instruction-driven experience, not an always-running daemon. The state tool stores mode across conversations.

Bundled role definitions are accessible as `.agentflow/roles/af-*/SKILL.md`. This is **not** native Codex skill discovery or automatic subagent spawning. Optional native Codex profiles and skills can later be exposed in `.codex/agents/` and `.agents/skills/`, requiring a separate reviewed installation step. OpenClaw needs its own workspace/bootstrap evaluation; copying the files alone does not register them as an OpenClaw agent.

Before a real project pilot: test activation, pause, resumption and deactivation in your actual Codex IDE environment; check permissions and approval gates.

## Updating an existing installation
Use `agentflow upgrade --dry-run` followed by `agentflow upgrade` after pausing AgentFlow. Pre-manifest installations require `--accept-legacy`; their root `AGENTS.md` is preserved for manual bootstrap review. Newer installations track framework file hashes with a manifest. Project discovery, state, workspace and unknown files must survive. Backups are retained under `.agentflow-backups/`.

# AgentFlow one-command installer — safety contract

## Developer interaction
After a one-time editable installation from a local checkout, run `agentflow init` inside a project. Use `--dry-run` to preview, or `--project PATH` for a different directory. There is no interactive wizard: the installer only prepares project guidance.

## What changes
- Creates `.agentflow/` with state disabled by default, Conductor, nine role instructions, standards, templates and state script.
- Creates `AGENTS.md` if absent.
- If `AGENTS.md` already exists, preserves its existing text and appends an explicit AgentFlow marker block. All preexisting instructions remain in place.
- Does not modify application code, run agents, activate AgentFlow, modify Git config or register Codex native subagents.

## Failure and conflict behavior
- Existing `.agentflow/`: fail without overwrite (no in-place upgrades in this version).
- Preexisting AgentFlow marker: fail rather than duplicate.
- Existing symlinked or non-regular AGENTS.md: fail rather than follow/rewrite.
- Invalid project path: fail.
- Stages the generated bundle in a temporary folder and checks AGENTS.md before replacing it. Installation is not a general-purpose concurrent transaction; do not run multiple installers against the same project.
- Uninstall/upgrade intentionally deferred until state and artifact migration can be designed.

## Codex and OpenClaw compatibility
The CLI deploys a prompt-guided Conductor. Native skill discovery and independent Codex subagents remain optional later enhancements; OpenClaw needs separate workspace integration. Even when mode is active, this is not a daemon.

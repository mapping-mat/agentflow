# Dedicated OpenClaw Conductor adapter (MVP)

This adapter provides **one OpenClaw Conductor per application project**. It is additive: Codex's `agentflow init` and `agentflow upgrade`, project `AGENTS.md`, project `.agentflow/`, and any application source files are untouched.

## Prerequisites
- Install AgentFlow into the application project using the existing `agentflow init` command.
- Install/configure OpenClaw separately, using the official CLI for the OpenClaw Gateway host.
- Choose a unique agent id and workspace for **this project**. The OpenClaw workspace must not be nested within the application repository.
- The OpenClaw agent must have reviewed filesystem access to the application project. A workspace path alone grants no access.
- Do not leave Codex and OpenClaw with simultaneous write access as active project controllers. The AgentFlow JSON state is not an exclusive lock.

## Registration (manual and explicit; NO implicit global configuration edits)

From the OpenClaw host, register the dedicated agent in its own workspace. Example:

```powershell
openclaw agents add agentflow-myproject --workspace "D:\PROJECTS\OpenClaw\agentflow-myproject" --non-interactive
```

The example assumes the path and OpenClaw CLI are accessible **on the Gateway host**. Adapt to your actual runtime/OS; remote OpenClaw may not have access to Windows drive paths.

Then preview and prepare the same workspace:

```powershell
agentflow openclaw prepare --project "D:\PROJECTS\MyProject" --workspace "D:\PROJECTS\OpenClaw\agentflow-myproject" --dry-run
agentflow openclaw prepare --project "D:\PROJECTS\MyProject" --workspace "D:\PROJECTS\OpenClaw\agentflow-myproject"
```

The adapter appends a marked block to OpenClaw's existing workspace `AGENTS.md` (or creates one if absent) and copies the nine specialist definitions into the agent's private `skills/`. It refuses duplicate installation, skill collisions, symlinks and nested paths, and does not modify OpenClaw's global config or attach any channels. Do not remove OpenClaw's existing `SOUL.md`, `IDENTITY.md` or bootstrap files.

Check registration using:

```powershell
openclaw agents list
```

Choose an existing authorized chat/channel route to this agent through OpenClaw's supported configuration flow. Review permissions, sandbox and tool availability separately. Do not automatically enable autonomous background execution, extra messaging accounts, or remote shell access.

## First test
1. Pause Codex and any other project writer; preserve existing discovery and state.
2. Start a conversation with the dedicated OpenClaw agent. Say "Activate AgentFlow".
3. Confirm it can read the project Conductor and existing `.agentflow/workspace/discovery.md`; it must not claim access if tools/sandbox prevent it.
4. Confirm an immediate guided question, correct decision-vs-hypothesis distinction, and no implementation without approval.
5. Confirm the project files and Codex instructions remain unchanged after adapter installation. Make deliberate user-approved changes only during active AgentFlow work.

## Constraints and follow-on engineering
- This is a **workspace preparation tool**, not full automatic OpenClaw registration. Registration, channel binding and tool policies are managed by the OpenClaw CLI/operator.
- Project state is still a declaration, **not** an enforced single-controller lease. Until a real lock exists, use one project writer at a time.
- Independent specialist subagent execution, isolation, evidence handoff and native OpenClaw routing are later releases. The skill perspectives here are not independently spawned agents.
- OpenClaw changes its CLI, permissions and workspace rules over time; validate on the deployed version before wider use.
- Workspace adapter updates are not yet supported automatically. Do not re-run prepare over an existing installation. Add a safe adapter-upgrade operation in a subsequent iteration.

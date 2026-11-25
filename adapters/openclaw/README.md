# OpenClaw adapter — v0.2 evaluation target

AgentFlow's portable core and Conductor can be used as a workspace instruction set after testing. OpenClaw loads workspace instructions and has its own skill roots; copying `.agentflow/` plus `AGENTS.md` into an **application repo** does not guarantee the OpenClaw agent is configured to use that repo as its workspace.

Use the same REQ, EXP, task and evidence contracts, but review the actual OpenClaw workspace, instructions, tool gating and skill discovery. Explicitly test activation/resume. Native skills would ordinarily be placed in configured `skills/` or `.agents/skills/`, not implicitly discovered under `.agentflow/roles/`.

Never run a second controller against the same task queue without real synchronization. State JSON is not a distributed lock. Workspace access is not a sandbox or authorization mechanism. An OpenClaw session is not an always-running software delivery agent by virtue of these instructions.

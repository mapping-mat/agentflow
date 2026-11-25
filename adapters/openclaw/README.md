# OpenClaw adapter: SECONDARY, not installed

OpenClaw can discover Agent Skills under an agent workspace `.agents/skills/`. In a future pilot, place or link the shared skills into the selected workspace, inspect skill precedence and allowlists, and map native subagent sessions to the same task/evidence contracts.

Do **not** assume OpenClaw and Codex have identical subagent permissions, session guarantees or isolation. Configure OpenClaw tool restrictions and sandbox policies independently; a workspace is not a sandbox.

OpenClaw may also coordinate a Codex harness instead of running a second independent Strategist. Avoid two controllers of the same task graph. v0.1 does not implement leases or a task broker.

Read first: https://docs.openclaw.ai/help/faq/skills-and-automation and https://docs.openclaw.ai/concepts/multi-agent

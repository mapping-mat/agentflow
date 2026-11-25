# Portability boundaries

Core artifacts MUST NOT assume a specific coding agent, model name, IDE, prompt syntax, or cloud provider.
Adapters translate role instructions to platform-specific agent settings and locations; they must not become a second source of truth for requirements.

## Stable v0.1 interface
- Role responsibility and output contract in `.agents/skills/af-*/SKILL.md`.
- Written requirements/experience/architecture and decisions in Markdown.
- Machine-verifiable task, evidence, decision and state in JSON schemas.
- Local validation script using Python standard library, not an LLM.

## Not portable yet
- Multi-agent spawning, worktree isolation, concurrency, sandboxing, permissions, session ownership, model routing and tool discovery vary by runtime.
- AgentFlow v0.1 provides no guaranteed execution lock, no authentication integration and no inter-runtime task bus.

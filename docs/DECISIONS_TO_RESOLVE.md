# Design questions intentionally open

1. Experience Designer placement: co-author goals with Visionary and approve experience gates, or review only? Proposed: co-author and own measurable EXP criteria, with human approval.
2. Formal schema of versioned REQ and EXP artifacts: start with Markdown and IDs or JSON from day one? Proposed: Markdown with disciplined IDs, JSON for task/evidence/decision.
3. Test independence: what implementation context is withheld, and when? Proposed: draft tests first, expose code for later diagnosis.
4. Adjudication independence: main agent procedure in v0.1 or separate subagent? Proposed: main agent plus deterministic checks, compare against isolated reviewer later.
5. Change request path: who freezes a current task and versions criteria? Proposed: human approval for material impact.
6. Task ownership: file-based state cannot prevent two active Orchestrators; choose a real coordinator if cross-platform concurrency becomes necessary.
7. Experience research: how will we gather evidence from human and agent callers rather than generate plausible but unvalidated journeys?
8. Security: where do sandbox, tool policy, CI branch protection and release controls live for each platform?
9. Cost/latency: how many concurrent subagents are worthwhile? Start with two maximum, measure.

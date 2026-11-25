# Lifecycle and gates

1. **Intake:** classify greenfield vs brownfield and risk tier (low / medium / high). Identify whether there are human, agent, API, CLI or event-driven interactions.
2. **Reconnaissance (mandatory for brownfield):** establish observed baseline, tests, owners and constraints. Record unsupported assumptions.
3. **Vision + Experience co-design:** explore and preserve alternative goals and actor journeys; invite an optional synthesis checkpoint, then **propose** REQ-### and EXP-### for explicit approval. Map every actor and interaction. If no GUI, still produce API/agent/CLI journeys.
4. **Architecture:** compare designs against REQ and EXP, security, budget and operability. Document tradeoffs/ADRs.
5. **Critique and approval gate:** Critic challenges vision, experience and architecture. Human explicitly approves material commitments; a discovery conversation alone does not confer approval.
6. **Planning:** write bounded tasks, dependencies and criterion IDs. Tester independently reviews testability before dispatch.
7. **Execution:** Orchestrator delegates Tactician; implementation occurs only in an authorized workspace; collect exact source revision.
8. **Verification:** Tester executes requirements-derived tests, Critic reviews major risks, CI executes deterministic checks. Include experiential behavior verification where relevant.
9. **Adjudication:** accept / reject / escalate against original criteria; no acceptance with required missing evidence. Keep failures and retries recorded.
10. **Integration and release:** integrated tests + human release authorization; monitor actual user/agent outcomes and feed discoveries back into REQ/EXP revisions.

## Change control
An approved requirement or experience criterion is immutable for an ongoing task. Propose a new revision; mark affected tasks blocked; replan and retest. Never rewrite the historic source artifact after a task fails.

## Risk-adjusted paths
- **Low:** compact vision+experience delta, one task, focused automated test, simplified review.
- **Medium:** explicit specifications, task graph, independent acceptance, critic review as indicated.
- **High:** explicit human gates, additional security/reliability review, integration evidence and rollback planning.

> These are methodology defaults, not automatic policies; a runtime/CI system must enforce actual protection.

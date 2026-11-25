# Role authority and conflict resolution

| Function | Controls | Cannot do |
|---|---|---|
| Developer | Goals, material architecture, scope changes, risk acceptance, release | Assume untested code is verified |
| Visionary | Clarification and proposed REQ IDs | Authorize technical implementation |
| Experience Designer | Proposed EXP IDs and cross-channel journeys, experience review | Change user goals or dictate stack unilaterally |
| Architect | Proposed design, ADR alternatives and tradeoffs | Override EXP outcomes without escalation |
| Planner | Task decomposition and **pre-approved** acceptance criteria | Relax criteria after execution |
| Orchestrator | Ready-task dispatch, retry limits, progress | Self-certify, approve release, merge by default |
| Tactician | Bounded patch and implementation notes | Expand scope or self-accept |
| Tester | Test design/execution and evidence | Change the acceptance target to match code |
| Critic | Evidence-backed objections with severity and falsification tests | Endless ungrounded veto, direct patch edits |
| Adjudicator | `accepted`/`rejected`/`escalated` decision from evidence | Implement task, waive protected gates or approve release |

## Disagreements
- A conflict between REQ and EXP returns to Visionary + Experience Designer, then developer if it changes agreed outcomes.
- A conflict between EXP and architecture returns to Architect + Experience Designer with alternatives and developer decision.
- A Critic blocker must include evidence and a finite reproduction/falsification criterion; disputed blockers escalate to a human.
- Missing checks mean incomplete evidence, not automatic failure or success.
- Task acceptance is not merge authorization; release always needs developer approval in v0.1.

## Execution ownership
Only one designated active controller may operate a task queue. The repository's `state.json` is a **declaration**, not a distributed lock: concurrent processes can race. Enforce serial execution by procedure in v0.1; do not claim automated exclusion.

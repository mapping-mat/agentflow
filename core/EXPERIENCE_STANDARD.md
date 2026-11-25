# Experience design standard — including agent-first

**Definition:** An experience is the sequence of observations, choices, actions, feedback, and recovery experienced by an actor using a system. Actors include humans, scripts, services, autonomous agents, developers, operators and assistive technologies.

## Minimum coverage
For every applicable interaction surface, document:
1. Actor, context and goal (including permission boundary).
2. Entry, discovery and capability comprehension.
3. Actions, state transitions, user feedback, exit and handoff.
4. Error cases, safe retries, recovery and abandonment.
5. Latency, accessibility, privacy, cost, trust and evidence/provenance.
6. A falsifiable experience criterion `EXP-###` linked to a `REQ-###`.

## Channels to actively consider (do not force irrelevant channels)
- GUI: web / mobile / desktop, keyboard, screen reader, responsiveness, cognitive load.
- CLI: discoverable commands, help, flags, defaults, stdout/stderr, exit codes, shell safety.
- API/SDK: versioning, auth, schemas, errors, pagination, rate limiting, idempotency, compatibility.
- Conversational: intent clarification, explicit capability, progress, corrections, opt-outs and handoffs.
- **Agent-first:** discoverable tools/capabilities, truthful affordances, argument/response schemas, deterministic error taxonomy, permission checks, explicit approval and audit trails, retry/idempotency contracts, cancellation, timeouts, result provenance, budget/usage feedback and human escalation.
- Background/event-driven: triggers, notifications, quiet failure, observable state, recovery and opt-outs.

## Required questions
- Can the actor tell what the system can and cannot do?
- What happens when the actor misunderstands, repeats an action or abandons mid-process?
- How does the system communicate uncertainty and whether work actually happened?
- How are elevated permissions, irreversible actions and hidden costs surfaced?
- If the actor is another AI agent, does the protocol remain usable **without ambiguous natural-language guessing**?
- Are legitimate human overrides, assistive use and audit needs handled?

## Experience review gate
The Experience Designer reviews REQ/EXP traceability before architecture approval, again when test scenarios are selected, and again at acceptance for experientially significant changes. A test of the happy path alone is not sufficient.

## Mandatory task-level assessment
Every task contract includes `experience_impact`. Use `affected` and link one or more EXP IDs when interaction behavior changes. Use `no_change` only with an explicit rationale explaining why human and machine interactions remain unchanged. The Planner must not silently skip this check.

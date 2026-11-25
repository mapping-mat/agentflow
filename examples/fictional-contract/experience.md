# Illustrative experience scenario — NOT APPROVED

- REQ-001: Third-party systems can determine job state without manual intervention.
- EXP-001: A calling agent can discover a read-only status operation, get a structured status or a stable error, and distinguish pending from complete, failed or unknown jobs.

**Normal journey:** agent discovers a documented operation, submits an authorized identifier, receives `status`, `observed_at`, and a trace ID.
**Negative journey:** malformed or unknown ID yields distinct structured failures without exposing other jobs.
**Recovery:** transient errors include retry guidance, rate limits and idempotent reads.
**Human handoff:** tool exposes where an operator can review unresolved state.
**Acceptance requirement:** assess both machine parsing and whether the response offers truthful progress.

No implementation is supplied; this fixture only tests contract format and demonstrates agent-first experience scope.

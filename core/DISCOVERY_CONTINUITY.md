# Living discovery and continuity

Project knowledge belongs under `.agentflow/workspace/` rather than versioned framework definitions. Suggested artifacts: `workspace/discovery.md`, `workspace/decisions.md`, and `workspace/specifications/`. Create only as needed.

## Automatically preserve material discoveries

When AgentFlow is active and project writes are authorized, maintain the living discovery record **after substantive changes**, including new user preferences, meaningful alternatives, corrected assumptions, open questions and risks. Do not update merely for every message.

Mark statements as:
- **Developer direction:** explicitly stated, with qualifiers.
- **Observed evidence:** verified, with source/path if known.
- **Hypothesis:** proposed but unapproved.
- **Inference:** unverified interpretation.
- **Superseded exploration:** retained for historical context, no longer controlling.

Never treat a generated suggestion, a conversational choice or an inference as approval of a formal REQ/EXP specification. Obtain explicit approval for commitments and implementation through existing authority gates.

Before resumption or a major handoff, read the discovery artifact and summarize verified progress and the next meaningful question. If file writes are unavailable, say so; do not claim to have persisted anything.

**Legacy preservation:** Existing `.agentflow/discovery.md` must be read and preserved. Never silently migrate, replace or delete it. Offer intentional reviewed migration to `.agentflow/workspace/discovery.md` when useful. Upgrades must preserve all project-owned artifacts and state.

## Natural synthesis checkpoints

When broad intent, actors, desired outcomes and important uncertainties are sufficiently understood—or developer fatigue is evident—offer to review a **proposed** synthesis, explore further, or investigate an uncertainty. Neither asking for synthesis nor generating a proposal constitutes approval.

This workflow is instruction-driven, not an always-on service or automatic background file monitor.

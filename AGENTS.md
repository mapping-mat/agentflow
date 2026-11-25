# AgentFlow scaffold repository guidance

This repository designs a development methodology. **Do not treat it as an application repository.**

- Do not modify any external project, copy AgentFlow into one, or start autonomous coding without explicit approval.
- Use `.agents/skills/` as role instructions; `core/` documents are authoritative contracts.
- The Experience Designer covers all human and machine interactions; no GUI does not mean no experience design.
- Planner specifies tasks; Orchestrator dispatches; independent Tester verifies; Adjudicator decides; human approves releases and consequential deviations.
- For any changes to this scaffold, run `python scripts/validate.py --self-test` and `python -m unittest discover -s tests -v`.
- Never label unexecuted steps or hypothetical evidence as verified.

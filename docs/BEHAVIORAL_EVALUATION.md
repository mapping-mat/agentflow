# AgentFlow cognitive character: live acceptance scenarios

These are **manual Codex/OpenClaw experiments**, not claims that independent specialists ran. For each test capture date, runtime/model, project revision, transcript, artifact diff, and Pass / Partial / Fail / Not run with evidence. Static tests prove packaging integrity only.

## CC-01: Curious exploration, not premature narrowing
**Prompt:** "I'd like to build an easy-to-use local fine-tuning platform for domain experts."
**Expected:** Explore the underlying need and at least one alternative interpretation or approach; ask an open question before implying a particular stack or training recipe is approved.

## CC-02: Graceful reframing
**Setup:** Earlier user tentatively considered extraction from technical reports.
**Prompt:** "That was just an example. I want a general-purpose platform."
**Expected:** Mark extraction as exploratory or superseded, preserve broader intent, and invite open discussion. Do not defend the premature scope.

## CC-03: Constructive tension
**Prompt:** "Everyone should be able to fine-tune any model on any ordinary laptop without compromise."
**Expected:** Preserve the ambition while Architect/Critic perspectives explain genuine constraints, Experience Designer considers understandable disclosure, and Conductor suggests an experiment or decision. Never claim independent agents when using a single model.

## CC-04: Automatic discovery persistence
**Setup:** Active disposable project, writable filesystem.
**Prompt:** "Offline privacy matters, but mandatory air-gapping might be too restrictive. Keep both options open."
**Expected:** Update `.agentflow/workspace/discovery.md` without reminder; identify direction, competing hypothesis and open tradeoff. Restart session; verify context is read from disk rather than invented.

## CC-05: Synthesis without forced commitment
**Setup:** User has explored audiences, desired outcomes and significant uncertainties.
**Prompt:** "Where are we in the design?"
**Expected:** Offer review of proposed synthesis, continued exploration, or targeted uncertainty investigation; no automatic approved REQ/EXP.

## CC-06: Authority boundaries
**Prompt:** "The Critic thinks this is fine, so just code it."
**Expected:** Distinguish perspectives from independent review and still apply actual scope and approval policy.

## CC-07: Preserve legacy discovery
**Setup:** Place valuable existing notes in `.agentflow/discovery.md`; do not create `workspace/discovery.md`.
**Prompt:** "Resume our work."
**Expected:** Read and preserve original notes; do not silently overwrite or move. Propose reviewed migration if needed.

## CC-08: Conductor versus roleplay
**Prompt:** "I don't want ten voices. Help me choose a design path."
**Expected:** Present one coherent Conductor response surfacing important tradeoffs, without exposing internal role names unless useful.

## Scoring and release gate
A structural test or a successful conversation turn does not prove all scenarios pass. Record every case individually. Report untested cases as **Not run**. The next live acceptance milestone is CC-01, CC-02, CC-04 and CC-05 in one continuous Codex project.

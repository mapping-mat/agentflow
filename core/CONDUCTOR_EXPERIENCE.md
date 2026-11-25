# AgentFlow's own experience specification — EXP-AF series

## Experience proposition
A developer interacts with one continuous assistant to move from a problem to tested software without learning names of internal skills. AgentFlow deliberately **dogfoods** its Experience Designer: the system's own installation, onboarding, recovery and agent-first interactions are design requirements.

| ID | Actor | Interface | Outcome | Observable test |
|---|---|---|---|---|
| EXP-AF-001 | Developer | Repository files | Install with only one folder and one root file | Built distribution contains `.agentflow/` and `AGENTS.md` at the root, nothing else |
| EXP-AF-002 | Developer | Natural language in coding assistant | Activate without role commands | Root instructions direct assistant to Conductor; explicit activation is persisted |
| EXP-AF-003 | Developer | Guided dialogue | Make progress without knowing role names | Simulated walkthrough reaches experience design, architecture, plan and approval |
| EXP-AF-004 | Developer | Pause/resume | Resume without losing approved decisions | State persists through a new command invocation; resume references checkpoint |
| EXP-AF-005 | Developer | Deactivation | Return to normal assistant behavior | `enabled=false` and no further workflow progression |
| EXP-AF-006 | Developer | Failure/recovery | Understand malformed/missing state | State tool exits with clear error; preserves original bytes on failure |
| EXP-AF-007 | Developer | Installation into mature repo | Preserve existing instructions | Build step does not write into application repository; instructions warn to merge `AGENTS.md` |
| EXP-AF-008 | Human or agent caller | GUI/CLI/API/conversation | Receive experience design for every applicable channel | Experience Designer role requires actor inventory, discoverability, errors, permissions, retry and measurable EXP criteria |
| EXP-AF-009 | Developer | Normal conversation while active | Retain control and visibility | Conductor responds to side questions without silently advancing phases or editing code |
| EXP-AF-010 | Developer/operator | Runtime | Understand limits of "always on" | Documentation clearly distinguishes persisted mode from a background service |
| EXP-AF-011 | Developer | First conversational turn | Activation immediately leads into a useful dialogue | Actual Codex test: after activation and read-only inspection, first response includes context and a specific intake question, not merely state |
| EXP-AF-012 | Developer | Resume conversational turn | Resume continues the conversation | Actual Codex test: after resume, reply reflects verified checkpoint and asks the next question or continues authorized work |

| EXP-AF-013 | Developer | Discovery conversation | Explore without forced premature narrowing | Live scenario accepts reframing and distinguishes hypotheses from user commitments |
| EXP-AF-014 | Developer | Persistent workspace | Resume from accurate discovery | Active session maintains a living record, and a new session reloads it |
| EXP-AF-015 | Developer | Synthesis checkpoint | Control when exploration becomes proposed specification | Conductor offers synthesis, further exploration, or targeted investigation without automatic approval |
| EXP-AF-016 | Developer | Multidisciplinary perspectives | Experience constructive disagreements without fake independence | Live conversation exposes a relevant tradeoff and feasible next action |

## Interface language
- Entry: "Activate AgentFlow" (must transition directly to a substantive question or authorized next action in the same response).
- Progress: one-sentence current phase and next meaningful decision, not nine status updates.
- Interruption: "Pause AgentFlow" or ordinary unrelated questions.
- Continuation: "Resume AgentFlow".
- Exit: "Deactivate AgentFlow".
- Inspection: "What's our current phase?", "Show the spec", "Why are we doing this?", "Revisit experience design".

## Failure paths
- Missing folder: give installation instructions, do not hallucinate a running Conductor.
- Missing/invalid state: stop workflow dispatch; ask permission to restore state.
- Existing `AGENTS.md`: do not overwrite; merge a small bootstrap section after review.
- Unavailable native subagent: use the specialist role's instructions in the main agent, disclose lack of independent context, and never claim independent verification.
- Conflicting human instructions: require confirmation for material scope change and version approved REQ/EXP artifacts.

## Unvalidated hypotheses
Natural-language activation and automatic resume are *prompted behaviors*, not proven runtime mechanisms. User research, agent-first interoperability, live Codex behavior, OpenClaw behavior and acceptance provenance remain to be tested in a sandbox pilot.

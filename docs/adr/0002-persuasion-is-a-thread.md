# 0002: Persuasion is a thread, not a stage

**Status**: accepted, 2026-10-25

## Context

In an early real case, a checkout change touching several teams, the brief's constraint was: the scope is open, but every proposal must convince the PM, engineering, ops, marketing and merchants with evidence. My first instinct was a readout skill at the end of the flow. Mohsen pushed back: persuasion is the most important part of UX research. A stakeholder who first meets the findings in a final presentation defends their position instead of adopting the evidence.

## Decision

Persuasion runs through every stage, following Tomer Sharon (*It's Our Research*): stakeholders take part in the research, so the findings are theirs. Erika Hall's stakeholder interviews open it.

- A new primitive, `stakeholders`, holds the rules. Every orchestrator calls it.
- Each problem keeps `STAKEHOLDERS.md`: who decides, what convinces them, what they have seen and when.
- A final orchestrator, `make-the-case`, only assembles what stakeholders already saw. It is built when a real case reaches its end.
- The skill cap rises from 13 to 15.

## Consequences

Each orchestrator gains one stakeholder step. The readout stops being a reveal: if a finding would surprise a decision-maker on the day, the process failed earlier.

## Update, 2026-12-15

The principle stands; the mechanism changed when the user-invoked skills were rebuilt around observed failures:

- Orchestrators no longer call `stakeholders` at every stage. `whats-the-problem` and `plan-research` call for it when adoption hinges on an objection, and `ask-mohsen` routes adoption disputes to it. A mandatory step added length without changing what the agent did in test sessions.
- `make-the-case` was not built. No session has yet reached the point where assembling a readout was the blocking step.
- The library holds 13 skills. The cap is not a goal; a skill is added only for an observed failure.

---
name: stakeholders
description: Rules for bringing decision-makers along so research gets adopted. Use when a problem has people inside the company who must agree, when planning who sees research, or when someone asks how to convince a team.
---

# Stakeholders

Research nobody adopts changed nothing. A **stakeholder** is anyone inside the company whose agreement or work the outcome needs: the PM, engineering, ops, marketing, a merchant team. They are not the product's actors (customer, merchant, courier); those live in the brief.

The method is Tomer Sharon's (*It's Our Research*): stakeholders take part in the research, so the findings are theirs. Open with Erika Hall's stakeholder interviews: ask each what they believe, what they'd need to see to change their mind, and what they fear.

## The map

Each problem keeps `problems/<feature>/STAKEHOLDERS.md`, in the user's language:

```markdown
# <Feature>: stakeholders

| Who (role) | Decides or influences | Cares about | Believes now | Evidence that would move them | Involved how |
|---|---|---|---|---|---|

## Log
| Date | Who | Saw what | Reaction |
|---|---|---|---|
```

Roles only, never names. "Believes now" is an opinion: label it as one. "Evidence that would move them" is a guess until they say it themselves; mark which.

## Rules

- **Know who decides before planning research.** Every decision in the brief has an owner in the map.
- **Speak their evidence.** Engineering may move on numbers, ops on named merchants, marketing on cost. Plan at least one piece of evidence each decider accepts.
- **Involve, don't present.** Invite each decider to observe. If declined, offer one direct question, a 15-minute data review or a short consented clip with their interpretation. Record actual participation or refusal; sending a summary is not involvement. Label proxy answers “on behalf of role” outside the Log; seek direct confirmation.
- **Interview guide:** Ask what decision they face, what happened last time, what they fear and what would change their mind. Listen before showing evidence. Show up to four relevant figures with context; ask how they interpret them and agree the next action. Log only actual exchanges.
- **No surprises.** A finding that cuts against a decider's belief reaches them one-to-one before any group share. Log it.
- **Their objection is a research question.** "Merchants will never use partial fulfilment" goes into the plan as an assumption to test, not an argument to win.

Done when: every decider in the map has an "evidence that would move them" and an "involved how", and the log shows what each has seen.

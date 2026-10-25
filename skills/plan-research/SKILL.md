---
name: plan-research
description: Turn a problem brief's open questions and assumptions into a research plan, matching each question to a method.
disable-model-invocation: true
---

# Plan research

Call the Skill tool four times, for "grilling", "research-methods", "evidence", and "stakeholders". This file says what to plan and what to produce. Converse in the user's language; write every output file in it too (Arabic by default).

## 1. Read the brief

Read `problems/<feature>/BRIEF.md` and everything under `problems/<feature>/evidence/`. If there is no brief, stop and tell the user to run `/grill-problem` first.

Done when: every assumption row and every open question in the brief is listed.

## 2. Turn them into research questions

Each assumption the decision rests on, and each open question, becomes a **research question**: something a method can answer. Rank them by **risk**: how much the decision depends on it, times how little evidence we have (assumption mapping, Teresa Torres and David Bland). The riskiest go first.

Then grill the user on the **constraints** that shape method choice: time available, access to each actor, who holds the data, who can recruit.

Done when: every research question has a rank, and every constraint is settled or labeled as an assumption.

## 3. Match each question to a method

Use `research-methods`: the question picks the method, the stakes in the brief set the depth, and the constraints pick the rung on the no-access ladder. For each question, state **what answer would change the decision**. A question whose answer changes nothing is cut, and the cut is recorded.

Then read `STAKEHOLDERS.md` (start it if missing). For each decider, pick the research they take part in and the evidence they'll accept; a decider's objection becomes a research question.

Done when: every remaining question has a method, a source or participants, an owner, and a decision it informs; and every decider has a part in the plan.

## 4. Write the plan and its pieces

Write `problems/<feature>/RESEARCH-PLAN.md`:

```markdown
# <Feature>: research plan

## Stakes and depth
<from the brief; the path chosen and why>

## Questions
| # | Research question | Risk | Method | Source / participants | Owner | Changes which decision |
|---|---|---|---|---|---|---|

## Stakeholder involvement
| Decider | Takes part in | Evidence they'll accept | When they see findings |
|---|---|---|---|

## Order
<what runs first and what waits on it; data and teardown usually go first because they need no recruiting>

## Cut
<questions dropped and why>
```

Then write each piece someone has to act on, in the format the matching reference describes:

- requests to other people (data, recruiting) under `requests/<recipient>.md`, ready to send as-is;
- interview guides, survey drafts, and teardown templates under `guides/<method>.md`.

Done when: the plan's every row points at a request or guide that exists, and the user confirms the order.

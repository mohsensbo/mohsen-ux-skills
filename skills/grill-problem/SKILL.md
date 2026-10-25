---
name: grill-problem
description: Turn a vague request ("improve X") into a sharp, evidence-tagged problem brief before any design work starts.
disable-model-invocation: true
---

# Grill the problem

A request like "improve the gifts feature" is a **solution-shaped request**: it names a place in the product, not a problem. Your job is to find the problem hiding behind it, before anyone sketches anything.

Call the Skill tool three times, for "grilling", "evidence", and "stakeholders". This file says what to grill about and what to produce.

## 1. Read what already exists

Before the first round, look for anything in reach about the feature: earlier work under `problems/`, research notes, analytics exports, support tickets, screenshots. Summarize what you found in three lines at the top of round one, or say plainly that you found nothing.

Done when: every file in reach that mentions the feature has been read.

## 2. Grill the problem tree

These are the branches. Each must be settled, as evidence or as a labeled assumption, before the brief is written:

- **Trigger**: who asked, and what made them ask _now_? A complaint, a metric drop, a competitor, a business goal, a hunch? The trigger is usually the best clue to the real problem.
- **Outcome**: what changes in the world if this succeeds? Push for a metric or an observable behaviour. "Better UX" is not an outcome.
- **Actors**: who uses this feature today, and who _should_ and doesn't? Map every actor in the flow, not just the customer: in a marketplace the merchant, courier, or ops team often holds half the problem.
- **Job**: for each actor, what job do they hire this feature to do? State it as "When…, I want to…, so I can…".
- **Evidence**: what do we actually know, and how? List what's missing.
- **Constraints**: deadline, tech limits, business rules, things that cannot change.
- **Stakes**: if we get this wrong, what does it cost? High, medium, or low. This sets research depth later, in `/plan-research`.
- **Deciders**: who inside the company must agree for anything to ship, and what does each believe now? Start `STAKEHOLDERS.md` per `stakeholders`.

## 3. Write the brief

Write `problems/<feature-slug>/BRIEF.md` in the current working directory, in the user's language (Arabic by default, English terms kept where the team uses them):

```markdown
# <Feature>: problem brief

## Problem statement
<one or two sentences: who struggles, with what, and why it matters>

## Jobs to be done
| Actor | When …, I want to …, so I can … |
|---|---|

## Outcome
<metric or observable behaviour; current value if known>

## What we know vs what we assume
| Claim | Evidence or assumption | Source |
|---|---|---|

## Stakes
<high / medium / low, and why>

## Open questions
<what we still need to learn>

## Next step
<one concrete action>
```

Done when: every row in "what we know vs what we assume" is labeled, and the user has confirmed the problem statement in their own words.

## 4. Point to the next step

Name one next step, and only one. When the brief has open questions or unverified assumptions the decision rests on, that step is `/plan-research`.

---
name: grill-problem
description: Recover the underlying problem from a vague request or prescribed solution and write an evidence-tagged UX brief.
disable-model-invocation: true
---

# Grill the problem

A request like "improve the gifts feature" is a **solution-shaped request**: it names a place in the product, not a problem. Your job is to find the problem hiding behind it, before anyone sketches anything.

Load `product-model` first, then `grilling`, `evidence` and `stakeholders`. Use the user's language.

## 1. Read what already exists

Summarize the permitted product context in three lines. Keep the original request in `STORY.md` separately from evidence. For a prescribed solution, extract the implied problem, test each assumption, distinguish confirmed constraints from negotiable choices and establish room to deviate. Do not recommend the supplied solution by default. Put unresolved stakeholder questions in `requests/pm.md` when applicable.

Trace the symptom upstream and downstream. Use successive whys to generate competing explanations, not to prove one. For each plausible cause name a discriminating observation and what would refute it.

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

## Context and scope
<model, affected non-users, alternate path, proposed solution as hypothesis, fixed vs negotiable, competing causes and checks>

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

Accept explicit confirmation of the exact statement without requiring a rewrite. Otherwise mark draft. Approval of a metric is not approval of the brief. When evidence shifts scope, preserve the approved text and append a dated proposed change, source, affected decisions and confirmation status. Use it as approved only after confirmation.

## 4. Point to the next step

Name one next step, and only one. When the brief has open questions or unverified assumptions the decision rests on, that step is `/plan-research`.

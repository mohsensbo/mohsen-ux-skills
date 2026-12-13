---
name: ask-mohsen
description: Not sure where to start on a UX problem? Ask which skill or step fits your situation.
disable-model-invocation: true
---

# Ask Mohsen

A router over the skills in this repo. Describe your situation; get pointed at one next step.

Before stating what a skill does, read its SKILL.md: the summaries here are for orientation only. Converse in the user's language.

## Place the user on the map

Read available case context first. In blind work use only released inputs, never evaluator files, reference solutions or external searches.

**First routing check, before the numbered flow:** If money, consent, eligibility, permissions, fulfillment or an ambiguous term could change a decision, consult `product-model` even without a brief. If permitted evidence settles it, continue routing without interviewing. Otherwise recommend only `product-model`, identify the consequential difference, ask one unresolved question and recommend how to verify it. Stop there. A missing brief never overrides this check. Do not block a cosmetic change on unrelated context.

Otherwise ask at most two questions, one at a time, only if needed; recommend exactly one step:

1. Is there a **problem** you understand, or a **request** someone handed you ("improve X", "add Y")?
2. Does a `problems/<feature>/BRIEF.md` already exist for it?

## The main flow: request → understood problem → tested solution

1. **`/grill-problem`**: after the routing check, frame vague or solution-shaped requests without a brief. It produces `problems/<feature>/BRIEF.md`.
2. **`/plan-research`**: once a brief exists with open questions or assumptions the decision rests on. It produces `RESEARCH-PLAN.md`, plus ready-to-send `requests/` and `guides/`.
3. With evidence to interpret, use `/synthesize` → `OPPORTUNITIES.md`. For a missing external comparison use `desk-research` only if allowed.
4. With a supported opportunity or explicit simulation, use `/explore-solutions` → `DECISIONS.md`. For a selected concept use `prototype`; for an existing flow to inspect use `critique`. A prototype is not a tested solution. Presentation and retrospective are still manual.

## Primitives

These hold the discipline; the skills above call them, and you can call them directly:

- **`grilling`**: one question with a recommendation; facts are the agent's job and decisions are the user's.
- **`evidence`**: label every claim about users as evidence or assumption, grade its strength, trace it to a source.
- **`research-methods`**: which method answers which question, how deep to go for the stakes, and what to do without access to users.
- **`stakeholders`**: who inside the company decides, what evidence moves them, and how they take part in the research.

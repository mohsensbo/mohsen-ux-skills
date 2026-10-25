---
name: ask-mohsen
description: Not sure where to start on a UX problem? Ask which skill or step fits your situation.
disable-model-invocation: true
---

# Ask Mohsen

A router over the skills in this repo. Describe your situation; get pointed at one next step.

Before stating what a skill does, read its SKILL.md: the summaries here are for orientation only. Converse in the user's language.

## Place the user on the map

Ask at most two questions, then recommend exactly one step:

1. Is there a **problem** you understand, or a **request** someone handed you ("improve X", "add Y")?
2. Does a `problems/<feature>/BRIEF.md` already exist for it?

## The main flow: request → understood problem → tested solution

1. **`/grill-problem`**: start here whenever the request is vague or solution-shaped, or no brief exists. It produces `problems/<feature>/BRIEF.md`.
2. **`/plan-research`**: once a brief exists with open questions or assumptions the decision rests on. It produces `RESEARCH-PLAN.md`, plus ready-to-send `requests/` and `guides/`.
3. Later phases (synthesis, solutions, critique) are mapped but not built yet. When the user reaches one, say so plainly and work it by hand with them.

## Primitives

These hold the discipline; the skills above call them, and you can call them directly:

- **`grilling`**: the interview: rounds, recommendations, facts are the agent's job and decisions are the user's.
- **`evidence`**: label every claim about users as evidence or assumption, grade its strength, trace it to a source.
- **`research-methods`**: which method answers which question, how deep to go for the stakes, and what to do without access to users.
- **`stakeholders`**: who inside the company decides, what evidence moves them, and how they take part in the research.

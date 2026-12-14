---
name: critique
description: Audit a UX flow against its intended decision, product rules and observed interaction states, separating prototype defects from research gaps.
---

# Critique

What can the person reasonably predict from what is visible? Address the requested concern directly. Use available context; consult `product-model` only when a rule changes the judgment. Do not require a brief. Use Nielsen's heuristics as prompts, not a checklist score. Inspect permitted screenshots or a safe flow before conclusions. Do not change the artifact during review. In blind work freeze independent findings before reference comparison.

For a full interactive audit walk each critical path at the target size. Before each commitment ask: what can the person see, predict, change and recover? Check continuity of price, permissions and context, visual priority, meaningful labels, keyboard order, focus after changes, errors, zoom and scrolling. Distinguish the initial viewport from full-page captures. Static images cannot prove interaction, comprehension or assistive technology behavior.

Respond in the user's language. For a written audit use `problems/<feature>/CRITIQUE.md`. For each issue record where applicable: step, state, reproduction, screenshot or source locator, expected rule, observed behavior, possible harm, heuristic, severity and retest. Blocker = task impossible or unintended irreversible action; major = consequential error or substantial recovery; minor = recoverable friction. Mark unknown frequency. Classify product knowledge gap, design hypothesis, prototype defect or evaluator interference separately. Preserve strengths and negative evidence.

Compare only equivalent states and tasks. A missing competitor feature is not itself a defect. Report what needs user testing and what is outside the simulation. Recommend the highest-consequence next check, not an automatic redesign.

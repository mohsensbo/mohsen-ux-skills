---
name: explore-solutions
description: Compare materially different UX approaches for a documented opportunity and define a testable design decision.
disable-model-invocation: true
---

# Explore solutions

Load `product-model`, `evidence` and `grilling`. Read the brief and opportunities. In the user's language write `problems/<feature>/DECISIONS.md`. Follow Teresa Torres's opportunity solution tree: separate the outcome, opportunity, candidate solutions and assumption tests.

- Pick one opportunity by ID. Compare the current path with at least two materially different approaches when the choice is open. Include a process or rule change if friction starts outside the UI. Do not multiply cosmetic variants.
- For each, map the promise, decision, cost or obligation, affected parties, alternate path, failure and recovery. State what remains visible and editable, when a person learns the consequence, what they can undo and what cannot be changed. Trace each choice to evidence or mark it a design hypothesis.
- Recommend one option, state what it sacrifices and what evidence would reverse the choice. Keep unconfirmed rules conditional. Ask one decision question when selection is needed; distinguish a recommendation from approval.
- Predefine a neutral task, comparison, segment, primary metric with denominator and window, guardrail, stop condition and decision rule. If thresholds lack a baseline, flag them to settle before launch. Hand the riskiest uncertainty to `prototype`. Never transfer published impact to a proposed design.

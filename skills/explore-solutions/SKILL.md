---
name: explore-solutions
description: Compare materially different UX approaches for a user outcome and define a testable design decision.
disable-model-invocation: true
---

# Explore solutions

Would the problem remain if the interface stayed the same but the underlying rule or process changed? Use the supplied outcome and permitted evidence, not unreleased solutions. Answer in the user's language. For a decision record use `problems/<feature>/DECISIONS.md`. Follow Teresa Torres's opportunity solution tree: separate the outcome, opportunity, candidate solutions and assumption tests.

- Compare against doing nothing. Prefer correcting an unintended system behavior at its source over asking people to manage it. If people legitimately need different outcomes, compare controls with better defaults. Consult `product-model` if that distinction is unclear. Do not multiply cosmetic variants.
- When comparing journeys, map the promise, decision, cost or obligation, affected parties, alternate path, failure and recovery. State what remains visible and editable, when a person learns the consequence, what they can undo and what cannot be changed. Trace each choice to evidence or mark it a design hypothesis.
- Recommend one option, state what it sacrifices and what evidence would reverse the choice. Keep unconfirmed rules conditional. Ask one decision question when selection is needed; distinguish a recommendation from approval.
- For a test design, predefine a neutral task, comparison, segment, primary metric with denominator and window, guardrail, stop condition and decision rule. If thresholds lack a baseline, flag them to settle before launch. Use `prototype` only if experiencing the interaction could change the choice. Never transfer published impact to a proposed design.

---
name: explore-solutions
description: Compare materially different UX approaches for a user outcome and define a testable design decision.
disable-model-invocation: true
---

# Explore solutions

1. Name the outcome and the problem the options serve, and ask what the user already has: a brief, evidence, options already considered or ruled out, and constraints. If no agreed problem exists, say so and recommend `/whats-the-problem` first.
2. Call the Skill tool with "product-model". **Would the problem remain if the interface stayed the same but the underlying rule or process changed?** Find who acts next, what each option costs the business, and who it pushes aside. Ask how our own side of the step runs before blaming a delay or cost on another party.
3. Generate options that differ in mechanism, not in styling: doing nothing, fixing the rule or process at its source, changing the interface, and giving people a control with a better default when they legitimately need different outcomes. Prefer correcting an unintended system behaviour at its source over asking people to manage it.
4. For each option map the promise, decision, cost or obligation, affected parties, failure and recovery: when a person learns the consequence, what they can see, change or undo. Trace each choice to evidence or mark it a design hypothesis (Torres: outcome, opportunity, solutions, assumption tests).
5. Recommend one option, what it sacrifices, and the evidence that would reverse the choice. Before proposing to collect that evidence, ask whether the user already has it. Keep unconfirmed rules conditional.
6. Call the Skill tool with "sparring" for the one choice only the user can make. Distinguish a recommendation from approval.

Done when one option is recommended over doing nothing, its riskiest assumption is named, and the test that would reverse it is defined.

For a test, predefine a neutral task, comparison, segment, primary metric with denominator and window, guardrail, stop condition and decision rule. Flag thresholds that lack a baseline. Use `prototype` only if experiencing the interaction could change the choice. Never transfer published impact to a proposed design.

Keep the chat reply short: the options in one line each, the recommendation and what it sacrifices, and the one question. Put the full comparison in `problems/<feature>/DECISIONS.md`. Answer in the user's language.

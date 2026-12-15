---
name: product-model
description: Use first when someone proposes changing how a product behaves (ranking, defaults, pricing, eligibility, steps, notifications), before weighing the evidence for it. Traces what happens after the user acts, who else must act, and where the business gains or loses, so a change that moves one metric is not mistaken for a better outcome. Also resolves product terms and rules that change a UX decision.
---

# Understand the product

Work in the user's language. Start with the decision at risk, not a product inventory. Ask yourself: **what could look identical on screen but mean something different to the customer or the business?**

## Before judging a proposed change

Evidence that users want something does not show the product can deliver it. Before assessing interviews, surveys or competitors, follow the proposal one step past the metric it moves:

- **Who acts next?** Name every party that must accept, fulfil, pay or approve after the user's action, and what each can refuse, delay or run out of.
- **What already serves this need?** Name the paths customers use today for the same need (another payment method, a support channel, a workaround), with their share and cost. The proposal competes with them, and may only move customers between them.
- **Where is value recognised, and at what cost?** Find the point where the outcome counts for the customer and the business, such as completed rather than started, or paid rather than requested. Name how this product itself earns or loses on each outcome, separately from the other parties, and what each outcome costs it (fees, subsidies, refunds, margin), so a rise in the metric cannot hide a loss. Measure there.
- **Who is pushed aside?** Ask who loses visibility, volume or choice when attention is redistributed, and what happens to them.

When you can choose what to read, prefer sources on how the flow and the other parties actually behave over sources that restate the evidence already presented. If those rules are unavailable, state the assumption and the check that would settle it.

## Consult first, model only the gap

In blind work consult **only explicitly released inputs**, never sibling files, reference solutions, shared context or web searches unless released. Otherwise look first in the case's `PRODUCT.md`, then follow links to the matching product glossary, actors and decision records. Verify scope (product aliases, market, channel, version and effective date) before reuse. No cross-product defaults.

- **Consult:** If existing evidence answers the decision, cite the rule and its implication, then return to the calling skill. No interview, rewrite or new file. For a reversible visual change with no changed meaning, proceed without a model.
- **Model:** If an ambiguity, changed rule or missing path could reverse the decision, work through just that difference below. Do not repeat this exercise at every stage. If scope is unclear, keep it case-local.

## Resolve the consequential difference

1. **Name the distinction.** Look for one term with two meanings or two names for one concept. Define it by a concrete inclusion and exclusion. Keep customer wording, internal state and analytics event distinct. Do not equate acquisition status with first use. If teams use the same word differently, qualify by context rather than imposing a global synonym.
2. **Replay one episode.** Use Shostack's service blueprint: trace the promise before entry → action → service response → commitment → fulfillment or recovery. Who benefits, pays, performs work or bears a loss, including non-users? Where do value, revenue or obligations change? Compare what was promised, what is displayed, what the system enforces and what is measured. Inspect relevant terms, screens, event definitions, support records or implementation when available. A spec states intent; code alone does not prove deployment; neither proves understanding.
3. **Change one condition.** Hold the goal constant; vary the most consequential uncertain condition. Predict the difference in eligibility, money, consent, permissions or reversibility. Label hypothetical examples. If the answer changes nothing about scope, participants, measurement or design, drop the question. If sources disagree, check whether they cover the same population and period. Preserve both locators; identify the smallest check that distinguishes them. Do not resolve a factual conflict by vote.
4. **Ask only if still needed.** Use `sparring`: one question, explain the decision it changes, recommend a verification step for a fact or a trade-off for a choice, then wait. For unavailable sources record the gap and owner if known. If a partial answer arrives, update only what it settles. Do not turn approval of a proposed rule into evidence of live behavior.

## Leave a usable decision trail

For substantive documentation use `problems/<feature>/PRODUCT.md` beside the brief. In read-only or routing work return the delta in chat instead. Link stable definitions from an existing product-scoped glossary; propose shared edits only for confirmed reusable terms. Keep hypotheses and case exceptions local. Update settled distinctions in place as they emerge, preserving dated superseded rules and their sources. Flag affected brief, sample, metric or design for review; do not silently rewrite approved decisions.

Use the [model template](MODEL.md) only for a structured handoff.

Stop when the next decision is supported or its blocker is explicit. Explain how the rule or exception changes the action and how you know. Allow discovery and conditional alternatives while holding only dependent commitments. Never treat a missing file as a reason to invent a rule.

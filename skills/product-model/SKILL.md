---
name: product-model
description: Resolve product vocabulary, rules and journey differences that change a UX decision. Reuse established context when framing research, selecting participants, defining metrics or reviewing a flow.
---

# Understand the product

Work in the user's language. Start with the decision at risk, not a product inventory. Ask yourself: **what could look identical on screen but mean something different to the customer or the business?**

## Consult first, model only the gap

In blind work consult **only explicitly released inputs**, never sibling files, reference solutions, shared context or web searches unless released. Otherwise look first in the case's `PRODUCT.md`, then follow links to the matching product glossary, actors and decision records. Verify scope (product aliases, market, channel, version and effective date) before reuse. No cross-product defaults.

- **Consult:** If existing evidence answers the decision, cite the rule and its implication, then return to the calling skill. No interview, rewrite or new file. For a reversible visual change with no changed meaning, proceed without a model.
- **Model:** If an ambiguity, changed rule or missing path could reverse the decision, work through just that difference below. Do not repeat this exercise at every stage. If scope is unclear, keep it case-local.

## Resolve the consequential difference

1. **Name the distinction.** Look for one term with two meanings or two names for one concept. Define it by a concrete inclusion and exclusion. Keep customer wording, internal state and analytics event distinct. Do not equate acquisition status with first use. If teams use the same word differently, qualify by context rather than imposing a global synonym.
2. **Replay one episode.** Use Shostack's service blueprint: trace the promise before entry → action → service response → commitment → fulfillment or recovery. Who benefits, pays, performs work or bears a loss, including non-users? Where do value, revenue or obligations change? Compare what was promised, what is displayed, what the system enforces and what is measured. Inspect relevant terms, screens, event definitions, support records or implementation when available. A spec states intent; code alone does not prove deployment; neither proves understanding.
3. **Change one condition.** Hold the goal constant; vary the most consequential uncertain condition. Predict the difference in eligibility, money, consent, permissions or reversibility. Label hypothetical examples. If the answer changes nothing about scope, participants, measurement or design, drop the question. If sources disagree, check whether they cover the same population and period. Preserve both locators; identify the smallest check that distinguishes them. Do not resolve a factual conflict by vote.
4. **Ask only if still needed.** Use `grilling`: one question, explain the decision it changes, recommend a verification step for a fact or a trade-off for a choice, then wait. For unavailable sources record the gap and owner if known. If a partial answer arrives, update only what it settles. Do not turn approval of a proposed rule into evidence of live behavior.

## Leave a usable decision trail

For substantive documentation use `problems/<feature>/PRODUCT.md` beside the brief. In read-only or routing work return the delta in chat instead. Link stable definitions from an existing product-scoped glossary; propose shared edits only for confirmed reusable terms. Keep hypotheses and case exceptions local. Update settled distinctions in place as they emerge, preserving dated superseded rules and their sources. Flag affected brief, sample, metric or design for review; do not silently rewrite approved decisions.

```markdown
# Product, market, version and date
Decision / scope / aliases / value exchange:
Term in context: includes … / excludes … / event if verified …

| Stage and actor | Visible promise or action | Backstage rule and owner | Cost, consequence or recovery | Source + location or unknown |
|---|---|---|---|---|

| Condition changed | Expected difference | Evidence status + locator | Decision affected | Check and owner |
|---|---|---|---|---|

Proceed with … / hold … until …
```

Stop when the next decision is supported or its blocker is explicit. Hand off **rule → exception → source or uncertainty → changed action**. Allow discovery and conditional alternatives while holding only dependent commitments. Never treat a missing file as a reason to invent a rule.

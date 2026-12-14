---
name: prototype
description: Build a testable mobile or desktop UX prototype from a selected concept, including recovery and a participant-safe mode.
---

# Prototype one question

Use Houde and Hill's distinction between role, look and feel, and implementation. Use permitted context; consult `product-model` for consequential rules. State the one uncertainty this artifact tests and what it cannot simulate. Match the product language and platform; write notes in the user's language.

Choose the smallest artifact that exposes the uncertainty, honoring the requested fidelity. A still can test what someone notices, not whether they can recover. Do not build an interactive flow for a wording question unless requested.

For a wireflow in `problems/<feature>/` show relevant states: entry, decision, alternate state, failure, correction and outcome. Annotate which context must persist, when consequences become visible and how editing returns. Do not invent commercial terms. Surface missing rules before testing comprehension.
For interaction tests build a local interactive `prototype.html` or use the requested format. Use fictional data, no real submission, payment, notifications or tracking. Keep participant mode free of stage jumpers, hints and reference images. Put facilitator controls in a separate view. Revalidate required state at final submission even after back, editing or a skipped step.
Verify implemented behavior before handoff. Run applicable checks: the primary path, alternate selection, error, correction, edit/save/cancel and repeat submission. Check visible recalculation, retained inputs, focus, scroll, keyboard, narrow viewport and return destination. Changing one option must not reset the screen. For a written handoff capture before/after and log actual vs expected in `PROTOTYPE.md`; label unrun checks and mocked steps. Automated success is not user validation.
In blind work use only released inputs. Freeze before reference comparison; preserve the reviewed baseline.

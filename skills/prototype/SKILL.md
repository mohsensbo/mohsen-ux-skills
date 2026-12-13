---
name: prototype
description: Build a testable mobile or desktop UX prototype from a selected concept, including recovery and a participant-safe mode.
---

# Prototype one question

Use Houde and Hill's distinction between role, look and feel, and implementation. Read `product-model`, the selected decision and its test. State the one uncertainty this artifact tests and what it cannot simulate. Match the product language and platform; write notes in the user's language.

1. In `problems/<feature>/` sketch a wireflow first: entry, decision, alternate state, failure, correction and outcome. Annotate which context must persist, when consequences become visible and how editing returns. Do not invent commercial terms. Surface missing rules before testing comprehension.
2. Build a local interactive `prototype.html` or use the requested format. Use fictional data, no real submission or tracking. Keep participant mode free of stage jumpers, hints and reference images. Put facilitator controls in a separate view. Revalidate required state at final submission even after back, editing or a skipped step.
3. Run the primary path, alternate selection, error, correction, edit/save/cancel and repeat submission. Check visible recalculation, retained inputs, focus, scroll, keyboard, narrow viewport and return destination. Changing one option must not reset the screen. Capture before/after and log actual vs expected in `PROTOTYPE.md`; label unrun checks and mocked steps. Automated success is not user validation.
4. Freeze before comparing with any reference. Pass to `critique` without silently repairing the baseline.

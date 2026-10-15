---
name: grilling
description: Grill the user relentlessly about a problem, plan, or design until every branch is resolved. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrase.
---

<!-- Adapted from mattpocock/skills (MIT): skills/productivity/grilling -->

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Converse in the user's language (Arabic or English, matching how they write). Keep domain terms in English when that is how the user says them.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer. When the user says they don't know, that is a signal, not a dead end: explain the trade-off in two or three lines and commit to a recommendation they can accept or reject.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact you can reach (files, data exports, docs, the web), dispatch a sub-agent to find it; ask the user only for facts that live outside your reach (internal dashboards, stakeholder intent, what users said in a call). Only the questions downstream of a pending fact wait for it; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

Keep **evidence** and **assumption** apart throughout: every answer the user gives is tagged as one or the other ("we know because…" vs "we believe…"). An assumption is not a failure; an unlabeled assumption is.

The session is done when the frontier is empty: every branch visited, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

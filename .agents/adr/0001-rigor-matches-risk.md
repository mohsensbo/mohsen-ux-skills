# 0001: Rigor matches risk

**Status**: accepted, 2026-10-15

## Context

UX schools disagree mainly on *how much* research is enough, not on *what* good practice is. Some practitioners, such as Debbie Levitt, put the emphasis on thorough research before committing; Nielsen Norman Group shows that heuristic reviews and small usability tests of about five users are enough for many questions. Mixing them inside one skill produces inconsistent advice.

## Decision

Pick the school by stage and by the cost of being wrong:

| Stage | Reference |
|---|---|
| Problem discovery | Debbie Levitt, Erika Hall |
| Interview questions | The Mom Test (Rob Fitzpatrick) |
| Evaluating an existing UI | Nielsen Norman Group heuristics |
| Usability testing | Nielsen: ~5 users, iterate |

Each skill asks "what does it cost if we're wrong?" and states which path it chose and why. High stakes → deeper research; low stakes → fast and iterative. The user may overrule, with the reason recorded.

## Consequences

Skills stay opinionated with one visible reference each, and the trade-off is shown to the user rather than hidden.

## Update, 2026-12-16

The five-user guidance applies to qualitative usability testing of one user group; distinct groups and other methods need their own samples (NN/g). Not every skill states its risk reasoning or a single reference; the principle is applied most explicitly in `plan-research` and `research-methods`.

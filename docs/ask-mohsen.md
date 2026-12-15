**English** | [العربية](ar/ask-mohsen.md)

## What it does

`ask-mohsen` tells you which command to run next on a product problem, and why. It asks what you already have before it recommends anything, because material nobody has analysed yet is not missing evidence.

## When to reach for it

You invoke this by typing `/ask-mohsen`; the agent won't reach for it on its own. Reach for it when you are unsure where to start, or when someone has asked for research, a redesign or a feature and you want to know what step actually comes first.

## The routes

| Your situation | It sends you to |
| --- | --- |
| A requested feature or fix, and nobody has agreed what problem it solves | [whats-the-problem](whats-the-problem.md) |
| Tickets, interviews, recordings or survey answers nobody has interpreted | [synthesize](synthesize.md) |
| A decision needs an answer that nothing you hold can give | [plan-research](plan-research.md); [research-methods](research-methods.md) if you only need to pick a method; [desk-research](desk-research.md) for an external comparison |
| An agreed problem with competing ways to fix it | [explore-solutions](explore-solutions.md) |
| An existing screen or flow to review | [critique](critique.md) |
| One claim to check, or a team that won't adopt the findings | [evidence](evidence.md) or [stakeholders](stakeholders.md) |
| A plan or decision to stress-test before you present it | [sparring](sparring.md) |

If nothing blocks the work you asked for, it says so instead of prescribing a detour.

## Example

**The request:** 55% of sign-ups are abandoned, and the manager wants user interviews. Where to start?

**Before:** in the same simulated test, an earlier version of this skill went straight to planning a study.

**After:** the current version asked what the designer already had: 30 session recordings and 210 survey answers nobody had reviewed. It sent her to [synthesize](synthesize.md) first, and asked why an ID upload is required before a first booking, a rule that could change the advice.

**Why it matters:** interviews take weeks. The answer may already be on file.

## It's working if

- Its first reply asks what you already hold, by name: recordings, tickets, analytics, screenshots.
- It recommends one command, not a menu, and says what to bring to it.
- It asks about a product rule when the rule could change its advice (for example, why an ID upload is required before a first booking).

## Where it fits

The map over the whole set. Every other page points back here, so start here whenever you are unsure.

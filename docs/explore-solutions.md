**English** | [العربية](ar/explore-solutions.md)

## What it does

`explore-solutions` compares ways to fix an agreed problem that differ in how they work, not in how they look, recommends one, and defines the test that would reverse the choice. It always asks whether the problem would remain if the interface stayed the same but the underlying rule or process changed.

## When to reach for it

You invoke this by typing `/explore-solutions`; the agent won't reach for it on its own. Reach for it once the problem is agreed and there is more than one way to address it. If nobody has agreed the problem, it will send you to [whats-the-problem](whats-the-problem.md) first.

## Options that differ in mechanism

It does not produce five variants of the same screen. The options it weighs are of different kinds:

- **Do nothing**: the baseline every option must beat.
- **Fix the rule or process at its source**: when the fault lies there.
- **Change the interface**: when how information is shown or used is part of the problem.
- **Give people a control with a better default**: when people legitimately need different outcomes.

## Example

**The request:** insured customers cancel 35% of orders while waiting for insurance approval. The product manager wants a progress bar.

**Before:** in the same simulated test, an earlier version assumed the insurer caused the delay and recommended improving what the customer sees.

**After:** the current version asked about our own team first. The wait averaged 14 hours and most orders arrived after 4pm: does the team submit claims after 4pm? In that scenario it sent them twice a day, while the insurer answered within ten minutes.

**Why it matters:** a progress bar does not shorten the wait. The fix is how claims are sent, not the screen.

## It's working if

- "Do nothing" and a process or rule fix appear among the options.
- The recommendation states what it sacrifices.
- It names the riskiest assumption and the evidence that would reverse the choice, and asks whether you already have that evidence.
- It keeps a recommendation separate from approval.

## Where it fits

The last chain step: [whats-the-problem](whats-the-problem.md) → [synthesize](synthesize.md) or [plan-research](plan-research.md) → `explore-solutions`. It calls [product-model](product-model.md) and [sparring](sparring.md), and reaches for [prototype](prototype.md) only when experiencing the interaction could change the choice. [ask-mohsen](ask-mohsen.md) routes you if you are unsure.

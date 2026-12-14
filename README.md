# Mohsen UX Skills

Agent skills for real UX and product design work, modeled on [mattpocock/skills](https://github.com/mattpocock/skills).

## Philosophy

- **Small and composable.** Each skill does one job; none of them owns your whole process.
- **Each skill fixes a failure we actually hit.** No skill is built for a hypothetical problem.
- **Teach judgment, not paperwork.** Ask what would change the recommendation. Use expert methods where they distinguish options. A conversation can supply the same context as a file.
- **Rigor matches risk.** Research depth follows the cost of being wrong (see [ADR 0001](docs/adr/0001-rigor-matches-risk.md)).
- **Persuasion is a thread, not a stage.** Involve decision-makers where their participation changes adoption (see [ADR 0002](docs/adr/0002-persuasion-is-a-thread.md)).
- **Facts are the agent's job; decisions are yours.**

## Skills

V2 candidate, not yet benchmarked. See [gap register and acceptance criteria](docs/V2.md).

| Skill | Invoked by | What it does |
|---|---|---|
| [`ask-mohsen`](skills/ask-mohsen/SKILL.md) | you | Router: tells you where to start |
| [`grill-problem`](skills/grill-problem/SKILL.md) | you | Turns a vague or prescribed request into an evidence-tagged problem brief |
| [`plan-research`](skills/plan-research/SKILL.md) | you | Choose the smallest useful study, with optional requests and guides |
| [`grilling`](skills/grilling/SKILL.md) | you or the agent | The interview primitive: one question at a time, recommendations, facts vs decisions |
| [`evidence`](skills/evidence/SKILL.md) | you or the agent | Distinguish occurrence, breadth and cause; trace claims to sources |
| [`research-methods`](skills/research-methods/SKILL.md) | you or the agent | Which method for which question, depth by stakes, research without user access |
| [`stakeholders`](skills/stakeholders/SKILL.md) | you or the agent | Bring decision-makers into the research so they adopt it (Tomer Sharon) |
| [`product-model`](skills/product-model/SKILL.md) | you or the agent | Check product rules, affected actors and alternate journeys before deciding |
| [`desk-research`](skills/desk-research/SKILL.md) | you or the agent | Compare external patterns and their limits |
| [`synthesize`](skills/synthesize/SKILL.md) | you | Check whether observations support a shared opportunity |
| [`explore-solutions`](skills/explore-solutions/SKILL.md) | you | Compare alternatives and design a test |
| [`prototype`](skills/prototype/SKILL.md) | you or the agent | Match fidelity to uncertainty and verify interactive paths |
| [`critique`](skills/critique/SKILL.md) | you or the agent | Inspect decisions, accessibility and recovery against evidence |

The full map of planned skills is in [docs/MAP.md](docs/MAP.md).

## Install

Real work happens in `~/Projects/Mohsen-Skills-Playground`, which links every skill from this repo into its `.claude/skills/`. When adding a skill, link it there too.

## Credits

`grilling` is adapted from Matt Pocock's skills (MIT).

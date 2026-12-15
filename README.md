# Mohsen UX Skills

Agent skills for real UX and product design work, modeled on [mattpocock/skills](https://github.com/mattpocock/skills).

## Philosophy

- **Small and composable.** Each skill does one job; none of them owns your whole process.
- **Each skill fixes a failure we actually hit.** No skill is built for a hypothetical problem.
- **Teach judgment, not paperwork.** Ask what would change the recommendation. Use expert methods where they distinguish options. A conversation can supply the same context as a file.
- **Rigor matches risk.** Research depth follows the cost of being wrong (see [ADR 0001](docs/adr/0001-rigor-matches-risk.md)).
- **Persuasion is a thread, not a stage.** Involve decision-makers where their participation changes adoption (see [ADR 0002](docs/adr/0002-persuasion-is-a-thread.md)).
- **Facts are the agent's job; decisions are yours.**

## How to use

Start every piece of work by typing one of five commands. Each one asks what you already have before it does anything, calls the supporting skills itself, keeps its chat reply short, and writes the full reasoning to a file under `problems/<feature>/`.

| Type | When | Bring | You get |
|---|---|---|---|
| `/ask-mohsen` | You don't know where to start | The situation and whatever you already hold | One next command, why it fits, and what to bring to it |
| `/grill-problem` | Someone asked for a feature or fix and nobody has agreed the problem | The request and who asked | A framing, the one question that changes it, and the cheapest check (`BRIEF.md`) |
| `/plan-research` | A decision needs an answer nothing you hold can give | The decision and existing studies, tickets, analytics | The riskiest assumption, the method, who to observe, and which result leads to which action (`RESEARCH-PLAN.md`) |
| `/synthesize` | You have tickets, interviews, recordings or survey answers nobody has interpreted | The material and how it was selected | Traceable opportunities, the rival explanation, and the next check (`OPPORTUNITIES.md`) |
| `/explore-solutions` | The problem is agreed and there are competing ways to fix it | The problem, constraints and options already considered | Options that differ in mechanism, one recommendation with what it sacrifices, and the test that would reverse it (`DECISIONS.md`) |

A typical path: `/grill-problem` → `/synthesize` or `/plan-research` → `/explore-solutions`. Answer the agent's questions from what you actually know; "I don't know" is a useful answer. Facts are the agent's job, decisions stay with you.

## Skills

The five commands above are invoked only by you. The rest are disciplines the commands call, and the agent may also use them on its own.

| Skill | Invoked by | What it does |
|---|---|---|
| [`ask-mohsen`](skills/ask-mohsen/SKILL.md) | you | Router: tells you where to start |
| [`grill-problem`](skills/grill-problem/SKILL.md) | you | Finds the real problem behind a request or prescribed solution |
| [`plan-research`](skills/plan-research/SKILL.md) | you | Plans the smallest research that can change a decision |
| [`synthesize`](skills/synthesize/SKILL.md) | you | Turns evidence into traceable opportunities and competing explanations |
| [`explore-solutions`](skills/explore-solutions/SKILL.md) | you | Compares materially different approaches and defines a test |
| [`product-model`](skills/product-model/SKILL.md) | you or the agent | Traces who acts next, what each party can refuse, and where the business gains or loses |
| [`evidence`](skills/evidence/SKILL.md) | you or the agent | Separates observed from claimed; traces claims to sources |
| [`sparring`](skills/sparring/SKILL.md) | you or the agent | A sparring partner for your decisions: one question at a time, with a recommendation; facts vs decisions |
| [`research-methods`](skills/research-methods/SKILL.md) | you or the agent | Which method for which question, depth by stakes, research without user access |
| [`stakeholders`](skills/stakeholders/SKILL.md) | you or the agent | Brings decision-makers into the research so they adopt it (Tomer Sharon) |
| [`desk-research`](skills/desk-research/SKILL.md) | you or the agent | Compares external patterns and their limits |
| [`prototype`](skills/prototype/SKILL.md) | you or the agent | Matches fidelity to uncertainty and verifies interactive paths |
| [`critique`](skills/critique/SKILL.md) | you or the agent | Inspects decisions, accessibility and recovery against evidence |

The entry commands were tested in simulated sessions on Opus, where a person answers only from a facts file written beforehand; every change answers a failure observed in a session. Gap register: [docs/V2.md](docs/V2.md).

The full map of planned skills is in [docs/MAP.md](docs/MAP.md).

## Install

Copy the `skills/` folder into your project's `.claude/skills/` (or `~/.claude/skills/` to use it everywhere), then start with `/ask-mohsen`.

```sh
git clone https://github.com/<you>/mohsen-ux-skills
cp -R mohsen-ux-skills/skills/* your-project/.claude/skills/
```

Inside this repo the skills are already linked under `.claude/skills/`.

## Status

Early. The entry commands were refined in simulated sessions, not yet in sustained real work. If a skill reasons badly on your problem, open an issue with what you asked, what it did, and what a good designer would have done.

## Credits and license

MIT, see [LICENSE](LICENSE). `sparring` is adapted from Matt Pocock's `grilling` skill (MIT); see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

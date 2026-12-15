# Writing docs pages

Every skill has a human-facing page at `docs/<skill-name>.md`. The page is not the skill and not a copy of `SKILL.md`. Its job is to relieve the reader's memory: user-invoked skills never fire on their own, so the reader has to remember they exist and when to reach for them. Each page orients one reader around one skill; together the pages work as a router, with `ask-mohsen` as the map.

Act whenever a skill is added, renamed, or changes behaviour: create, move or re-sync its page. A removed skill keeps its page, opened with `> **Archived.**` and the replacement.

There is no H1; GitHub shows the file name. Links between pages are relative (`[synthesize](synthesize.md)`). A page carries no install commands; those live in the README.

## Page structure

Keep this order. `What it does`, `When to reach for it` and `Where it fits` appear on every page; the rest only when the skill earns them.

- **What it does.** The skill's one-sentence job, then the single fact that makes it behave differently from the obvious default, as plain prose.
- **When to reach for it.** Invocation mode ("You invoke this by typing `/name`; the agent won't reach for it on its own" or "Type `/name`, or the agent reaches for it when a task fits"), then the trigger boundary. Where a sibling is confusable, a table: situation → skill.
- **Free-form middle.** One or two short sections in the skill's own vocabulary that surface its leading idea.
- **Example** (`## مثال` in Arabic). Only when a session shows the skill at work. Four labelled parts: **The request**; **Before** (the earlier skill version in the same test) or, when no comparison was run, **The risk** (what could go wrong, never a claim about untested agents); **After** or **With the skill**, naming the session type; **Why it matters** in one line. Omit the section rather than invent an example.
- **Common questions.** Only questions actually observed (sessions, issues, changelog), sharpest first. Omit the heading when there are none; never pad.
- **It's working if.** Signals the reader can check in their own session without opening `SKILL.md`.
- **Where it fits.** Its role (entry point, discipline called by entry points, standalone), the one or two neighbours that matter with a reason, and a pointer to [ask-mohsen](../docs/ask-mohsen.md).

## Conventions

- Explain the why, not the steps. Never reproduce the `SKILL.md` procedure.
- Never name the author or attribute opinions. Name the method's source where the skill uses it (Braun and Clarke, Tomer Sharon).
- Examples come from sessions and describe what the agent did. Never present a simulated session as real-world validation.
- Branches go in a table or a list, never a paragraph.

## Arabic pages

Each page has an Arabic counterpart at `docs/ar/<skill-name>.md`, opened with a language switcher (`[English](../<name>.md) | **العربية**`; the English page links back to `ar/<name>.md`). Write simple Modern Standard Arabic that any Arabic reader understands, not a regional dialect. Keep skill names, commands and file names in English; a short gloss in everyday words is fine where it helps (`sparring`: «التحشير»). Translate meaning, not word order, and never add a claim the English page does not make.

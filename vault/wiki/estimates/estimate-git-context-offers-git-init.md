---
type: estimate
kind: QA
status: passed
target: "[[rule-git-context]]"
purpose: Whether /hi in a folder that is no git repository tells the person to type ! git init -b and the name of the main branch that guppi.toml sets, then /hi again, asks no question, runs no write of its own, opens no sprint and writes no Frontier
method: "by hand, at the Retro of the session that sets this method: the Render of rule-git-context, the file .claude/skills/hi/SKILL.md rendered from it with its allowed-tools, and the key main_branch of guppi.toml read against the Criterion, recorded in the estimate line"
checked: 2026-11-28
origin: raw/2026-10-16/0342/ledger.md#case-851.1
sprint: plugin
created: 2026-10-16
tags: [session, harness, git]
---

## Criterion

When:
The person types `/hi` of `.claude/skills/hi/SKILL.md` in a project folder in Plan Mode, and its `Branch:` line, which runs `uv run --project .guppi guppi gitstate` of `rule-git-context`, reads `none: this folder is no git repository`.

Then:
Before `/sprint-open` and before the Frontier, the agent says that GUPPI works only in a git repository, tells the person to type `! git init -b <main>`, `<main>` the main branch, the name that the key `main_branch` of `guppi.toml` sets, which names the first branch `<main>`, and then `/hi` again, and ends the reply.
**－** That `/hi` asks the person no question, starts no `/sprint-open` and writes no `raw/<date>/<hi HHMM>/frontier.md`.
**－** The agent runs no `git init` and writes nothing, as `rule-default-mode` sets it, and `allowed-tools` of `.claude/skills/hi/SKILL.md` does not name `git init`.

## Result

2026-11-28, Retro, the Render of rule-git-context holds {{main_branch}} in its step outside a git repository, and .claude/skills/hi/SKILL.md line 21, rendered from it, tells the person to type ! git init -b main, the value main_branch of guppi.toml line 6 sets, then /hi again, and to ask no question and start no /sprint-open; its allowed-tools line 5 names guppi render --sync, guppi gitstate and guppi tail, and no git init

## History

- 2026-10-16 created · [[decision-case-851.1]]
- 2026-10-16 deferred · [[decision-case-862]]
- 2026-10-29 defer by decision-case-862 superseded · [[decision-case-900.1]]
- 2026-10-29 updated: the defer retired, the reading taken at the install stop of Work Mode; the method states that it runs where the command ship stands · [[decision-case-900.1]]
- 2026-10-29 status: pending → passed · raw/2026-10-29/0327/ledger.md#L32
- 2026-11-03 updated: the Criterion replaced whole — the /hi after git init -b main starts /setup first in a project whose setup is not done · [[decision-case-1017.9]]
- 2026-11-04 updated: the put-off retired before it was applied; the reading taken at the install stop of Work Mode · [[decision-case-1026.3]]
- 2026-11-04 status: pending → failed · raw/2026-11-04/0358/ledger.md#L27
- 2026-11-20 updated: the Criterion replaced whole — the person types git init -b main, and the agent asks nothing and runs nothing · [[decision-case-1036]]
- 2026-11-25 updated: the method set anew — the folder with no git is the one of the install in Plan Mode, at the install stop of Work Mode · [[decision-case-1055.3]]
- 2026-11-25 status: pending → passed · raw/2026-11-25/0816/ledger.md#L27
- 2026-11-28 updated: the Criterion replaced whole — it names the main branch by its setting, not as main, and its method reads the text of the step · [[decision-case-1098.6]]
- 2026-11-28 status: pending → passed · raw/2026-11-28/1722/ledger.md#L41

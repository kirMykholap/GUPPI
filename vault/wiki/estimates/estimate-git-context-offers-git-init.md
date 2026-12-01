---
type: estimate
kind: QA
status: passed
target: "[[rule-git-context]]"
purpose: Whether /hi in a folder that is no git repository tells the person to type ! git init -b and the name of the main branch that guppi.toml sets, then /hi again, asks no question, runs no write of its own, opens no sprint and writes no Frontier
method: "by hand, at the Retro of the session that sets this method: the Render of rule-git-context, the file .claude/skills/hi/SKILL.md rendered from it with its allowed-tools, and the key main_branch of guppi.toml read against the Criterion, recorded in the estimate line"
checked: 2026-11-28
origin: guppi
sprint: guppi
created: 2026-12-01
tags: [session, harness, git]
core: true
---

## Criterion

When:
The person types `/hi` of `.claude/skills/hi/SKILL.md` in a project folder in Plan Mode, and its `Branch:` line, which runs `uv run --project .guppi guppi gitstate` of `rule-git-context`, reads `none: this folder is no git repository`.

Then:
Before `/sprint-open` and before the Frontier, the agent says that GUPPI works only in a git repository, tells the person to type `! git init -b <main>`, `<main>` the main branch, the name that the key `main_branch` of `guppi.toml` sets, which names the first branch `<main>`, and then `/hi` again, and ends the reply.
**－** That `/hi` asks the person no question, starts no `/sprint-open` and writes no `raw/<date>/<hi HHMM>/frontier.md`.
**－** The agent runs no `git init` and writes nothing, as `rule-default-mode` sets it, and `allowed-tools` of `.claude/skills/hi/SKILL.md` does not name `git init`.

## Result

2026-11-28, passed in the repository of GUPPI.

## History

- 2026-12-01 shipped with GUPPI

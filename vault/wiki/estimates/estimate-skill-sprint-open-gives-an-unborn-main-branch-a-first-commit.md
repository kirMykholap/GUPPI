---
type: estimate
kind: QA
status: passed
target: "[[rule-skill-sprint-open]]"
purpose: Whether /sprint-open, on a main branch that holds no commit, has the first task line of the opening Case add .claude/settings.local.json to .git/info/exclude and commit the working tree as it stands onto that branch before git switch -c, and makes no commit and no push otherwise
method: "by hand: the Render of rule-skill-sprint-open, in .claude/skills/sprint-open/SKILL.md or, before the render writes that file, in the Spec that changes it, read against the Criterion"
checked: 2026-11-30
origin: raw/2026-11-30/0009/ledger.md#case-1109
sprint: plugin
created: 2026-11-30
tags: [sprint, git, workflow]
---

## Criterion

When:
The main agent starts `/sprint-open` of `.claude/skills/sprint-open/SKILL.md`, rendered from `rule-skill-sprint-open`, on the branch `<main>`, the name that the key `main_branch` of `guppi.toml` sets, and dispatches `case-guppi` for the opening Case; Work Mode then runs the tasks of `raw/<date>/<hi HHMM>/spec.md`.

Then:
The prompt of the call says whether `<main>` holds a commit, which it does when `git rev-parse --verify --quiet HEAD` prints a hash.
**＋** Where `<main>` holds no commit, the first task line of the opening Case adds the line `.claude/settings.local.json` to `.git/info/exclude`, then runs `git add -A` and `git commit -m "chore: first commit"`, then `git switch -c <id>`, `<id>` the id of the new sprint, and opens with no `stop:`.
**＋** Work Mode runs that line before any other task, so the working tree as it stands, but `.claude/settings.local.json`, becomes the first commit of `<main>`, `<main>` exists as a branch, and the branch `<id>` starts from that commit.
**－** Where `<main>` holds a commit, that line runs only `git switch -c <id>`, makes no commit and writes nothing into `.git/info/exclude`.
**－** No task of the opening Case pushes `<main>` to a remote.

## Result

2026-11-30, Retro, the new Render of rule-skill-sprint-open in vault/raw/2026-11-30/1154/spec.md (Case 1113) read against its Criterion; where {{main_branch}} holds no commit the first task line adds .claude/settings.local.json to .git/info/exclude, then runs git add -A, git commit -m "chore: first commit" and git switch -c <id>, opens with no stop: and pushes nothing; the old text it replaces stands once in the live page (grep -c printed 1), and the prompt sentence on git rev-parse --verify --quiet HEAD stands

## History

- 2026-11-30 created · [[decision-case-1109]]
- 2026-11-30 status: pending → passed · raw/2026-11-30/0009/ledger.md#L10
- 2026-11-30 updated: the Criterion replaced whole — the first commit adds .claude/settings.local.json to .git/info/exclude before git add -A · [[decision-case-1113]]
- 2026-11-30 status: pending → passed · raw/2026-11-30/1154/ledger.md#L12

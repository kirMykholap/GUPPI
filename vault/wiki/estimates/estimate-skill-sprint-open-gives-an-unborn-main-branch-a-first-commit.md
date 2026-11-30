---
type: estimate
kind: QA
status: passed
target: "[[rule-skill-sprint-open]]"
purpose: Whether /sprint-open, on a main branch that holds no commit, has the first task line of the opening Case commit the working tree as it stands onto that branch before git switch -c, and makes no commit and no push otherwise
method: "by hand: the Render of rule-skill-sprint-open, in .claude/skills/sprint-open/SKILL.md or, before the render writes that file, in the Spec that changes it, read against the Criterion"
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
**＋** Where `<main>` holds no commit, the first task line of the opening Case runs `git add -A` and `git commit -m "chore: first commit"`, then `git switch -c <id>`, `<id>` the id of the new sprint, and opens with no `stop:`.
**＋** Work Mode runs that line before any other task, so the working tree as it stands becomes the first commit of `<main>`, `<main>` exists as a branch, and the branch `<id>` starts from that commit.
**－** Where `<main>` holds a commit, that line runs only `git switch -c <id>` and makes no commit.
**－** No task of the opening Case pushes `<main>` to a remote.

## Result

2026-11-30, Retro, by hand: the new Render text of rule-skill-sprint-open in vault/raw/2026-11-30/0009/spec.md (Case 1109) read against the Criterion — the prompt says whether {{main_branch}} holds a commit by `git rev-parse --verify --quiet HEAD`; where it holds none, the first task line runs `git add -A` and `git commit -m "chore: first commit"` then `git switch -c <id>`, opens with no `stop:`, and Work Mode runs it first; otherwise the line runs only `git switch -c <id>`; no task pushes {{main_branch}} to a remote

## History

- 2026-11-30 created · [[decision-case-1109]]
- 2026-11-30 status: pending → passed · raw/2026-11-30/0009/ledger.md#L10

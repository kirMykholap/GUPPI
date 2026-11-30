---
type: estimate
kind: QA
status: pending
target: "[[rule-skill-merge-main]]"
purpose: Whether /merge-main takes the base of its file lists from the commits of main on GitHub that the branch holds, not from the local origin/main, and stops on a cut list
method: "by hand, after the next /merge-main: its raw/<date>/<hi HHMM>/merge.md, the commands it records and the Render of rule-skill-merge-main read against the Criterion"
origin: raw/2026-12-01/0033/ledger.md#case-1123
sprint: plugin
created: 2026-12-01
tags: [git, workflow]
---

## Criterion

When:
The main agent runs step 3 of `.claude/skills/merge-main/SKILL.md`, rendered from `rule-skill-merge-main`, at `/merge-main`, after step 2 read the commit of `main` on GitHub.

Then:
The main agent takes the base from the latest commits of `main` that `gh api` lists on GitHub: the newest of them that the branch holds.
**＋** The main agent does not read the local `origin/main` for the base.
**＋** The file lists written into `raw/<date>/<hi HHMM>/merge.md` start from that base.
**＋** The main agent runs the commands of the skill in the Bash tool.
**－** When the branch holds no listed commit, or more than one newest commit is left, the main agent writes that into `merge.md`, builds no Case and tells the person.
**－** When the compare of GitHub names 300 files, the main agent writes into `merge.md` that the list may be cut, builds no Case and tells the person.
**－** Before the merge Case is ratified, nothing is written into `.git` and no `git fetch` runs.

## History

- 2026-12-01 created · [[decision-case-1123]]

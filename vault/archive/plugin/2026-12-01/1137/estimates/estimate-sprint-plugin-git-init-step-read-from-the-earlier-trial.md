---
type: estimate
kind: QA
status: archived
target: "[[entity-sprint-plugin]]"
purpose: Whether the saved transcript of the earlier trial install into a folder that was no git repository shows /hi telling the person to type ! git init -b main, the person's command making the repository in Plan Mode, and the next /hi printing main and going on
method: "by hand, at the Retro of the session that sets this method: the transcript ~/.claude/projects/C--tmp-guppi-1055-p1-code/e3d24d1f-917e-441b-b0ff-4f7de6f018ec.jsonl read against the Criterion by a Grep with lines of context, recorded in the estimate line"
origin: raw/2026-11-28/1722/ledger.md#case-1098.7
sprint: plugin
created: 2026-11-28
tags: [sprint, git, plugin]
once: true
---

## Criterion

When:
Someone reads the saved transcript `~/.claude/projects/C--tmp-guppi-1055-p1-code/e3d24d1f-917e-441b-b0ff-4f7de6f018ec.jsonl` of a trial install of the plugin `guppi` into a folder that was no git repository, where the name of the main branch is `main`, the name taken when no name is set.

Then:
In that transcript, the first `/hi` prints `Branch: none: this folder is no git repository`, and its reply tells the person to type `! git init -b main` and then `/hi` again, asks no question and starts no `/sprint-open`.
**＋** The person's `! git init -b main` runs in Plan Mode as the person's own shell command and makes the repository.
**＋** The next `/hi` prints `main` under `Branch:` and goes on as `rule-skill-hi` sets it.
**－** The agent runs no `git init` itself.

## Result

2026-11-28, Retro, ~/.claude/projects/C--tmp-guppi-1055-p1-code/e3d24d1f-917e-441b-b0ff-4f7de6f018ec.jsonl by Grep: lines 11 and 38, the first /hi prints Branch: none: this folder is no git repository; line 50, its reply tells the person to type ! git init -b main and then /hi again, asks no question and starts no /sprint-open; lines 64 to 66, permissionMode plan, the person's <bash-input>git init -b main</bash-input> prints Initialized empty Git repository in C:/tmp/guppi-1055/p1-code/.git/; line 78, the next /hi prints Branch: main and goes on, the Skill sprint-open called at line 279; no Bash call of the agent between lines 38 and 63 runs git init

## History

- 2026-11-28 created · [[decision-case-1098.7]]
- 2026-11-28 status: pending → passed · raw/2026-11-28/1722/ledger.md#L42
- 2026-12-01 status: passed → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

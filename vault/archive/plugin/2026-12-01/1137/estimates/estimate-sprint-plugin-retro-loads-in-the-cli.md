---
type: estimate
kind: QA
status: archived
target: "[[entity-sprint-plugin]]"
purpose: Whether /retro, called by the agent at the end of /work in the Claude Code CLI, loads whatever guppi test and guppi style find, its lines Tests and Style each ending with the line that names the exit code
method: "by hand, after the librarian's run of the session that sets this method and a later call of /retro by the agent at the end of /work in the Claude Code CLI, in the repository of GUPPI or in a project installed from a copy that uv run --project .guppi guppi ship --allow-draft wrote after that run, its .claude/skills/retro/SKILL.md holding the allowed-tools line of its three commands: the transcript of that session under ~/.claude/projects/ read against the Criterion, the skill loaded and its lines Tests and Style each ending with the line exit code: <n>, recorded in the estimate line with the transcript named"
checked: 2026-11-29
origin: raw/2026-11-26/2333/ledger.md#case-1072.2
sprint: plugin
created: 2026-11-26
tags: [sprint, session, harness]
once: true
---

## Criterion

When:
In the Claude Code CLI, after the librarian's run of the session that last replaced this Criterion, the agent calls `/retro` of `.claude/skills/retro/SKILL.md` on `PreToolUse Skill` at the end of `/work`, in the repository of GUPPI or in a project installed from a copy that `uv run --project .guppi guppi ship --allow-draft` wrote after that run.

Then:
The skill loads, whatever `uv run --project .guppi guppi test` and `uv run --project .guppi guppi style` find.
**＋** Its lines Tests and Style each come back with the output of its command and a last line `exit code: <n>`, and the agent takes each failing test and each style finding from them.
**－** A call of a `.claude/skills/retro/SKILL.md` whose frontmatter holds no `allowed-tools` line of its three commands is no reading of this check.

## Result

2026-11-29, transcript ~/.claude/projects/C--PROJECTS-guppi-master-1943/a47e3c40-089d-4cd9-8d49-b7a73bb9d09c.jsonl (entrypoint cli, 407 records), project installed from the copy of guppi ship --allow-draft written after the librarian's run of 0238, its .claude/skills/retro/SKILL.md holding allowed-tools for guppi test --exit-zero, guppi style --exit-zero and guppi tail: the agent called Skill retro at the end of /work (line 936), the skill loaded, its Tests line ended "2009 passed, 16 skipped in 51.86s" then "exit code: 0", and its Style line "All checks passed! 541 files already formatted" then "exit code: 0"

## History

- 2026-11-27 created · [[decision-case-1072.2]]
- 2026-11-28 status: pending → failed · raw/2026-11-28/1722/ledger.md#L15
- 2026-11-29 updated: the Criterion replaced whole — the reading takes a call after the allowed-tools line of /retro, in a project whose skill holds that line; the method set again with the same limits · [[decision-case-1104]]
- 2026-11-30 updated: taken up for one trial in the CLI on master, session 2026-11-29/1943 · [[decision-case-1106]]
- 2026-11-30 status: pending → passed · raw/2026-11-29/1943/ledger.md#L12
- 2026-12-01 status: passed → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

---
type: estimate
kind: QA
status: passed
target: "[[rule-retro]]"
purpose: Whether the allowed-tools line of /retro names its three commands as its lines Tests, Style and Ledger write them, and no other command
method: "by hand: the frontmatter of .claude/skills/retro/SKILL.md as rendered, or, at the Retro of the session that changes it, the new Render of rule-retro in the Spec, read against the Criterion, recorded in the estimate line"
origin: guppi
sprint: guppi
created: 2026-12-01
tags: [session, workflow, harness]
core: true
---

## Criterion

When:
Someone reads the frontmatter of `.claude/skills/retro/SKILL.md` after `uv run --project .guppi guppi render` writes it from the Render of `rule-retro`.

Then:
The frontmatter holds an `allowed-tools` line that names `Bash(uv run --project .guppi guppi test --exit-zero)`, `Bash(uv run --project .guppi guppi style --exit-zero)` and `Bash(uv run --project .guppi guppi tail)`.
**＋** Each command it names is written as the line Tests, Style or Ledger of the skill writes it.
**－** The line names no other command.

## Result

2026-11-28, passed in the repository of GUPPI.

## History

- 2026-12-01 shipped with GUPPI

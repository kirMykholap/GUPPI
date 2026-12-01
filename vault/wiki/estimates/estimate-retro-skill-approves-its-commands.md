---
type: estimate
kind: QA
status: passed
target: "[[rule-retro]]"
purpose: Whether the allowed-tools line of /retro names its three commands as its lines Tests, Style and Ledger write them, and no other command
method: "by hand: the frontmatter of .claude/skills/retro/SKILL.md as rendered, or, at the Retro of the session that changes it, the new Render of rule-retro in the Spec, read against the Criterion, recorded in the estimate line"
origin: raw/2026-11-28/1722/ledger.md#case-1099.1
sprint: plugin
created: 2026-11-28
tags: [session, workflow, harness]
---

## Criterion

When:
Someone reads the frontmatter of `.claude/skills/retro/SKILL.md` after `uv run --project .guppi guppi render` writes it from the Render of `rule-retro`.

Then:
The frontmatter holds an `allowed-tools` line that names `Bash(uv run --project .guppi guppi test --exit-zero)`, `Bash(uv run --project .guppi guppi style --exit-zero)` and `Bash(uv run --project .guppi guppi tail)`.
**＋** Each command it names is written as the line Tests, Style or Ledger of the skill writes it.
**－** The line names no other command.

## Result

2026-11-28, Retro, the new Render of rule-retro in vault/raw/2026-11-28/1722/spec.md, Case 1099.1: its frontmatter adds allowed-tools: Bash(uv run --project .guppi guppi test --exit-zero), Bash(uv run --project .guppi guppi style --exit-zero), Bash(uv run --project .guppi guppi tail), each written as the lines Tests, Style and Ledger of rule-retro write them (lines 31, 33, 35), and no other command

## History

- 2026-11-28 created · [[decision-case-1099.1]]
- 2026-11-28 status: pending → passed · raw/2026-11-28/1722/ledger.md#L43

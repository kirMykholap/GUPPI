---
type: estimate
kind: QA
status: passed
target: "[[rule-work-mode]]"
purpose: Whether the allowed-tools line of /work names its two guppi commands as its lines Tests and Lint write them, and no other command
method: "by hand: the frontmatter of .claude/skills/work/SKILL.md as rendered, or, at the Retro of the session that changes it, the new Render of rule-work-mode in the Spec, read against the Criterion, recorded in the estimate line"
origin: raw/2026-11-28/1722/ledger.md#case-1099.2
sprint: plugin
created: 2026-11-28
tags: [session, workflow, harness]
---

## Criterion

When:
Someone reads the frontmatter of `.claude/skills/work/SKILL.md` after `uv run --project .guppi guppi render` writes it from the Render of `rule-work-mode`.

Then:
The frontmatter holds an `allowed-tools` line that names `Bash(uv run --project .guppi guppi test --exit-zero)` and `Bash(uv run --project .guppi guppi check --exit-zero)`.
**＋** Each command it names is written as the line Tests or Lint of the skill writes it.
**－** The line names no other command, `git branch --show-current` of the line Branch included.

## Result

2026-11-28, Retro, the new Render of rule-work-mode in vault/raw/2026-11-28/1722/spec.md, Case 1099.2: its frontmatter adds allowed-tools: Bash(uv run --project .guppi guppi test --exit-zero), Bash(uv run --project .guppi guppi check --exit-zero), each written as the lines Tests and Lint of rule-work-mode write them (lines 36, 38), and no other command, git branch --show-current of the line Branch not among them

## History

- 2026-11-28 created · [[decision-case-1099.2]]
- 2026-11-28 status: pending → passed · raw/2026-11-28/1722/ledger.md#L44

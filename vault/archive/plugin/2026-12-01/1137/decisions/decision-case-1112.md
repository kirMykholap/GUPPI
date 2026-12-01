---
type: decision
case: "1112"
status: archived
create: ["[[estimate-clean-branch-copy-passes-its-lint]]"]
update: ["[[estimate-plan-mode-verified]]", "[[rule-clean-branch]]"]
supersedes: ["[[decision-case-1110]]"]
origin: raw/2026-11-30/0009/ledger.md#case-1112
sprint: plugin
created: 2026-11-30
tags: [ci, plugin, session, workflow, git]
---

## Problem

The lint test of the clean version fails on two more findings than the Case foresaw: the build drops the empty `children` of a MOC whose children stay here, and the bare copy holds no `guppi.toml`, which a project gets at its first session start. The promise that lint over the copy prints no line needs both fixed before it can pass.

## Recommend

- **What the test lints for the missing guppi.toml**
  - Recommended: (a) the test runs the copy's own `guppi render --sync` in it before lint, as the `SessionStart` hook of an installed project does; the build stays as it is.
  - Answer: (a), the recommended option.
- **How the sprint page kind keeps its children list**
  - Recommended: (a) the build keeps an empty `children` list where it keeps none of its pages, as `guppi generate` writes on a new MOC.
  - Answer: (a), the recommended option.

## History

- 2026-11-30 created · raw/2026-11-30/0009/ledger.md#case-1112
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

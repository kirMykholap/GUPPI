---
type: decision
case: "1113"
status: archived
update: ["[[rule-skill-sprint-open]]", "[[estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit]]"]
origin: raw/2026-11-30/1154/ledger.md#case-1113
sprint: plugin
created: 2026-11-30
tags: [sprint, workflow, harness, git]
---

## Problem

On a folder that became a git repository after Claude Code wrote `.claude/settings.local.json`, the first commit of `/sprint-open` may take that personal file into the main branch, and no ignore line takes it out later.

## Recommend

- **How the first commit keeps `.claude/settings.local.json` out**
  - Recommended: (c) the first-commit line first adds `.claude/settings.local.json` to `.git/info/exclude`.
  - Answer: agreed, (c).

## History

- 2026-11-30 created · raw/2026-11-30/1154/ledger.md#case-1113
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

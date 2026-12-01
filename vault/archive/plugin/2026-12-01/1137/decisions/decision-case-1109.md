---
type: decision
case: "1109"
status: archived
create: ["[[estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit]]"]
update: ["[[rule-skill-sprint-open]]"]
origin: raw/2026-11-30/0009/ledger.md#case-1109
sprint: plugin
created: 2026-11-30
tags: [sprint, git, workflow, harness]
---

## Problem

In a project made by `git init`, the main branch holds no commit when the first sprint branch is made, so the main branch never exists, and the steps that later need it fail.

## Recommend

- **Which Case makes the first commit on the main branch**
  - Recommended: (a) the opening Case, in its first task line, before `git switch -c <id>`.
  - Answer: (a), the opening Case.
- **What the first commit holds**
  - Recommended: (b) the working tree as it stands, by `git add -A` and a plain `git commit`.
  - Answer: (b), the working tree as it stands.
- **Whether this Case also pushes the main branch to GitHub**
  - Recommended: (a) left out of this Case.
  - Answer: (a), left out of this Case.

## History

- 2026-11-30 created · raw/2026-11-30/0009/ledger.md#case-1109
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

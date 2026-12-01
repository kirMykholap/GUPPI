---
type: decision
case: "1106"
status: archived
update: ["[[estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main]]", "[[estimate-sprint-plugin-retro-loads-in-the-cli]]"]
origin: raw/2026-11-29/1943/ledger.md#case-1106
sprint: plugin
created: 2026-11-29
tags: [sprint, git, plugin, session, harness]
---

## Problem

Two one-off checks of the sprint need a trial that this session cannot give in its own client, and each is archived as not passed if no trial comes before the close.

## Recommend

- **One trial session or two**
  - Recommended: (a) one trial in the CLI, in a fresh project made by `git init -b master`, through `/work`, `/retro` and the librarian's run.
  - Answer: agreed, (a); each step by hand is to be a `stop:` task that gives the person instructions.
- **What happens when a check fails**
  - Recommended: (a) record the failed reading and a lesson, and leave the fix to a later Case.
  - Answer: agreed, (a).

## History

- 2026-11-30 created · raw/2026-11-29/1943/ledger.md#case-1106
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

---
type: decision
case: "1099"
status: archived
children: ["[[decision-case-1099.1]]", "[[decision-case-1099.2]]"]
origin: raw/2026-11-28/1722/ledger.md#case-1099
sprint: plugin
created: 2026-11-28
tags: [session, workflow, harness, render]
---

## Problem

In auto mode, `/retro` and `/work` load without the output of their commands, because no rule approves those commands, and the agent has to run them itself.

## Recommend

- **What changes so that /retro gets the output of its commands**
  - Recommended: (a) the skill approves its own three commands by an `allowed-tools` line in the Render of `rule-retro`.
  - Answer: agreed, (a).
- **Whether /work takes the same change in this Case**
  - Recommended: (a) yes, a second part of this Case: an `allowed-tools` line in the Render of `rule-work-mode` that names its two `guppi` commands.
  - Answer: agreed, (a).

## History

- 2026-11-28 created · raw/2026-11-28/1722/ledger.md#case-1099
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

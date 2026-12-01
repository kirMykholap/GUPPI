---
type: decision
case: "1046"
status: archived
create: ["[[estimate-sprint-plugin-done-counts-a-one-off-reading]]"]
update: ["[[entity-sprint-plugin]]"]
origin: raw/2026-11-25/0605/ledger.md#case-1046
sprint: plugin
created: 2026-11-25
tags: [sprint, workflow]
---

## Problem

The sprint page asks every Estimate to pass, while a one-off Estimate of a past event that failed can never pass, though the close already settles it.

## Recommend

- **What happens to the failed one-off check of the sprint page**
  - Recommended: (b) make done mean read for a one-off check; the failure stays as the record.
  - Answer: agreed, (b).
- **Whether `guppi check` stops showing red for a failed one-off check**
  - Recommended: (a) keep the red line until the close.
  - Answer: agreed, (a).
- **Whether the sprint page can reach the status "built" with a failed one-off check**
  - Recommended: (a) the sprint page stays draft until the close.
  - Answer: agreed, (a).
- **How `sprint.md` shows a one-off check that was read and failed**
  - Recommended: (b) tick a read one-off check, its status `failed` kept after it.
  - Answer: agreed, (b); case 1051 carries it.

## History

- 2026-11-25 created · raw/2026-11-25/0605/ledger.md#case-1046
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

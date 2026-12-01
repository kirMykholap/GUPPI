---
type: decision
case: "1107"
status: archived
create: ["[[estimate-sprint-plugin-readings-due-taken-before-the-close]]"]
origin: raw/2026-11-29/1943/ledger.md#case-1107
sprint: plugin
created: 2026-11-29
tags: [sprint, workflow]
---

## Problem

Eighteen Estimates of the vault stand `pending`, and they keep eight rule pages in `draft`. Case 1106 reads two of them. Some of the other sixteen wait for a moment that has already come or can be set up now, and some for a moment that will not come before the close.

## Recommend

- **The Estimates whose moment has already come**
  - Recommended: (a) read all four in Work Mode of this session.
  - Answer: agreed, (a).
- **The reading of the hook after a compaction**
  - Recommended: (a) the person types `/compact` in Plan Mode of this session, after the first ratification and before `/pre-spec`.
  - Answer: agreed, (a); the person asked for each step done by hand to be a `stop:` task, or, in Plan Mode, a clear instruction with each command written whole.
- **The Estimates whose moment will not come before the close**
  - Recommended: (a) the person puts them off at the close of Plan Mode.
  - Answer: agreed, (a); the same request for clear instructions.
- **The decision on the levels of the dispatch of `case-guppi`**
  - Recommended: (a) keep it in the closing session.
  - Answer: agreed, (a).
- **Change**
  - Asked: `/pre-spec` found that the reading of `estimate-orchestration-signs-items-taken-together` skipped the batches of Cases 1029 and 1055 and dropped the condition on this session's batch.
  - Taken: the task reads the batches in their order, each only where a summary of it carries a line Other Case naming a Case of its session.
- **Change**
  - Asked: `/pre-spec` found that the `then` neither names nor leaves out the two Estimates of Case 1106, which this session also sets up.
  - Taken: a `－` line of `then` leaves them to Case 1106.
- **Change**
  - Asked: `/pre-spec` found that six of the sixteen Estimates belong to the sprint `migration`.
  - Taken: the `problem` speaks of the Estimates of the vault.
- **Change**
  - Asked: `/pre-spec` found that the exception for the acknowledging reply after `/pre-spec` contradicts the defer of Case 1108; the person agreed to drop it.
  - Taken: the Estimate stays put off and is not read in this session; a reply that comes anyway goes as a line into `handoff.md`.
- **Change**
  - Asked: the confirmation of `/pre-spec` found that the `problem` counts sixteen pending Estimates, while the vault holds eighteen, the count of the `context`; the person agreed to fix it.
  - Taken: the `problem` says that eighteen Estimates stand `pending`, two of which Case 1106 reads.

## History

- 2026-11-30 created · raw/2026-11-29/1943/ledger.md#case-1107
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

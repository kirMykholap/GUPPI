---
type: decision
case: "1126"
status: archived
update: ["[[entity-sprint-plugin]]"]
origin: raw/2026-12-01/1137/ledger.md#case-1126
sprint: plugin
created: 2026-12-01
tags: [sprint, workflow]
---

## Problem

The sprint `plugin` has reached its last milestone, the close. The close needs its readings sorted and taken, a choice for each Estimate still unread after Work Mode, and the close line that the librarian runs.

## Recommend

- **What happens to the nine checks that wait for a later session**
  - Recommended: (a) carry all nine by `--carry`.
  - Answer: agreed, (a).
- **What happens to the check of `/pr-review`**
  - Recommended: (a) carry it.
  - Answer: agreed, (a).
- **What the trial run of the close in Work Mode should show**
  - Recommended: (a) run the preview with the same `--carry` flags and expect exactly the three Estimates of groups 1 and 2 as not settled; any other refusal line stops Work Mode for the person's word.
  - Answer: agreed, (a).
- **What Work Mode does when a reading of this session reads failed**
  - Recommended: (a) Work Mode stops for the person's word, and a new Case in Work Mode replaces this Case and puts the flag into the close line: `--archive-unread` for an Estimate of the sprint page, as step 4 of `rule-skill-sprint-close` sets it, and the person's choice for `estimate-sprint-close-takes-the-readings-in-groups`.
  - Answer: agreed, (a).
- **Change**
  - Asked: the findings of `/pre-spec`: read `estimate-sprint-plugin-close-steps-run-from-the-line` last in Work Mode; word what the close moves as the code does; read `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` when its moment comes in this session; name the four Estimates of `rule-sprint-close` that speak of the close and read the three archive ones from the preview; fix the claim about the ledger; keep in `then` only what Retro can read.
  - Taken: each finding fixed in `context`, `when`, `then` and `tasks`; a passed reading of a carried Estimate stops Work Mode as a failed one does.

## History

- 2026-12-01 created · raw/2026-12-01/1137/ledger.md#case-1126
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

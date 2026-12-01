---
type: decision
case: "1122"
status: archived
children: ["[[decision-case-1122.1]]", "[[decision-case-1122.2]]", "[[decision-case-1122.3]]"]
origin: raw/2026-11-30/2346/ledger.md#case-1122
sprint: plugin
created: 2026-11-30
tags: [git, sprint, workflow, harness]
---

## Problem

The branch `plugin` does not hold the merge commit `ab99ab9d424c23400de8090faacd70f6e6d79b73` of `main`, so `/sprint-close` refuses to close the sprint. The merge line of the sprint page would stay open after the merge, and no check could read the merge in its own session.

## Recommend

- **Does the rule make every merge Case carry its own checks?**
  - Recommended: (a) the rule allows them for every merge Case.
  - Answer: agreed, (a).
- **Change**
  - Asked: `/pre-spec` found that an `update` of the sprint page with only a `change` leaves the merge line, a note, open. The person chose that the `update` moves the line to `## Closed`, and that a sub-case changes `rule-skill-merge-main` so that every merge Case does the same.
  - Taken: 1122.2 moves the line to `## Closed`, and 1122.3 sets this in the skill. The `context` now says that the lists of `merge.md` name files and which texts name the merge line. The `then` no longer names the History line, which the librarian writes.

## History

- 2026-12-01 created · raw/2026-11-30/2346/ledger.md#case-1122
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

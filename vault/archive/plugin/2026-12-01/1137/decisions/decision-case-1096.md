---
type: decision
case: "1096"
status: archived
create: ["[[estimate-sprint-plugin-review-check-left-the-sprint]]"]
update: ["[[entity-sprint-plugin]]"]
delete: ["[[estimate-sprint-plugin-pull-requests-reviewed-on-github]]"]
origin: raw/2026-11-28/1722/ledger.md#case-1096
sprint: plugin
created: 2026-11-28
tags: [sprint, github, git, workflow]
---

## Problem

An Estimate whose reading needs a pull request from a second account holds up the sprint `plugin`, and no such pull request will come soon.

## Recommend

- **How the Estimate leaves the sprint `plugin`**
  - Recommended: (a) delete it now and keep the idea in the Backlog.
  - Answer: agreed, (a).
- **Change**
  - Asked: the person agreed with a finding of pre-spec that the `then` line on the Done-when paragraph reads as false, since the same paragraph keeps "ready for pull requests from others".
  - Taken: the line now judges only the sentence that opens with "Done when", and a `－` line keeps the rest of the Purpose out of the reading.

## History

- 2026-11-28 created · raw/2026-11-28/1722/ledger.md#case-1096
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

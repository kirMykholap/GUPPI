---
type: decision
case: "860"
status: archived
update: ["[[estimate-harness-pipeline]]"]
supersedes: ["[[decision-case-833]]", "[[decision-case-849]]"]
origin: raw/2026-10-16/1712/ledger.md#case-860
sprint: plugin
created: 2026-10-16
tags: [harness, workflow]
---

## Problem

`estimate-harness-pipeline` passed, but it still carries the defers of cases 833 and 849, so `backlog.md` lists it as put off work.

## Recommend

- Recommended: retire both defers by one `update` of the Estimate with only `change`, its decision line carrying `{supersedes:case 833}` and `{supersedes:case 849}`.
- Answer: ratified as built

## History

- 2026-10-16 created · raw/2026-10-16/1712/ledger.md#case-860
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

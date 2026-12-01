---
type: decision
case: "1102"
status: archived
update: ["[[rule-ratification]]", "[[estimate-ratification-case-id-carries-the-sprint]]"]
supersedes: ["[[decision-case-907]]"]
origin: raw/2026-11-28/2135/ledger.md#case-1102
sprint: plugin
created: 2026-11-28
tags: [session, workflow, ledger, harness]
---

## Problem

The code that ships to other projects knows the sprints of GUPPI that keep plain Case ids by a fixed list of their names.

## Recommend

- **When the fixed list of sprints goes**
  - Recommended: (b) replace the list now with a reading of the sprint page: a sprint keeps plain numbers when the Case that created its page had a plain id, by the field `origin` of the page.
  - Answer: agreed, (b).

## History

- 2026-11-29 created · raw/2026-11-28/2135/ledger.md#case-1102
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

---
type: lesson
kind: error
root_cause: rule-skill-hi took the close line from the current milestone like any other item, and rule-skill-sprint-open wrote the merge of main as a milestone item before it, so the close and the merge could come before the last work of the sprint
status: archived
origin: raw/2026-12-01/0033/ledger.md#L14
sprint: plugin
created: 2026-12-01
tags: [sprint, workflow]
---

## Trigger

at /hi of session 2026-12-01/0033 the Frontier showed the close line of sprint plugin (C1) beside a Cases line of the brief (C2), and the merge of main had run as an item of the milestone in session 2346, before C2 put a new change onto the branch

## Root cause

rule-skill-hi took the close line from the current milestone like any other item, and rule-skill-sprint-open wrote the merge of main as a milestone item before it, so the close and the merge could come before the last work of the sprint

## History

- 2026-12-01 created · raw/2026-12-01/0033/ledger.md#L14
- 2026-12-01 status: new → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

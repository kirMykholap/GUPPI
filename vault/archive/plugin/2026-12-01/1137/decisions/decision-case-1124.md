---
type: decision
case: "1124"
status: archived
children: ["[[decision-case-1124.1]]", "[[decision-case-1124.2]]", "[[decision-case-1124.3]]", "[[decision-case-1124.4]]"]
origin: raw/2026-12-01/0033/ledger.md#case-1124
sprint: plugin
created: 2026-12-01
tags: [session, harness, workflow, sprint, git]
---

## Problem

The close line of a sprint can stand on the Frontier beside other work, and the merge of `main` is a milestone item that can run long before the last change of the sprint. The close should come only after every other item, and the merge should come inside the close, after the last work.

## Recommend

- **Which open items keep the close line off the Frontier**
  - Recommended: (b) every other line under `## Cases` of the Frontier; lines under `## Work` and `## Ask` do not hold it back, and the person may still type `/sprint-close`.
  - Answer: (b), as recommended.
- **Where the merge runs once it is a step of the close**
  - Recommended: (a) two sessions, both from the close line: the first runs the merge Case alone when the branch does not hold `main`, and the close goes on in a later session.
  - Answer: (a), as recommended.
- **Whether you can still type `/merge-main` in the middle of a sprint**
  - Recommended: (a) yes, at any time; the close checks the branch again.
  - Answer: (a), as recommended.

## History

- 2026-12-01 created · raw/2026-12-01/0033/ledger.md#case-1124
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

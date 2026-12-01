---
type: decision
case: "1097"
status: archived
children: ["[[decision-case-1097.1]]", "[[decision-case-1097.2]]", "[[decision-case-1097.3]]"]
origin: raw/2026-11-28/1722/ledger.md#case-1097
sprint: plugin
created: 2026-11-28
tags: [harness, workflow, ledger, render, schema, session, librarian, sprint]
---

## Problem

An Estimate that the person has put off by a defer still keeps its page from `built` and keeps lint red, so a check that nobody can read soon holds up the work it checks.

## Recommend

- **How a put-off Estimate is marked**
  - Recommended: (a) the defer mark that exists, `deferred_by`; no new status.
  - Answer: agreed, (a).
- **What a put-off Estimate stops holding up**
  - Recommended: (a) the `built` of its page, and lint; `sprint.md` and `guppi sprint-close` stay as they are.
  - Answer: agreed, (a).
- **A put-off Estimate that has failed**
  - Recommended: (a) only a `pending` one stops holding up its page.
  - Answer: agreed, (a).
- **Which Estimates count for the status of a page, in the cascade and in lint**
  - Recommended: (a) one shared judgment in `.guppi/guppi/pages.py` of the Estimates that count, used by the cascade and by lint, with a test over an archived Estimate, a slug of another category and a put-off Estimate.
  - Answer: agreed, (a).
- **A milestone item whose page becomes built over a put-off Estimate**
  - Recommended: (a) it ticks, as for any built page, and the Case states the tick among its results.
  - Answer: agreed, (a).

## History

- 2026-11-28 created · raw/2026-11-28/1722/ledger.md#case-1097
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

---
type: decision
case: "1091"
status: archived
update: ["[[rule-event-log]]"]
origin: raw/2026-11-28/0041/ledger.md#case-1091
sprint: plugin
created: 2026-11-28
tags: [session, hooks, harness]
---

## Problem

Two tests of `plan_path` write their paths with Windows backslashes, so they fail on the Linux runner of `prod.yml`, and the run of `prod-0.4.0` wrote nothing to `prod`.

## Recommend

- **Where the fix goes**
  - Recommended: (a) fix the tests, so that each one builds its paths with the separator of the machine where it runs.
  - Answer: agreed, (a).
- **A Linux runner in checks.yml**
  - Recommended: (a) leave `checks.yml` as it is.
  - Answer: agreed, (a).

## History

- 2026-11-28 created · raw/2026-11-28/0041/ledger.md#case-1091
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

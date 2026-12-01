---
type: decision
case: "1094"
status: archived
children: ["[[decision-case-1094.1]]", "[[decision-case-1094.2]]"]
origin: raw/2026-11-28/1134/ledger.md#case-1094
sprint: plugin
created: 2026-11-28
tags: [github, ci, tests, git, plugin]
---

## Problem

The tests run on GitHub on Linux only at a tag, so a failure that shows only on Linux appears after the tag is pushed and stops the release there.

## Recommend

- **How the Linux test run enters `checks.yml`**
  - Recommended: (a) a new Linux job beside `test` that does not block a merge.
  - Answer: agreed, (a).
- **Which jobs of `checks.yml` run on Linux**
  - Recommended: (a) the tests only.
  - Answer: agreed, (a).

## History

- 2026-11-28 created · raw/2026-11-28/1134/ledger.md#case-1094
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

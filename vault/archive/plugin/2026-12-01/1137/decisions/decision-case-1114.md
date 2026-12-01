---
type: decision
case: "1114"
status: archived
update: ["[[estimate-clean-branch-copy-passes-its-lint]]"]
origin: raw/2026-11-30/1154/ledger.md#case-1114
sprint: plugin
created: 2026-11-30
tags: [ci, plugin]
---

## Problem

The lint test of the clean version still carries an exception for a line that the librarian's run has removed, and the Criterion of its Estimate still states that exception.

## Recommend

- Recommended: remove `WAITING_LINT_LINE`, its comment, the read of the live page and the filter from the test, and replace the Criterion of `estimate-clean-branch-copy-passes-its-lint` without its exception line, its `purpose` and `method` set anew.
- Answer: ratified as built

## History

- 2026-11-30 created · raw/2026-11-30/1154/ledger.md#case-1114
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

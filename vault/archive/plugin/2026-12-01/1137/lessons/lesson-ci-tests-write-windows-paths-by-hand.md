---
type: lesson
kind: error
root_cause: the suite runs only on the Windows runner of `checks.yml` and on this Windows machine, so a test that writes a Windows path by hand passes there and fails first on the Linux runner of `prod.yml` at a tag
status: archived
origin: raw/2026-11-28/0041/ledger.md#L8
sprint: plugin
created: 2026-11-28
tags: [tests, ci]
---

## Trigger

the run of `prod.yml` on `prod-0.4.0` failed on its Linux runner on `test_event.py:82` and `test_gate.py:157`, which passed on the Windows machine and in `checks.yml`

## Root cause

the suite runs only on the Windows runner of `checks.yml` and on this Windows machine, so a test that writes a Windows path by hand passes there and fails first on the Linux runner of `prod.yml` at a tag

## History

- 2026-11-28 created · raw/2026-11-28/0041/ledger.md#L8
- 2026-12-01 status: new → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

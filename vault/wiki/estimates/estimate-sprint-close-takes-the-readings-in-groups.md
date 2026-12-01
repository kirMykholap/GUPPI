---
type: estimate
kind: QA
status: passed
target: "[[rule-sprint-close]]"
purpose: Whether the session that closes a sprint sorts the pending and failed Estimates into groups by the kind of moment their method names, sets up each moment it can in its Work Mode, and names in the close line each one still unread, each one read failed, and each failed Estimate of the sprint page by --archive-unread
method: "by hand, after the Work Mode of a session that closed a sprint: the closing Case in the spec.md and the ledger.md of that session read against the Criterion"
checked: 2026-12-01
origin: guppi
sprint: guppi
created: 2026-12-01
tags: [sprint, workflow]
core: true
---

## Criterion

When:
The session that closes `entity-sprint-<id>` runs its Plan Mode and its Work Mode; someone reads its closing Case in `vault/raw/<date>/<hi HHMM>/spec.md` and its `vault/raw/<date>/<hi HHMM>/ledger.md` after its Work Mode.

Then:
The `context` of the closing Case sorts each Estimate under `vault/wiki/estimates/` that stands `pending` or `failed` into groups by the kind of moment its `method` names.
**＋** The `tasks` of the closing Case hold one `by hand` task per moment that Work Mode sets up, and one `read` line per Estimate of each group.
**＋** Work Mode sets up each such moment, and the ledger holds a reading of each Estimate whose moment came.
**＋** The close line names by `--carry` or `--archive-unread` each Estimate read `failed` in Work Mode that `entity-sprint-<id>` does not list.
**＋** The close line names by `--archive-unread` each Estimate that `entity-sprint-<id>` lists and that stands `failed`.
**－** The close line names no Estimate that stands `passed`.

## Result

2026-12-01, passed in the repository of GUPPI.

## History

- 2026-12-01 shipped with GUPPI

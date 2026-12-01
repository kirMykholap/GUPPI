---
type: estimate
kind: QA
status: passed
target: "[[rule-sprint-close]]"
purpose: Whether the session that closes a sprint sorts the pending and failed Estimates into groups by the kind of moment their method names, sets up each moment it can in its Work Mode, and names in the close line each one still unread, each one read failed, and each failed Estimate of the sprint page by --archive-unread
method: "by hand, after the Work Mode of a session that closed a sprint: the closing Case in the spec.md and the ledger.md of that session read against the Criterion"
checked: 2026-12-01
origin: raw/2026-10-04/1439/ledger.md#case-628.2
sprint: migration
created: 2026-10-04
tags: [sprint, workflow]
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

2026-12-01, Retro of session 1137, the closing Case 1126 in vault/raw/2026-12-01/1137/spec.md and ledger.md: its context sorts the 13 pending Estimates (none failed) into seven groups by moment; its tasks hold the by hand preview, the by hand stop on a failed reading or a passed carried one, and one read line per Estimate; Work Mode set up the preview, and the ledger holds a reading of each Estimate whose moment came (the two of the sprint page, this one, and the three archive Estimates read again from the preview), while estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec stays unread, since no acknowledging reply after /pre-spec in this session waited for the person's word; no reading read failed; the close line names by --carry only the ten pending Estimates and none that stands passed.

## History

- 2026-10-04 created · [[decision-case-628.2]]
- 2026-10-10 status: pending → passed · raw/2026-10-10/1555/ledger.md#L5
- 2026-10-10 updated: the Criterion replaced whole — the close line also names an Estimate read failed in Work Mode that the sprint page does not list; the purpose and the method set anew · [[decision-case-763.2]]
- 2026-10-10 status: pending → passed · raw/2026-10-10/1713/ledger.md#L22
- 2026-10-17 updated: the method names no dated session folder · [[decision-case-875]]
- 2026-11-25 updated: the Criterion replaced whole — the close line names each failed Estimate of the sprint page · [[decision-case-1057.5]]
- 2026-12-01 status: pending → passed · raw/2026-12-01/1137/ledger.md#L7

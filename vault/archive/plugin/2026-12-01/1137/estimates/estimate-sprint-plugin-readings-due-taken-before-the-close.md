---
type: estimate
kind: QA
status: archived
target: "[[entity-sprint-plugin]]"
purpose: Whether the session that takes up the readings due before the close of plugin reads each Estimate whose moment has come or that it sets up, and leaves the rest pending, put off or for the closing session
method: "by hand, after the librarian's run of the session that sets this Estimate: its ledger.md, its handoff.md and vault/wiki/estimates/ read against the Criterion"
checked: 2026-11-30
origin: raw/2026-11-29/1943/ledger.md#case-1107
sprint: plugin
created: 2026-11-29
tags: [sprint, workflow]
once: true
---

## Criterion

When:
Someone reads the ledger and the handoff of the session that sets `estimate-sprint-plugin-readings-due-taken-before-the-close`, and the live Estimates, after the librarian's run of that session.

Then:
The ledger holds an `estimate` line for each of `estimate-sprint-plugin-review-check-left-the-sprint`, `estimate-case-build-goes-on-after-a-live-compaction` and `estimate-sprint-plugin-frontierguard-build-read-its-folders-readers`, each read from the evidence its `method` names.
**＋** The ledger holds an `estimate` line for `estimate-compact-recall-reloads`, read from a run of `.guppi/tests/test_recall.py` and from the text of its hook after a compaction that the person asked for in Plan Mode of that session.
**＋** The ledger holds an `estimate` line for `estimate-orchestration-signs-items-taken-together`, or the handoff says which batch was read and why none counts.
**－** An Estimate that the person put off at the close of Plan Mode is not read, and it stands `pending` with its `deferred_by` not empty.
**－** The Estimates whose `method` names the closing session of `entity-sprint-plugin`, or the first merge of the main branch into the sprint branch, are not read in that session.
**－** `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` and `estimate-sprint-plugin-retro-loads-in-the-cli` are not judged by this check: the trial of their own Case reads them.
**－** An acknowledging reply that waits for the person after the check of the plan before its approval, if one comes in that session, gives no reading there: the handoff names where it stands, for a later session.

## Result

2026-11-30, vault/archive/plugin/2026-11-29/1943/raw/ledger.md, vault/archive/plugin/2026-11-29/1943/raw/handoff.md and vault/wiki/estimates/ (Grep of ^status: and ^deferred_by:): ledger lines 13, 14 and 15 read estimate-sprint-plugin-review-check-left-the-sprint, estimate-case-build-goes-on-after-a-live-compaction and estimate-sprint-plugin-frontierguard-build-read-its-folders-readers, each from the files and transcripts its method names; line 16 reads estimate-compact-recall-reloads from pytest .guppi/tests/test_recall.py (8 passed) and the SessionStart:compact hook text after the person's /compact in Plan Mode; no line for estimate-orchestration-signs-items-taken-together, and the handoff (Debt) names the batches of sessions 2345, 0807, 0816 and 1943 it read and why none qualifies; the seven Estimates of Case 1108 have no reading line, stand pending and each carries deferred_by [[decision-case-1108]]; no line reads estimate-sprint-plugin-case-guppi-level-trial-decided, estimate-sprint-plugin-close-steps-run-from-the-line, estimate-sprint-close-takes-the-readings-in-groups or estimate-skill-merge-main-joins-a-conflicted-page; lines 11 and 12 read the two Estimates of Case 1106 by their own trial

## History

- 2026-11-30 created · [[decision-case-1107]]
- 2026-11-30 status: pending → passed · raw/2026-11-30/1355/ledger.md#L8
- 2026-12-01 status: passed → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

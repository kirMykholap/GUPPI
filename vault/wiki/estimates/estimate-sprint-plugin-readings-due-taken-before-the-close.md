---
type: estimate
kind: QA
status: pending
target: "[[entity-sprint-plugin]]"
purpose: Whether the session that takes up the readings due before the close of plugin reads each Estimate whose moment has come or that it sets up, and leaves the rest pending, put off or for the closing session
method: "by hand, after the librarian's run of the session that sets this Estimate: its ledger.md, its handoff.md and vault/wiki/estimates/ read against the Criterion"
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

## History

- 2026-11-30 created · [[decision-case-1107]]

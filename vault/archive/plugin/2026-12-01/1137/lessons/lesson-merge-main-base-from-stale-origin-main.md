---
type: lesson
kind: error
root_cause: step 3 of `rule-skill-merge-main` reads the merge base from the local `origin/main`, which goes stale with no fetch, instead of from the parents of the commit of `main` on GitHub, so a `main` that merged the branch itself shows every file of the branch as changed on both sides
status: archived
origin: raw/2026-11-30/2346/ledger.md#L9
sprint: plugin
created: 2026-11-30
tags: [git, workflow]
---

## Trigger

at `/merge-main` in session 2346, step 3 took `<base>` from `git merge-base HEAD origin/main`, which printed `a8ec5d49`, since step 2 forbids `git fetch` and the local `origin/main` stood at the old main; the compare from it listed 300 files on both sides (the API cap), while `main` was PR #1 of `plugin` and changed no file over the branch tip `973ea837` that HEAD holds

## Root cause

step 3 of `rule-skill-merge-main` reads the merge base from the local `origin/main`, which goes stale with no fetch, instead of from the parents of the commit of `main` on GitHub, so a `main` that merged the branch itself shows every file of the branch as changed on both sides

## History

- 2026-12-01 created · raw/2026-11-30/2346/ledger.md#L9
- 2026-12-01 status: new → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

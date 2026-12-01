# Handoff — 2026-11-29, the readings due before the close of plugin

## Notes from memory

- The person asked that each step they take by hand be a `stop:` task, or in Plan Mode an instruction with each command written whole. At A1 the person was unsure whether to start the trial session at once. They then ran A1, A2 and `/hi` of the trial in one go, before telling the agent that A1 was done. The agent saw the install by its files in `C:\PROJECTS\guppi-master-1943` and closed A1 and A2 on that.
- The person said "Дальше" after `/compact` as the word to put off C1, C2 and the seven Estimates of Case 1108, as the agent's reply before it had announced.
- At `/pre-spec` the person agreed to both fixes the agent proposed. One drops the exception from Case 1107, so the Estimate on `STOP:` after `/pre-spec` stays put off with no condition. The other fixes the count in the `problem` of Case 1107.
- The reading of `estimate-case-build-goes-on-after-a-live-compaction` carries a caveat. After its compaction the build of Case 1017 edited its case file twice before it read `note-1017.md` again. It read the note before its next summary. The reading takes the summary as the next Case.
- The reading of `estimate-sprint-plugin-frontierguard-build-read-its-folders-readers` passed on the build of Case 1103. The build of Case 1076 did not count: its context says it read only `tree_files` of 77 walk hits.

## Direct instructions to the librarian

- Cases 1106 and 1107 were ratified twice, before and after `/pre-spec`. The ledger holds each decision line once.
- Case 1108 is a short-form defer of seven Estimates. Each `defer` names an Estimate page that stands, so each should gain `deferred_by` and show in `backlog.md`.
- The `update` lines of Case 1106 carry only a `change`. No Criterion is replaced, so both Estimates take their `passed` reading on the Criterion they carry.

## What actually got done

- Cases ratified: 1106, 1107 and 1108.
- No code file or test changed. `guppi ship --allow-draft` wrote the copy into `C:/PROJECTS/guppi-copy-1943`, exit 0.
- `uv run --project .guppi guppi test`: 2102 passed, 6 skipped, 2 deselected. `uv run --project .guppi guppi style`: clean. `uv run --project .guppi pytest -q .guppi/tests/test_recall.py`: 8 passed.
- Readings, ledger lines 11 to 16, all `passed`:
  - `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main`
  - `estimate-sprint-plugin-retro-loads-in-the-cli`
  - `estimate-sprint-plugin-review-check-left-the-sprint`
  - `estimate-case-build-goes-on-after-a-live-compaction`
  - `estimate-sprint-plugin-frontierguard-build-read-its-folders-readers`
  - `estimate-compact-recall-reloads`
- Lesson, ledger line 17: `lesson-prespec-ask-guppi-glob-reached-the-archive`.

## Debt

- No box of the Spec is debt.
- 7 boxes wait for the librarian.
- `estimate-sprint-plugin-readings-due-taken-before-the-close` — its event is the librarian's run of this session.
- `estimate-orchestration-signs-items-taken-together` — the first batch that qualifies: one answer of the person that takes up two or more items, one `case-guppi` per item, and a summary with a line `**Other Case:**` naming a Case of the session. None of these qualifies:
  - the batch of Cases 950 and 954 of session 2345: Case 950 was ratified alone, and Case 954 came from a "one at a time" answer;
  - Case 1029 of session 0807 and Case 1055 of session 0816: each joined several items into one Case under one dispatch, and the `**Other Case:**` line of Case 1055 names a Frontier item, not a Case;
  - this session's Cases 1106 and 1107: neither summary carries a line `**Other Case:**`.
- `estimate-sprint-plugin-case-guppi-level-trial-decided`, `estimate-sprint-plugin-close-steps-run-from-the-line` and `estimate-sprint-close-takes-the-readings-in-groups` — the session that closes `plugin`.
- `estimate-skill-merge-main-joins-a-conflicted-page` — the first `/merge-main` that leaves a conflicted page.
- The seven Estimates that Case 1108 put off — each waits for the event its `method` names.

## Observations

- In the trial project `C:\PROJECTS\guppi-master-1943` the branch `master` holds no commit and does not exist as a ref. `git branch -a` shows only `kirmykholap-hello-world`. The opening Case ran `git switch -c kirmykholap-hello-world` on the unborn `master`, and every commit of the session went onto the sprint branch.
- The brief of the trial project flags one lint finding on a fresh install, which stood in its baseline:
  > estimates/estimate-plan-mode-names-its-estimates: method: says by hand while estimate-prespec-hook-reports-a-method-that-waits-for-another-session names a test file
- Its `guppi check` also printed `guppi ship --check skipped: no command ship in this project`.
- The trial session wrote a lesson of its own: `lesson-case-build-context-states-a-rule-without-its-exception`.
- `ask-guppi` read the body of Case 1108 under `## Deferred`, which the instruction excluded, as it reported itself.

## For the next session

- C1, the merge of `main` into `plugin` by `/merge-main`, and C2, the close of `plugin` by `/sprint-close`, each in a session of its own; both were put off here as items of the sprint.
- A new project made by `git init -b master` leaves `master` with no commit once its first sprint branch is made. Decide whether the setup Case or the opening Case should make a first commit on the main branch before `git switch -c <id>`. Otherwise the close of the first sprint merges into a branch that does not exist.
- A fresh install prints a lint finding on `estimate-plan-mode-names-its-estimates`. Decide whether the shipped copy fixes that page or the lint rule.
- `estimate-orchestration-signs-items-taken-together`: no batch in the transcripts has qualified so far. At the close it is carried or archived.

## Ask the person

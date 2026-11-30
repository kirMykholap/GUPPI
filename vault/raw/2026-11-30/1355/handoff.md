# Handoff — 2026-11-30, the archive guard of ask-guppi, the clean branch milestone, the Backlog sign

## Notes from memory

- The person took the recommended answer of every round of Case 1118 and Case 1119 with "Ок". In Case 1120 the person chose 📦 against the recommended 🗄️.
- Before C5 the person asked which Estimates wait for the close of the sprint, whether they block it, and what is left of the sprint. The answer was given in the chat from the Estimate pages and `rule-sprint-close`: a pending Estimate of a rule can be carried by `--carry`, while one of the sprint page is read or archived unread.
- `/pre-spec` found four things in Cases 1118 and 1120, and the person was asked nothing on them: a passed Estimate that 1118.1 made false, a Glob pattern with no `/` that the first task let into the archive, a `method` of 1120 that did not read `rule-skill-hi`, and two promises that the new Criterion of 1118.2 dropped. Case 1118 came back with a new sub-case 1118.3. `ask-guppi` confirmed all four closed, and the person ratified the Cases again.
- `estimate-sprint-plugin-readings-due-taken-before-the-close` was read in Plan Mode at the person's word, from the archived ledger and handoff of session 1943.

## Direct instructions to the librarian

- Cases 1118.1 and 1118.2 were ratified twice, before and after `/pre-spec`; Case 1120 too. The ledger holds each of their decision lines once. Case 1118.3 came only after `/pre-spec`.
- `insight-ask-guppi-search-reaches-the-archive` is set `actioned` with `addressed_by` `decision-case-1118.1`, so its two lessons should go to the archive by the cascade.
- The `update` of `rule-hook-registry` turns the matcher `"Grep"` of grepguard into `"Grep|Glob"`. After `render`, check that `.claude/settings.json` holds it and that `guppi check` is clean.
- The `update` of `entity-sprint-plugin` takes the milestone The clean branch out by a `replace` of the whole section; after `guppi sprint`, `sprint.md` should show only the milestone The plugin.

## What actually got done

- Cases ratified: 1118 (1118.1, 1118.2, 1118.3), 1119 and 1120.
- Code: `.guppi/guppi/grepguard.py` judges a Glob of `ask-guppi` (new functions `glob_reaches`, `can_reach`, `part_matches`, `alternatives`, `judge_glob`, `archive_refused`), refuses a Grep of `ask-guppi` inside the archive, and `guarded_glob` takes a list of exclusions. Tests: `.guppi/tests/test_grepguard.py`, 69 passed.
- `uv run --project .guppi guppi test`: 2143 passed, 6 skipped, 2 deselected. `uv run --project .guppi guppi style`: clean.
- The by-hand check of 1118.1 before the hook changed: a Grep `^type: lesson` over `vault/` with the glob `!**/archive/** !**/decisions/**` printed 82 paths, none under `vault/archive/` or `vault/wiki/decisions/`.
- Readings: ledger line 8, `estimate-sprint-plugin-readings-due-taken-before-the-close`, `passed`; the Retro block, the five Estimates of Cases 1118, 1119 and 1120, all `passed`. No lesson.

## Debt

- No box of the Spec is debt.
- 22 boxes wait for the librarian.
- `estimate-sprint-plugin-case-guppi-level-trial-decided` and `estimate-sprint-plugin-close-steps-run-from-the-line` — the session that closes `plugin`.
- `estimate-sprint-close-takes-the-readings-in-groups` — after the Work Mode of a session that closed a sprint.
- `estimate-skill-merge-main-joins-a-conflicted-page` — the first `/merge-main` that leaves a conflicted page.
- `estimate-orchestration-signs-items-taken-together` — the first batch with a line `**Other Case:**` naming a Case of the session; none came in this session.
- The seven Estimates that Case 1108 put off — each waits for the event its `method` names.

## Observations

- The new Glob guard has no live trial: the matcher `Grep|Glob` reaches `.claude/settings.json` only at the librarian's render, and the person chose the unit test alone. The first `/pre-spec` after that render is the first live run of it.
- The Glob guard refuses `vault/**/decision-case-*.md` for `ask-guppi`, since it reaches the archive by a wildcard; a Glob over `vault/wiki/decisions/` passes.
- `grepguard.py` now imports `archive_root` from `cleanup.py`, which imports `generate` and `materialize`; the hook loads those modules on every call.
- No expected red: no task changed a check that reads a page of this Spec.

## For the next session

- C1, the merge of `main` into `plugin` by `/merge-main`, and C2, the close of `plugin` by `/sprint-close`, each in a session of its own; both were put off here as items of the sprint.

## Ask the person

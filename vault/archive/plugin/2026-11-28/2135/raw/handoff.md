# Handoff — 2026-11-28, the frontierguard defect, plain ids by origin, the README

## Notes from memory

- The person asked to take C1 (`/merge-main`) in the same session after C3. The agent explained that `/merge-main` sets the merge Case as the one Case of its session, and the person took C3 and then backlog items instead.
- On Case 1103 the person did not follow the round at first ("О каком уклоне идёт речь?"). The agent re-pitched it by `/wait-what`, and the person then agreed to (b). In the same answer the person asked to credit superpowers and Matt Pocock's skills, `grill-me` and `wait-what` named.
- `case-guppi` of Case 1103 took the authorship of superpowers (Jesse Vincent) and the contents of `mattpocock/skills` from WebFetch. `ask-guppi` did not check these facts.
- Case 1102 holds 9 ＋ lines in `given`; `guppi prespec --check` printed this as a `note:` at each run. The person ratified it whole.

## Direct instructions to the librarian

- Check first that Case 1102 retires the defer of `rule-ratification`: its line carries `{supersedes:case 907}`, so `deferred_by` of `rule-ratification` loses `decision-case-907` and `backlog.md` drops that item (6 → 5 items before any new defer).
- After `render`, check that `vault/wiki/ratification.md` no longer names `PLAIN_SPRINTS`.
- `plugin/case-study.md` is a new file in git; Case 1103 adds it to the `code_ref` of `entity-guppi-repository`.
- The two lessons are `error` lessons of the tag `orchestration`; the first is near `insight-orchestration-frontier-closer-leaves-the-box-open`.

## What actually got done

- Cases ratified: 1101, 1102, 1103.
- Code: `.guppi/guppi/frontierguard.py` (`names_frontier` by `name_pattern` of `casecheck.py`), `.guppi/guppi/caseid.py` (`PLAIN_SPRINTS` and `is_plain` removed, `keeps_plain_ids` by the `origin` of the live sprint page, `SPRINT_PAGE` and `ORIGIN_CASE` imported).
- Tests: `.guppi/tests/test_frontierguard.py`, `.guppi/tests/test_caseid.py`, `.guppi/tests/test_casecheck.py`.
- Text: `README.md` (the approach and its two sentences, the link to the case study, `## Acknowledgements`); `plugin/case-study.md` added as it stands.
- `uv run --project .guppi guppi test`: 2102 passed, 6 skipped, 2 deselected. `uv run --project .guppi guppi style`: clean.
- Readings: L7 `estimate-frontier-hook-refuses-a-shell-command-on-the-frontier` passed. Lessons: L8 `lesson-orchestration-frontier-closer-edited-at-the-tail-alone`, L9 `lesson-orchestration-batch-showing-copies-the-fence-of-the-wrong-case`.

## Debt

- No box of the Spec is debt; no test was reverted.
- 10 boxes of the tasks wait for the librarian: 6 page lines, 1 render line and 3 `read` lines; the map of the Spec copies them.
- `estimate-ratification-case-id-carries-the-sprint` — pending: its tests passed in this session, and its `method` reads the Renders of `rule-orchestration` and `rule-ratification` by hand after the librarian's run of this session.

## Observations

- Lint was red before the work: `estimate-sprint-plugin-retro-loads-in-the-cli` and `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main`, `unread: failed`.
- C1 (`/merge-main`) and C2 (`/sprint-close`) were put off as items of the sprint; each runs in a session of its own.

## For the next session

- The merge of `main` into `plugin` by `/merge-main`, in a session of its own, then the close of `plugin` by `/sprint-close`.

## Ask the person

- `estimate-guppi-repository-readme-names-the-approach-and-its-sources` — needs the person — does `README.md` now describe GUPPI as intended: the approach and its two sentences in the opening, the link to `plugin/case-study.md`, and `## Acknowledgements` with superpowers and Matt Pocock's skills?

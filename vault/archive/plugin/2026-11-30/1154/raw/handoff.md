# Handoff — 2026-11-30, the backlog Insights and the loose ends of session 0009

## Notes from memory

- The person took the recommended answer of every round ("Ок"). No hesitation.
- In Case 1115 the person first chose the form "or not checked" for a count read from a list (round Q2 (b)). `/pre-spec` found that form at odds with `rule-agent-writing` and the case-690.1 sentence of `rule-case-build`, and the person then dropped it: a count read from a list always names the Glob or Grep that printed it.
- Case 1116 changes no code and no page text. It sets the Insight `actioned` because the guard of `rule-frontier-hook` already stops a half-closed line. The lesson that reopened it shows only a refused first edit. If such a lesson comes again, the Insight reopens.
- Case 1116 has no Estimate of its own. Its context leaves the check of the status change to the `guppi check` of the librarian's run (case 606.1 of `case-schema.md`).

## Direct instructions to the librarian

- Cases 1113, 1115 and 1116 were shown and ratified twice. They were built again on the findings of `/pre-spec`, so the ledger holds their decision lines twice. Apply each page once.
- Case 1115 and Case 1117 each set an Insight `actioned`, with `addressed_by` `decision-case-1115` and `decision-case-1117`. Case 1116 sets `insight-orchestration-frontier-closer-leaves-the-box-open` `actioned`; check that lint finds its `addressed_by` there.
- `guppi render` rewrites `.claude/skills/sprint-open/SKILL.md` (Case 1113) and `.claude/agents/case-guppi.md` (Case 1115).
- `estimate-clean-branch-copy-passes-its-lint` takes a reading at line 1 of the ledger (at `/hi`, on its old Criterion) and a reading at Retro (on the Criterion that Case 1114 replaces). The Retro line is the last one.
- The new lesson `lesson-ask-searches-the-archive-by-a-fragment-of-a-slug` may cluster with lessons on the vault query of `ask-guppi` or `case-guppi`.

## What actually got done

- Cases ratified: 1113, 1114, 1115, 1116, 1117.
- Code: `.guppi/guppi/casecheck.py` — `list_showing` reads a fence as a list showing only when each id is the heading's Case or one of its sub-cases, by `in_family`; its docstring and the module docstring say so.
- Tests: `.guppi/tests/test_casecheck.py` gained `test_stop_list_a_line_of_another_case_under_a_heading_is_refused`, which failed with the change of `casecheck.py` stashed. `.guppi/tests/test_ship.py` lost `WAITING_LINT_LINE`, its comment and its filter.
- `guppi test`: 2104 passed, 6 skipped, 2 deselected. `guppi style`: clean.
- Readings: ledger line 1 (`/hi`), and the four Retro readings — `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit`, `estimate-clean-branch-copy-passes-its-lint`, `estimate-case-build-marks-an-output-it-did-not-run`, `estimate-case-check-refuses-a-fence-with-another-cases-line` — all `passed`.
- Lesson: `lesson-ask-searches-the-archive-by-a-fragment-of-a-slug`.

## Debt

- No box of code, a test or a command is left unticked.
- 18 boxes wait for the librarian: the page, render and `read` lines of the five Cases.
- `estimate-sprint-plugin-case-guppi-level-trial-decided` waits for the session that closes the sprint `plugin`.
- `estimate-sprint-plugin-close-steps-run-from-the-line` waits for the end of Work Mode of the session that closes the sprint `plugin`.
- `estimate-sprint-plugin-readings-due-taken-before-the-close` waits for the librarian's run of its session (1943) to be read, as the brief set it.
- `estimate-sprint-plugin-ci-writes-a-clean-branch` and the milestone The clean branch wait for the owner to push `plugin` and a tag `prod-x.y.z` on its last commit; the line was put off at Plan Mode.
- The Estimates deferred by `decision-case-1108` and `estimate-orchestration-signs-items-taken-together` still wait for their events, as the brief names them; no event came in this session.

## Observations

- `guppi caseid --next --session` takes the eight-character session id of the `hi:` line (`0bdc0334`), not its time. A first call with `11:54:28` printed "no plan file of session 11:54:28".
- `ask-guppi` reported at `/pre-spec` that it did not check whether `decision-case-1080`, the defer on `rule-work-mode`, bears on the branch line that Case 1113 relies on.

## For the next session

- The milestone The clean branch: the owner pushes `plugin` and a tag `prod-x.y.z`, and the CI run is read by `estimate-sprint-plugin-ci-writes-a-clean-branch`. The push is the person's action.
- Whether the frame of `ask-guppi` needs a guard that refuses a Glob over `vault/archive/` by a fragment of a slug (the new lesson).

## Ask the person

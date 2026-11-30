# Handoff — 2026-11-30, sprint plugin: the first commit of a new project, the lint of the clean version

## Notes from memory

- The person took up C3, C4 and C5 of the Frontier together, as one batch, and accepted every recommended answer of the rounds with one word.
- In Work Mode the person asked why the build does not ship `guppi.toml` and asked for a plainer explanation of the question on `children`. After the answer of `case-guppi`, which said that the file of this repository holds `setup_done = true` and that the first `SessionStart` render writes the file from `rule-guppi-config`, the person agreed to both recommended answers.
- Case 1109 commits the working tree as it stands with `git add -A`. The first commit on the main branch of a new project therefore holds the session folder as it stood and `guppi-set-aside/` where the install set files aside. The person accepted that. Whether `git add -A` also takes up a file that Claude Code writes outside the vault, such as `.claude/settings.local.json`, was not checked.
- C1, the merge of `main` into `plugin`, and C2, the close of `plugin`, were put off as items of the sprint. Each is a session of its own.

## Direct instructions to the librarian

- Case 1112 supersedes Case 1110 whole: ledger lines 7 to 9 carry `{supersedes:case 1110}` for the three pages of lines 3 to 5. Apply only Case 1112 to `estimate-plan-mode-verified`, `rule-clean-branch` and `estimate-clean-branch-copy-passes-its-lint`. Mark Case 1110 superseded.
- `frontier.md` closes C4 with `case 1112`.
- `estimate-plan-mode-verified` takes only a new `method` from Case 1112 and keeps its status `passed` and its Criterion. Retro did not read it.
- `estimate-orchestration-signs-items-taken-together` takes only a History line from Case 1111. Its status stays `pending`.
- Check that `guppi render` writes the new text of `rule-skill-sprint-open` into `.claude/skills/sprint-open/SKILL.md`.

## What actually got done

- Cases ratified: 1109, 1111 and 1112. Case 1110 was replaced in Work Mode by Case 1112.
- Code: `.guppi/guppi/ship.py` gained `KEPT_EMPTY`, so `shipped_page` keeps `children` as an empty list where it keeps none of its pages. Its module docstring says so.
- Tests in `.guppi/tests/test_ship.py`:
  - New test `test_own_lint_passes_over_the_copy`. It builds the clean version and runs its own `guppi render --sync`, which must print nothing on stderr and must write `guppi.toml`. Then it runs `guppi lint`, which must print no line, but for `WAITING_LINT_LINE` while the live `method` of `estimate-plan-mode-verified` names `make test-plan-mode`.
  - `test_it_writes_the_shipped_values` now asserts the empty `children`.
  - The module docstring names both.
- `uv run --project .guppi guppi test`: 2103 passed, 6 skipped, 2 deselected, exit 0. `uv run --project .guppi guppi style`: clean.
- Readings and lessons:
  - Ledger line 10: `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit` `passed`, read from the new Render text in the Spec.
  - Ledger line 11: the lesson `lesson-case-build-foresees-the-output-of-a-command-it-did-not-run`.

## Debt

- No box is debt. No test was reverted.
- 9 boxes wait for the librarian: the page lines and the `guppi render` line of Case 1109, the page line of Case 1111, the page lines of Case 1112, and the `read` lines of the two new Estimates.
- `estimate-clean-branch-copy-passes-its-lint` waits for the librarian's run of this session, when the new `method` of `estimate-plan-mode-verified` stands. Then `uv run --project .guppi pytest .guppi/tests/test_ship.py -k own_lint` is run again.
- `estimate-orchestration-signs-items-taken-together` waits for a batch in Plan Mode in which a summary of `case-guppi` carries a line `**Other Case:**`. The batch of this session, Cases 1109, 1110 and 1111, carried none.

## Observations

- In Work Mode the first run of `test_own_lint_passes_over_the_copy`, as Case 1110 set it, failed. `guppi lint` over the bare clean version printed three lines:
  - `entities/entity-sprint: schema: missing field children (given {'kind': 'MOC'})`
  - `rules/rule-guppi-config: path: governs names guppi.toml, which does not exist`
  - the expected line on `estimate-plan-mode-names-its-estimates`

  That was a fork. Case 1112 settled it, and the test now passes.
- `/pre-spec` found the first `method` of `estimate-plan-mode-verified` in Case 1110 at odds with `rule-estimates-schema`: a reading by hand written into the estimate line names no place of evidence. Its `case-guppi` fixed that before the person ratified.

## For the next session

- Once the librarian's run writes the new `method` of `estimate-plan-mode-verified`, a Case removes the exception `WAITING_LINT_LINE` and its comment from `test_own_lint_passes_over_the_copy`.
- Whether `git add -A` in the first commit of Case 1109 should leave out the files of Claude Code outside the vault, such as `.claude/settings.local.json`, needs a decision.

## Ask the person

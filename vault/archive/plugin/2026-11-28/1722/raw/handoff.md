# Handoff — 2026-11-28, the readings before the close of plugin, a put-off Estimate, the main branch by its setting

## Notes from memory

- The person pushed `plugin` and the tag `prod-0.4.2` by hand. The agent read the CI runs that the push and the tag started.
- The person took a pull request from a second account out of the sprint: none will come soon. The person also asked for a way to put an Estimate off so that it does not hold up `built`. Case 1097 uses the `deferred_by` that already exists, and adds no new status.
- The person answered each round with the recommended options ("Ок", "По кейсам согласен").
- The trial on `master` (a project made by `git init -b master`, session 2026-11-28/1755 of `C:\PROJECTS\guppi-master-test`) ran in the CLI. There the person renamed the branch to `main` at `/pre-spec`, after `ask-guppi` found that six shipped Estimates name `main` as a fixed word. Case 1098 rewords them. A new trial on `master` is needed, from a copy written after this librarian's run.

## Direct instructions to the librarian

- Apply the entries in ledger order. Case 1096 sets the whole `estimates` list of `entity-sprint-plugin` (ledger line 4). The `create` of 1098.7, `estimate-sprint-plugin-git-init-step-read-from-the-earlier-trial` (line 22), adds its slug to that list afterwards.
- Cases 1096 to 1099 were ratified again after `/pre-spec`. The ledger hook appended only the new line of 1097.3 (`rule-sprint`, line 33). Each Case file under `cases/` holds the last form.
- Case 1097 changes the cascade. Before this run, no live Estimate of `vault/wiki/estimates/` stood `pending` with `deferred_by` (`grep`), so the change should move no status in this run.
- The test `test_the_shipped_pages_name_no_fixed_main_branch` of `.guppi/tests/test_ship.py` passes by the ten pages that Case 1098 rewords while their `## History` holds no line with the words `the main branch by its setting`. The `change` text of each of those entries holds those words. Check that the History line that `generate` writes for each of the ten keeps them, and that `uv run --project .guppi pytest .guppi/tests/test_ship.py -k fixed_main` passes after `render`.
- The renders of this Spec: `.claude/skills/retro/SKILL.md` and `.claude/skills/work/SKILL.md` gain an `allowed-tools` line. The schema files of entities, rules, estimates and lessons are rendered again, and the glossary changes by `entity-glossary`.

## What actually got done

- Cases ratified: 1096, 1097 (1097.1, 1097.2, 1097.3), 1098 (1098.1 to 1098.8), 1099 (1099.1, 1099.2).
- Code: `.guppi/guppi/pages.py` gains `list_of`, `is_put_off` and `counted_estimates`. `cascade` of `.guppi/guppi/generate.py` and `check_status` of `.guppi/guppi/lint.py` take their Estimates from `counted_estimates`, and `check_unread` passes by an Estimate that `is_put_off` accepts.
- Tests: `.guppi/tests/test_generate.py` (5 cascade tests), `.guppi/tests/test_lint.py` (put-off tests, a test that runs the cascade and `check_status` over one vault for three inputs, and a test of the shared functions), `.guppi/tests/test_sprint.py` (a milestone item ticks over a put-off Estimate), `.guppi/tests/test_ship.py` (`test_the_shipped_pages_name_no_fixed_main_branch`, `test_fixed_main_found_in_a_sample_page`).
- `uv run --project .guppi guppi test`: 2098 passed, 6 skipped, 2 deselected. `uv run --project .guppi guppi style`: clean.
- Readings: L1 `estimate-github-repository-checks-run-the-tests-on-linux` passed and L2 `estimate-clean-branch-prod-commits-only-a-tested-copy` passed, in Plan Mode. L14 `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` failed and L15 `estimate-sprint-plugin-retro-loads-in-the-cli` failed, from the trial on `master`. At Retro, 11 passed: `estimate-generate-cascades`, `estimate-lint-checks-the-statuses`, the six Estimates of 1098.1 to 1098.6, `estimate-sprint-plugin-git-init-step-read-from-the-earlier-trial`, `estimate-retro-skill-approves-its-commands` and `estimate-work-mode-skill-approves-its-commands`.
- Lesson: `lesson-frontier-brief-line-of-a-sprint-item-closed-kept`, in the reply that ended Retro.

## Debt

- No box of the Spec is debt, and no patch was reverted.
- The page, render, sprint, glossary and read lines of the Spec wait for the librarian.
- `estimate-sprint-plugin-review-check-left-the-sprint` waits for the librarian's run of this session.
- `estimate-clean-branch-pages-name-no-fixed-main-branch` waits for the librarian's run of this session: the same `pytest -k fixed_main` once the pages of Case 1098 are applied. Its first part passed at Retro (2 passed).
- `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` (failed) waits for a new trial on `master` from a copy that `guppi ship --allow-draft` writes after this librarian's run.
- `estimate-sprint-plugin-retro-loads-in-the-cli` (failed) waits for a `/retro` called at the end of `/work` in the CLI, with a copy that holds the new `allowed-tools` of Case 1099.

## Observations

- In this session in the VS Code extension, `/work` and `/retro` loaded with the instruction "Run these … commands first" in place of the output of their `!` commands, as `lesson-vs-code-extension-hands-the-skill-preamble-to-the-agent` names. The agent ran the commands itself. Whether the `allowed-tools` of Case 1099 changes this in VS Code is not known.
- The `checks` run of the push of `plugin` and the `prod` run of the tag `prod-0.4.2` each carried a warning that Node.js 20 is deprecated for `actions/checkout@v4` and `astral-sh/setup-uv@v5`. Both runs passed.
- The local repository holds the tags `prod-1` and `prod-2`, which GitHub does not hold.
- The map of the Cases at the top of `spec.md` keeps its boxes unticked. Work Mode ticked the code and test task lines below it.

## For the next session

- The cause of `lesson-frontier-brief-line-of-a-sprint-item-closed-kept`: no closer is set for a brief line put off that names an item of a later milestone of the sprint. This session closed C2 `[-] … · sprint · defer`.
- The close of `plugin` by `/sprint-close`, in a session of its own. Before it, if the person wants them read: the new trial on `master` in the CLI, for the two failed sprint Estimates.

## Ask the person

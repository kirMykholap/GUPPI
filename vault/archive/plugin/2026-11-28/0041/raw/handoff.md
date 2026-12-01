# Handoff — 2026-11-28, the clean branch pushed to prod

## Notes from memory

- The person asked which Estimates stand `pending` or `failed` and what blocks the close of the sprint and the push to prod, then said to do what can be done now. That led to Case 1090 for the clean branch.
- Case 1090 was first built with the agent pushing after the person's word. `/pre-spec` found that this contradicts `rule-github-repository` ("Only the owner pushes, by hand … by `! git push`"; "A session pushes nothing during a sprint"). The person chose that the owner pushes by hand, and the Case was ratified again in that form.
- The line of the milestone item closed `· sprint · defer`: Case 1090 updates `rule-clean-branch` and not the sprint page, so its decision line does not end the sprint item. The milestone should tick by itself once `rule-clean-branch` turns `built`.
- The run of `prod-0.4.0` failed. In Work Mode the person chose option (a): a new Case, 1091, which fixes the two tests and leaves the code and `checks.yml` as they are. The tag `prod-0.4.0` stays on the failed commit, and `prod-0.4.1` was pushed forward on the fix.
- The person switched the session back into Plan Mode once during Work Mode, after the first push. The check of the run was read-only then. The ticks and the new Case followed after the person left Plan Mode.
- The `case-guppi` of item C2 judged that the live check of Case 1087 needs no decision, so it wrote no Case and left its case file `case-1089.md` empty. It also wrote a working note, `cases/note-1089.md`, which nobody asked for.

## Direct instructions to the librarian

- `estimate-clean-branch-prod-commits-only-a-tested-copy` has two readings in this ledger, `failed` (run of `prod-0.4.0`) then `passed` (run of `prod-0.4.1`). The last one should stand. With it, `rule-clean-branch` should cascade to `built`, which ticks the milestone The clean branch of `entity-sprint-plugin`.
- Case 1090 and Case 1091 each carry one `update` with `change` alone, of `rule-clean-branch` and of `rule-event-log`: a History line, no other field.
- The brief of session 2214 said that no delete of `entity-link-graph` had been applied and no update of `lesson-ledger-reading-writes-a-bare-wikilink`. That is stale: the ledger of session 2026-11-02/0039 holds `decision[case 999.1][delete][entity-link-graph]`, and that of 2026-11-01/0141 holds `decision[case 978][update][lesson-ledger-reading-writes-a-bare-wikilink]`; `log.md` holds the delete as applied on 2026-11-02. Do not carry that sentence forward.
- `cases/note-1089.md` is no Case file. Judge whether it moves with the session folder or is left out.

## What actually got done

- Cases ratified: 1090 (the tag `prod-0.4.0` pushed by the owner and its run read), 1091 (the tests of `plan_path` build their paths for the machine they run on). Case 1089 was not built.
- Code: `.guppi/tests/test_event.py` (`test_a_long_file_path_stays_whole_and_plan_path_finds_it`) and `.guppi/tests/test_gate.py` (`test_plan_path_takes_the_last_line_under_claude_plans`) build their paths from `Path` parts written with `/`, with `from pathlib import Path` added. No code under `.guppi/guppi/` changed.
- The owner pushed `plugin`, `prod-0.4.0` and then `prod-0.4.1`. The run of `prod.yml` on `prod-0.4.1` committed the clean version to `prod`, with manifest version `0.4.1`.
- `uv run --project .guppi guppi test`: 2074 passed, 6 skipped, 2 deselected, the same as the baseline. `uv run --project .guppi guppi style`: clean.
- Readings: L1 (`estimate-spec-write-readers-take-the-cases-file`, passed, at `/hi`); L4 and L5 (`estimate-clean-branch-prod-commits-only-a-tested-copy`, failed then passed); L6 (`estimate-spec-capture-appends`, passed); L7 (`estimate-work-mode-runs-the-style-check-before-a-stop`, passed).
- Lessons: L8 (`lesson-ci-tests-write-windows-paths-by-hand`, addressed by case 1091).

## Debt

- No box of the Spec is debt.
- 2 boxes wait for the librarian: the `update` lines of `rule-clean-branch` and `rule-event-log`.
- The Estimates of `entity-sprint-plugin` stay `pending` for the closing Case of `/sprint-close`. This session did not finish their work, so Retro did not read them. Six of them look readable now:
  - `estimate-sprint-plugin-link-graph-is-gone`
  - `estimate-sprint-plugin-lesson-root-cause-holds-no-bare-link`
  - `estimate-sprint-plugin-skills-name-the-main-branch-by-its-setting`
  - `estimate-sprint-plugin-vault-writer-texts-name-the-main-branch`
  - `estimate-sprint-plugin-done-counts-a-one-off-reading`
  - `estimate-sprint-plugin-passed-one-off-estimate-is-not-read-again`
- `estimate-compact-recall-reloads` waits for the first compaction in Plan Mode with a Cases file beside the plan file. No compaction came in this session.
- `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` waits for an acknowledging reply after `/pre-spec` that waits for the person's word. None came: the acknowledging reply after `/pre-spec` ended with the Frontier.

## Observations

- The test suite had never run on Linux before the test step of `prod.yml`. `checks.yml` runs on Windows only. Two tests with Windows paths written by hand failed there first. Case 1091 fixed those two. Other Linux-only failures could still stand in code that the clean copy leaves out.
- `claude plugin validate` passed "with warnings" on both runs. The warnings were not read.
- `estimate-sprint-plugin-ci-writes-a-clean-branch` is named by the milestone item, but the run is read by `estimate-clean-branch-prod-commits-only-a-tested-copy`. The item's words "is read by its Estimate" point at the first, which had already passed.

## For the next session

- Whether `checks.yml` gets a Linux runner for its test job, so that a failure that only shows on Linux appears before a tag. That would change `rule-github-repository` and the Criterion of `estimate-clean-branch-prod-commits-only-a-tested-copy` ("`.github/workflows/checks.yml` does not change"). The person put it aside in this session in favour of the narrow fix.
- The six readable Estimates of `entity-sprint-plugin` listed under Debt could be taken before the close.

## Ask the person

- `estimate-spec-write-shows-the-boxes-in-the-plan-file` — needs the person — In VS Code, at the exit of Plan Mode of session 0041 and after the ticks of Work Mode, did the map of the plan file show its boxes as checkboxes, with the ticked tasks ticked, in the way you want?

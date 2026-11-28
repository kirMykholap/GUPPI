# Brief — 2026-11-28, librarian of session 0041

## Where things stand

- Session 0041 of the sprint `plugin`, 2026-11-28. Cases ratified: 1090 (the tag `prod-0.4.0` pushed by the owner and its run read) and 1091 (the tests of `plan_path` build their paths for the machine they run on). Case 1089 was not built (handoff).
- Code: `.guppi/tests/test_event.py` and `.guppi/tests/test_gate.py` build their paths from `Path` parts written with `/`; no code under `.guppi/guppi/` changed. The owner pushed `plugin`, `prod-0.4.0` and then `prod-0.4.1`; the run of `prod.yml` on `prod-0.4.1` committed the clean version to `prod`, manifest version `0.4.1`. `guppi test` 2074 passed, 6 skipped, 2 deselected; `guppi style` clean (handoff).
- Readings: L1 `estimate-spec-write-readers-take-the-cases-file` passed; L4 and L5 `estimate-clean-branch-prod-commits-only-a-tested-copy` failed, then passed; L6 `estimate-spec-capture-appends` passed; L7 `estimate-work-mode-runs-the-style-check-before-a-stop` passed. Lesson L8 `lesson-ci-tests-write-windows-paths-by-hand`, addressed by case 1091 (handoff).
- `guppi materialize` printed `written with 8 entries` for `vault/raw/2026-11-28/0041/materialize.yaml` and `extended with 0 entries` for the yaml of 2214. The ledger has 8 lines (`wc -l`); the `entries` list holds 8 records, one per line 1 to 8, so every line is accounted for; `unparsed: []`. 2 records under `decisions` (1090, 1091), each with `spec: vault/raw/2026-11-28/0041/spec.md`.
- Entries by kind: 0 `create`, 2 `update`, 5 `estimate`, 1 `lesson`. All 8 entries and both decision records carry `applied` (10 marks, `grep`). None carries `failed`, `exists`, `incomplete`, `near`, `librarian` or `merged`.
- Index check: no `create` entry in the yaml; no entry merged, none marked `near`.
- Handoff instructions: (1) `estimate-clean-branch-prod-commits-only-a-tested-copy` took L4 then L5 in ledger order: History `pending → failed` then `failed → passed`, status `passed`, `## Result` from L5. The cascade set `rule-clean-branch` `draft → built`, and `guppi sprint` wrote the milestone The clean branch as `### [x]` (`git diff`, `log.md`). (2) The `update` entries of case 1090 and case 1091 each wrote one History line, `updated: <change>`, on `rule-clean-branch` and `rule-event-log`; no other field of either page changed but the cascaded `status` of `rule-clean-branch` (`git diff`). (3) The sentence on `entity-link-graph` and `lesson-ledger-reading-writes-a-bare-wikilink` of the 2214 brief is not carried. (4) `cases/note-1089.md`: not judged by the librarian; see Flags and Next session.
- `guppi generate` printed 11 pages written or changed for 0041 and 0 for 2214, no line on stderr. It ticked the two `update` lines of each of the two Cases in `vault/raw/2026-11-28/0041/spec.md` (lines 22, 27, 88, 143), and the two `read` lines of `estimate-spec-capture-appends` and the two of `estimate-spec-write-readers-take-the-cases-file` in the 2214 Spec, whose open-check count of 1087 went from 3 to 1 (`git diff`). No unticked Spec line holds `guppi sprint-close --apply`. The cascade set `rule-clean-branch`, `rule-spec-capture` and `rule-work-mode` `draft → built` (`log.md`).
- Pages created (`git status`, `log.md`): decisions 2 (`decision-case-1090`, `decision-case-1091`); lessons 1 (`lesson-ci-tests-write-windows-paths-by-hand`).
- Pages updated (`git status`, `log.md`): estimates 4 (the four of the readings, each to `passed`); rules 4 (`rule-clean-branch` and `rule-event-log` by their entries; `rule-clean-branch`, `rule-spec-capture` and `rule-work-mode` by the cascade).
- `guppi cleanup` printed `0 page(s) moved`. `guppi render` printed nothing and wrote no file; `guppi render --check` exit 0, no line. `guppi sprint` rewrote `sprint.md` (the milestone The clean branch ticked, its item line gone; the milestone The plugin with its two items as lines); `guppi backlog` and `guppi glossary` left their files unchanged (`git status`). None of cleanup, render, sprint, backlog and glossary printed a line on stderr.

Synthesis. Greps: `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 75 lines; `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 19 lines.
- `lesson-ci-tests-write-windows-paths-by-hand` — none: no index line of either Grep names a test suite that runs on one operating system only, so that a test with a path written by hand for that system fails first on another runner; it stays `new`.

## Readings due

26 Estimates: 0 `failed`, 26 `pending`. Unticked `read` lines: `vault/archive/plugin/2026-11-27/2214/raw/spec.md` lines 128 and 870, both of `estimate-compact-recall-reloads` (moved by `guppi archive`, below); `vault/raw/2026-11-28/0041/spec.md` holds no unticked line (`grep`).

- `estimate-spec-write-shows-the-boxes-in-the-plan-file` — `rule-spec-write` (draft) — method: by hand, after the exit of Plan Mode and the first tick of Work Mode in the VS Code extension of the next session whose plan file holds a ratified Case, the person's answer.
- `estimate-compact-recall-reloads` — `rule-compact-recall` (draft) — `read` line 870 of the archived 2214 Spec — method: `pytest test_recall.py`; by hand, after the first compaction in Plan Mode of a later session with a Cases file beside its plan file. The handoff says no compaction came in session 0041.
- `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` — `rule-orchestration` (draft) — method: by hand, after an acknowledging reply after `/pre-spec` that waits for the person's word, its transcript. The handoff says none came: the acknowledging reply after `/pre-spec` ended with the Frontier.
- `estimate-orchestration-signs-items-taken-together` — `rule-orchestration` (draft) — method: by hand, after the first batch taken up together in Plan Mode in which a summary carries a line Other Case naming a Case of the session.
- `estimate-carry-over-writes` — `rule-carry-over` (draft) — method: `guppi render --check`; by hand, after a `/carry` of a session whose `frontier.md` holds an open line of the source `stop`. The handoff names no `/carry`.
- `estimate-hi-writes-frontier` — `rule-skill-hi` (draft) — method: by hand, after the reply that acknowledges the opening Case of `/sprint-open` in the session after the close of a sprint, the person's answer.
- `estimate-ask-query-before-a-create` — `rule-ask` (draft) — method: by hand, after the first build of `case-guppi` whose Case proposes a create without a ref. The yaml of this session holds no `create`.
- `estimate-case-build-runs-the-vault-query-first` — `rule-case-build` (draft) — method: by hand, after the first build whose Case proposes a create without a ref. The yaml of this session holds no `create`.
- `estimate-case-build-goes-on-after-a-live-compaction` — `rule-case-build` (draft) — method: by hand, after the first compaction of a `case-guppi` in a working session. The handoff names none.
- `estimate-case-build-keeps-the-old-form-until-the-writer-is-live` — `rule-case-build` (draft) — method: by hand, after the first Case built under the Render that names a test over a live file and changes a reader in code and the text or the writer it reads.
- `estimate-case-build-offers-a-page-for-code-no-page-covers` — `rule-case-build` (draft) — method: by hand, at the Retro of the session whose Render asks `context` for why the page was chosen; by hand, after a session in which `case-guppi` settles a page for code that no page covers.
- `estimate-skill-merge-main-joins-a-conflicted-page` — `rule-skill-merge-main` (draft) — method: by hand, after the first `/merge-main` whose merge of `main` leaves a conflicted page. `git log --merges` printed no merge commit.
- `estimate-skill-pr-review-takes-a-pull-request-whole` — `rule-skill-pr-review` (draft) — method: by hand, after the first pull request from another account merged by `/pr-review` after the close of `plugin`.
- `estimate-sprint-close-takes-the-readings-in-groups` — `rule-sprint-close` (draft) — method: by hand, after the Work Mode of a session that closed a sprint, its closing Case and ledger.
- `estimate-sprint-plugin-case-guppi-level-trial-decided` — `entity-sprint-plugin` (draft) — method: by hand, in the session that closes the sprint `plugin`, the output of `guppi agents` and the findings of `ask-guppi`, the person's answer.
- `estimate-sprint-plugin-close-steps-run-from-the-line` — `entity-sprint-plugin` (draft) — method: by hand, at the end of Work Mode of the session that closes `entity-sprint-plugin`.
- `estimate-sprint-plugin-pull-requests-reviewed-on-github` — `entity-sprint-plugin` (draft) — method: by hand, a pull request from a second account read on GitHub, before the close of the sprint.
- `estimate-sprint-plugin-frontierguard-build-read-its-folders-readers` — `entity-sprint-plugin` (draft) — method: by hand, after a `case-guppi` build of the sprint `plugin` whose Case adds a file outside `vault/wiki/`, its agent transcript and case file.
- `estimate-sprint-plugin-retro-loads-in-the-cli` — `entity-sprint-plugin` (draft) — method: by hand, after a call of `/retro` by the agent at the end of `/work` in the Claude Code CLI, the transcript of that session.
- `estimate-sprint-plugin-done-counts-a-one-off-reading` — `entity-sprint-plugin` (draft) — method: by hand, after the librarian's run of session 0816, the Purpose of `vault/wiki/entities/entity-sprint-plugin.md`. This run did not change `entity-sprint-plugin.md` (`git status`).
- `estimate-sprint-plugin-lesson-root-cause-holds-no-bare-link` — `entity-sprint-plugin` (draft) — method: by hand, after the librarian's run that applies the update of `lesson-ledger-reading-writes-a-bare-wikilink`, the output of `guppi check` and of `git log -p -1` of that page. This run: the yaml holds no entry of that lesson and the page did not change (`git status`); `guppi check` exit 0, no line. The handoff names the line `decision[case 978][update][lesson-ledger-reading-writes-a-bare-wikilink]` in the ledger of 2026-11-01/0141.
- `estimate-sprint-plugin-link-graph-is-gone` — `entity-sprint-plugin` (draft) — method: by hand, after the librarian's run that applies the delete of `entity-link-graph` and renders `.claude/settings.json`, the outputs of `guppi links entity-guppi`, `git status`, `guppi test`, a Grep, and the SessionStart key of `.claude/settings.json`. This run: the yaml holds no delete; `guppi render` did not rewrite `.claude/settings.json` (`git status`); `guppi test` exit 0, 2074 passed, 6 skipped, 2 deselected. The handoff names the line `decision[case 999.1][delete][entity-link-graph]` in the ledger of 2026-11-02/0039 and the delete in `log.md` as applied on 2026-11-02.
- `estimate-sprint-plugin-passed-one-off-estimate-is-not-read-again` — `entity-sprint-plugin` (draft) — method: by hand, after the librarian's run of session 2003, `vault/wiki/case-schema.md`, `.claude/agents/case-guppi.md`, `.claude/skills/pre-spec/SKILL.md` and `vault/wiki/estimates/schema.yaml`. This run left all four unchanged (`git status`).
- `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` — `entity-sprint-plugin` (draft) — method: by hand, after the librarian's run of the session that sets this method, an install from a copy of `guppi ship --allow-draft` in a project made by `git init -b master`, taken to its own librarian's run. This run ran no `guppi ship`.
- `estimate-sprint-plugin-skills-name-the-main-branch-by-its-setting` — `entity-sprint-plugin` (draft) — method: by hand, after the librarian's run of the session that sets this method, a Grep of the pages and files the Criterion names for `main` and `{{main_branch}}`, and `guppi render --check`. This run: `guppi render --check` exit 0, no line; `guppi render` rewrote no file (`git status`).
- `estimate-sprint-plugin-vault-writer-texts-name-the-main-branch` — `entity-sprint-plugin` (draft) — method: by hand, after the librarian's run of the session that sets this method, a Grep of the pages and files the Criterion names. This run: the render did not rewrite `.claude/agents/librarian-guppi.md`, and `guppi glossary` left `glossary.md` unchanged (`git status`).

`guppi archive` printed `raw/2026-11-27/2214 → archive/plugin/2026-11-27/2214/raw`, no line on stderr. No `pending` Estimate's `method` names the archive step.

## Flags

- No entry `incomplete`, `failed`, `near` or `unparsed`. No failed Estimate.
- Lint (`guppi check`, exit 0): no line.
- No MOC candidate, no stale defer and no contradiction printed by `guppi check`, `guppi backlog` or this run.
- Handoff instruction to judge whether `vault/raw/2026-11-28/0041/cases/note-1089.md`, a working note that no one asked for and no Case file, moves with the session folder or is left out: not judged here; the librarian decides only whether a `create` is a duplicate. The file stands in the session folder (`ls`), which `guppi archive` keeps as the session of the run.
- Handoff note: the `case-guppi` of item C2 wrote no Case and "left its case file `case-1089.md` empty"; `vault/raw/2026-11-28/0041/cases/` holds `case-1090.md`, `case-1091.md`, `note-1089.md`, `note-1090.md` and `note-1091.md`, and no `case-1089.md` (`ls`).
- Handoff observation: the suite had never run on Linux before the test step of `prod.yml`, and `checks.yml` runs on Windows only; other Linux-only failures could still stand in code that the clean copy leaves out.
- Handoff observation: `claude plugin validate` passed "with warnings" on both runs of `prod.yml`; the warnings were not read.
- Handoff observation: the milestone item of The clean branch named `estimate-sprint-plugin-ci-writes-a-clean-branch` ("is read by its Estimate"), while the run was read by `estimate-clean-branch-prod-commits-only-a-tested-copy`; the first had already passed.
- Handoff note: the person switched the session back into Plan Mode once during Work Mode, after the first push; the ticks and Case 1091 followed after the person left Plan Mode.

## Next session

Cases
- Whether `checks.yml` gets a Linux runner for its test job, so that a failure that only shows on Linux appears before a tag; that would change `rule-github-repository` and the Criterion of `estimate-clean-branch-prod-commits-only-a-tested-copy` ("`.github/workflows/checks.yml` does not change") (handoff, For the next session).
- The six readable Estimates of `entity-sprint-plugin` listed under Debt of the handoff could be taken before the close: `estimate-sprint-plugin-link-graph-is-gone`, `estimate-sprint-plugin-lesson-root-cause-holds-no-bare-link`, `estimate-sprint-plugin-skills-name-the-main-branch-by-its-setting`, `estimate-sprint-plugin-vault-writer-texts-name-the-main-branch`, `estimate-sprint-plugin-done-counts-a-one-off-reading`, `estimate-sprint-plugin-passed-one-off-estimate-is-not-read-again` (handoff, For the next session).
- Whether `vault/raw/2026-11-28/0041/cases/note-1089.md`, no Case file, moves with the session folder or is left out (handoff, Direct instructions to the librarian).

Work
- none

Ask the person
- `estimate-spec-write-shows-the-boxes-in-the-plan-file` — needs the person — In VS Code, at the exit of Plan Mode of session 0041 and after the ticks of Work Mode, did the map of the plan file show its boxes as checkboxes, with the ticked tasks ticked, in the way you want?

## Readings at the close

- `uv run --project .guppi guppi test`: exit 0, 2074 passed, 6 skipped, 2 deselected.
- `uv run --project .guppi guppi check`: exit 0, no line.
- Live pages (`find vault/wiki/<category> -name "*.md"`): decisions 704, rules 90, entities 5, estimates 405, lessons 76, insights 19; 11 files at the root of `vault/wiki/`. Files under `vault/archive/` (`find -name "*.md"`): 3530 before `guppi archive` and 3540 after it.
- `guppi archive` moved `raw/2026-11-27/2214` to `vault/archive/plugin/2026-11-27/2214/raw`, exit 0; `raw/2026-11-28/0041` is the session of the run and stays.

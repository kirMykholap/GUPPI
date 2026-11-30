# Brief — 2026-11-30, librarian of session 1154

## Where things stand

- Session 1154 of the sprint `plugin`, 2026-11-30. Cases ratified: 1113 (the first commit on an unborn main branch adds `.claude/settings.local.json` to `.git/info/exclude` before `git add -A`), 1114 (the lint test of the clean version keeps no exception), 1115 (a Case names the run behind an output or marks it as not run), 1116 (`insight-orchestration-frontier-closer-leaves-the-box-open` set `actioned`, no change of code or text) and 1117 (the Stop check refuses a fence that holds a line of another Case) (handoff).
- Code: `.guppi/guppi/casecheck.py` — `list_showing` reads a fence as a list showing only when each id is the heading's Case or one of its sub-cases, by `in_family`. Tests: `.guppi/tests/test_casecheck.py` gained `test_stop_list_a_line_of_another_case_under_a_heading_is_refused`; `.guppi/tests/test_ship.py` lost `WAITING_LINT_LINE`, its comment and its filter. `guppi test` 2104 passed, 6 skipped, 2 deselected; `guppi style` clean (handoff).
- Readings: ledger line 1 (`/hi`) and the four Retro readings — `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit` (line 12), `estimate-clean-branch-copy-passes-its-lint` (line 13), `estimate-case-build-marks-an-output-it-did-not-run` (line 14) and `estimate-case-check-refuses-a-fence-with-another-cases-line` (line 15) — all `passed`. Lesson, line 16: `lesson-ask-searches-the-archive-by-a-fragment-of-a-slug` (handoff, yaml).
- `guppi materialize` printed `written with 16 entries` for `vault/raw/2026-11-30/1154/materialize.yaml` and `extended with 0 entries` for the yaml of 0009. The ledger has 16 lines (`wc -l`); the `entries` list holds records for lines 1 to 13 and 16; lines 14 and 15, the Retro readings of the two new Estimates, are folded into the `create` entries of lines 6 and 10 (`folded: [14]`, `folded: [15]`), so every line is accounted for; `unparsed: []`. 5 records under `decisions` (cases 1113 to 1117).
- Entries by kind, from the ledger: 8 `update`, 2 `create` (both Estimates), 3 `estimate` readings (lines 1, 12 and 13; lines 14 and 15 folded into the `create` entries), 1 `lesson`; the synthesis added 1 `create` (an Insight) and 2 `update` (lessons). After `generate`, every entry and every decision record carries `applied` (`grep`, 22 marks). None carries `failed`, `exists`, `incomplete`, `near` or `merged`; 3 carry `librarian: synthesis`.
- Index check: no `create` entry other than an Estimate, so no index Grep was run for it; the lesson's root cause was compared in the synthesis below.
- Handoff instructions: (1) the ledger of 1154 holds each decision line once (16 lines, lines 2 to 11 the decision lines), and each page was applied once (`log.md`); (2) `insight-case-build-claims-the-output-of-a-run-it-did-not-make`, `insight-orchestration-frontier-closer-leaves-the-box-open` and `insight-orchestration-writes-from-its-own-reading` stand `actioned` with `addressed_by` `[[decision-case-1115]]`, `[[decision-case-1116]]` and `[[decision-case-1117]]`; `guppi check` printed no line, exit 0; (3) `guppi render` rewrote `.claude/skills/sprint-open/SKILL.md` and `.claude/agents/case-guppi.md` (`git status`); (4) `estimate-clean-branch-copy-passes-its-lint` took the reading of line 1, the Criterion of Case 1114 and then the reading of line 13, the last one, and stands `passed` (`log.md`).
- `guppi generate` printed 0 pages written or changed for 0009 and 23 for 1154. It ticked every task line of Cases 1113 to 1117 in the 1154 Spec and the two `read` lines of `estimate-clean-branch-copy-passes-its-lint` in the 0009 Spec (`git diff`). No unticked Spec line holds `guppi sprint-close --apply`; after `render` no `- [ ]` line stands in the 1154 Spec (`grep`).
- Pages created (`git status`, `log.md`): decisions 5 (`decision-case-1113` to `decision-case-1117`); estimates 2 (`estimate-case-build-marks-an-output-it-did-not-run`, `estimate-case-check-refuses-a-fence-with-another-cases-line`, both `passed`); insights 1 (`insight-ask-guppi-search-reaches-the-archive`, `open`, severity 2); lessons 1 (`lesson-ask-searches-the-archive-by-a-fragment-of-a-slug`, `clustered`).
- Pages updated (`git status`, `log.md`): rules 4 (`rule-skill-sprint-open`, `rule-case-build`, `rule-case-check`; `rule-clean-branch`, `draft → built` by the cascade); estimates 2 (`estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit`, `estimate-clean-branch-copy-passes-its-lint`); insights 3 (the three set `actioned` above); lessons 1 (`lesson-prespec-ask-guppi-glob-reached-the-archive`, clustered), beside the new lesson clustered in the same run.
- `generate` archived 4 lessons by the cascade of the actioned Insights and `guppi cleanup` printed `4 page(s) moved` to `vault/archive/plugin/2026-11-30/1154/lessons/`: `lesson-case-build-context-claims-a-run-it-did-not-make`, `lesson-case-build-foresees-the-output-of-a-command-it-did-not-run`, `lesson-orchestration-batch-showing-copies-the-fence-of-the-wrong-case`, `lesson-orchestration-frontier-closer-edited-at-the-tail-alone`.
- `guppi sprint` rewrote `vault/wiki/sprint.md`: the milestone "The clean branch" is now `[x]` (`rule-clean-branch` `built`, `estimate-sprint-plugin-ci-writes-a-clean-branch` `passed`); "The plugin" stays open with 2 items. `guppi backlog` rewrote `vault/wiki/backlog.md`: 13 items, 15 before (three Insights left as `actioned`, the new Insight came in). `guppi glossary` left its file unchanged. None of generate, cleanup, render, sprint, backlog and glossary printed a line on stderr.

Synthesis. Greps: `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 83 lines; `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 20 lines.
- `lesson-ask-searches-the-archive-by-a-fragment-of-a-slug` — joined `lesson-prespec-ask-guppi-glob-reached-the-archive` (status `new`, no Insight) under the new Insight `insight-ask-guppi-search-reaches-the-archive`; both lessons `clustered`. The lesson entry carries no `addressed_by`, so the Insight is born `open`.

## Readings due

13 Estimates: 0 `failed`, 13 `pending` (Grep of `^status: (pending|failed)` over `vault/wiki/estimates/`). No unticked `read` line stands in the 1154 Spec; each line below takes its place from the page's `method`.

- `estimate-sprint-plugin-readings-due-taken-before-the-close` — `entity-sprint-plugin` (draft) — method: by hand, after the librarian's run of the session that sets this Estimate (1943): its `ledger.md`, its `handoff.md` and `vault/wiki/estimates/`. This run: `estimate-sprint-plugin-review-check-left-the-sprint`, `estimate-case-build-goes-on-after-a-live-compaction`, `estimate-sprint-plugin-frontierguard-build-read-its-folders-readers` and `estimate-compact-recall-reloads` stand `passed`; `estimate-orchestration-signs-items-taken-together` stands `pending`; this run read no ledger or handoff of session 1943.
- `estimate-sprint-plugin-case-guppi-level-trial-decided` — `entity-sprint-plugin` (draft) — method: by hand, in the session that closes the sprint `plugin`: the output of `guppi agents` and the findings of `ask-guppi`, the person's answer.
- `estimate-sprint-plugin-close-steps-run-from-the-line` — `entity-sprint-plugin` (draft) — method: by hand, at the end of Work Mode of the session that closes `entity-sprint-plugin`.
- `estimate-sprint-close-takes-the-readings-in-groups` — `rule-sprint-close` (draft) — method: by hand, after the Work Mode of a session that closed a sprint. Not seen.
- `estimate-skill-merge-main-joins-a-conflicted-page` — `rule-skill-merge-main` (draft) — method: by hand, after the first `/merge-main` whose merge of `main` leaves a conflicted page. Not seen: `git log --merges` printed no commit, and no `merge.md` stands under `vault/raw/`.
- `estimate-orchestration-signs-items-taken-together` — `rule-orchestration` (draft) — method: by hand, after the first batch of items taken up together in Plan Mode under the new Render in which a summary carries a line Other Case naming a Case of the session. Not seen: the handoff says no event came in this session; the 1154 ledger and `work.md` hold no `Other Case` (`grep`).
- `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` — `rule-orchestration` (draft) — `deferred_by` `decision-case-1108` — method: by hand, after an acknowledging reply after `/pre-spec` that waits for the person's word. Not seen.
- `estimate-ask-query-before-a-create` — `rule-ask` (built) — `deferred_by` `decision-case-1108` — method: by hand, after the first build of `case-guppi` whose Case proposes a create without a ref, under the Render of `rule-ask`. Not seen.
- `estimate-case-build-runs-the-vault-query-first` — `rule-case-build` (built) — `deferred_by` `decision-case-1108` — method: by hand, after the first build of `case-guppi` on the Render that holds the sentence on when the vault query runs, whose Case proposes a create without a ref. Not seen.
- `estimate-case-build-keeps-the-old-form-until-the-writer-is-live` — `rule-case-build` (built) — `deferred_by` `decision-case-1108` — method: by hand, after the first Case built under the Render that names a test over a live file. Not seen.
- `estimate-case-build-offers-a-page-for-code-no-page-covers` — `rule-case-build` (built) — `deferred_by` `decision-case-1108` — method: by hand, at the Retro of the session whose Render asks context for why the page was chosen; by hand, after a session in which `case-guppi` settles a page for code that no page covers. Not seen.
- `estimate-carry-over-writes` — `rule-carry-over` (draft) — `deferred_by` `decision-case-1108` — method: `guppi render --check`; by hand, after a `/carry` of a session whose `frontier.md` holds an open line of the source `stop`. Not seen.
- `estimate-skill-pr-review-takes-a-pull-request-whole` — `rule-skill-pr-review` (draft) — `deferred_by` `decision-case-1108` — method: by hand, after the first pull request from an account other than the owner's is merged into `main` by `/pr-review` after the close of `plugin`. Not seen.

## Flags

- Entries marked `incomplete`, `failed`, `near` or `unparsed`: none in the 1154 yaml.
- Failed Estimates: none.
- Contradiction: `vault/wiki/sprint.md`, written by `guppi sprint` from the statuses of this run, marks the milestone "The clean branch" `[x]`, since `rule-clean-branch` went `draft → built` and `estimate-sprint-plugin-ci-writes-a-clean-branch` stands `passed` (its Result of 2026-11-03, run 41552724295 on tag `prod-0.3.0`); the item line of `entity-sprint-plugin` still says "what remains: the owner pushes `plugin` and a tag of the form `prod-x.y.z`", and the handoff (Debt, For the next session) says the milestone waits for that push.
- Stale defer: `vault/wiki/backlog.md` gives `rule-work-mode` "put off in 31 sessions"; the other 12 items are put off in 0 sessions.
- Handoff observation: `guppi caseid --next --session` takes the eight-character session id (`0bdc0334`); a first call with `11:54:28` printed "no plan file of session 11:54:28".
- Handoff observation: `ask-guppi` reported at `/pre-spec` that it did not check whether `decision-case-1080`, the defer on `rule-work-mode`, bears on the branch line that Case 1113 relies on.
- Lint: `guppi check` printed no line, exit 0.
- Reads this frame says the job does not need: none.

## Next session

Cases
- The milestone The clean branch: the owner pushes `plugin` and a tag `prod-x.y.z`, and the CI run is read by `estimate-sprint-plugin-ci-writes-a-clean-branch`. The push is the person's action (handoff, For the next session); `sprint.md` now marks that milestone `[x]` while the sprint page says what remains is that push (Flags).
- Whether the frame of `ask-guppi` needs a guard that refuses a Glob over `vault/archive/` by a fragment of a slug (handoff, For the next session); the lesson is now a child of the open `insight-ask-guppi-search-reaches-the-archive`.

Work
- none

Ask the person
- none

## Readings at the close

- `uv run --project .guppi guppi test`: 2104 passed, 6 skipped, 2 deselected.
- `uv run --project .guppi guppi check`: no line, exit 0.
- Pages under `vault/wiki/` (`ls`): decisions 749, entities 5, estimates 418, insights 21, lessons 80, rules 90. Pages under `vault/archive/` (`find`): 3626.

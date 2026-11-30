# Brief — 2026-11-30, librarian of session 0009

## Where things stand

- Session 0009 of the sprint `plugin`, 2026-11-30. Cases ratified: 1109 (on an unborn main branch the first task line of the opening Case makes the first commit before `git switch -c <id>`), 1111 (`estimate-orchestration-signs-items-taken-together` left waiting, one History line) and 1112 (the lint test of the clean version, the kept empty `children`, the new `method` of `estimate-plan-mode-verified`). Case 1110 was replaced in Work Mode by Case 1112 (handoff).
- Code: `.guppi/guppi/ship.py` gained `KEPT_EMPTY`, so `shipped_page` keeps `children` as an empty list where it keeps none of its pages. Tests in `.guppi/tests/test_ship.py`: new `test_own_lint_passes_over_the_copy`; `test_it_writes_the_shipped_values` asserts the empty `children`. `guppi test` 2103 passed, 6 skipped, 2 deselected; `guppi style` clean (handoff).
- Reading, ledger line 10: `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit` `passed`. Lesson, ledger line 11: `lesson-case-build-foresees-the-output-of-a-command-it-did-not-run` (handoff, yaml).
- `guppi materialize` printed `written with 11 entries` for `vault/raw/2026-11-30/0009/materialize.yaml` and `extended with 0 entries` for the yaml of 1943. The ledger has 11 lines (`wc -l`); the `entries` list holds records for lines 1 to 9 and 11; line 10, the reading, is folded into the `create` of line 2 (`folded: [10]`), so every line is accounted for; `unparsed: []`. 4 records under `decisions` (cases 1109, 1110, 1111, 1112).
- Ledger lines 3 to 5 (Case 1110) carry `superseded_by: ['1112']` and were not applied; lines 7 to 9 (Case 1112, `{supersedes:case 1110}`) were applied to the same three pages. `decision-case-1110` was written, marked superseded by `decision-case-1112`, and moved by `guppi cleanup` to `vault/archive/plugin/2026-11-30/0009/decisions/` (`log.md`, `git status`).
- Entries by kind, from the ledger: 6 `update`, 3 `create` (all Estimates), 1 `lesson`; the synthesis added 1 `create` (an Insight) and 2 `update` (lessons). After `generate`, 14 `applied` marks stand: 10 entries and the 4 decision records (`grep`). One entry carries `incomplete` (Flags). None carries `failed`, `exists`, `near` or `merged`; 3 carry `librarian: synthesis`.
- Index check: no `create` entry other than an Estimate; the lesson's root cause was compared in the synthesis below.
- Handoff instructions: (1) only Case 1112 was applied to `estimate-plan-mode-verified`, `rule-clean-branch` and `estimate-clean-branch-copy-passes-its-lint`; Case 1110 is marked superseded; (2) the Frontier line C4 of session 0009 closes with `case 1112`, as it stood; (3) `estimate-plan-mode-verified` took only the new `method`, its status stays `passed` (Grep); (4) `estimate-orchestration-signs-items-taken-together` took only a History line, its status stays `pending`; (5) `guppi render` rewrote `.claude/skills/sprint-open/SKILL.md`, which now holds `chore: first commit` (`git diff --stat`, `grep -c`).
- `guppi generate` printed 0 pages written or changed for 1943 and 13 for 0009. It ticked the `update`, `create`, render and `read` lines of Case 1109, the `update` line of Case 1111 and the `update` and `create` lines of Case 1112 in the 0009 Spec (`git diff`). No unticked Spec line holds `guppi sprint-close --apply`.
- Pages created (`git status`, `log.md`): decisions 4 (`decision-case-1109`, `decision-case-1110`, `decision-case-1111`, `decision-case-1112`; 1110 then archived); estimates 2 (`estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit`, `estimate-clean-branch-copy-passes-its-lint`); insights 1 (`insight-case-build-claims-the-output-of-a-run-it-did-not-make`); lessons 1 (`lesson-case-build-foresees-the-output-of-a-command-it-did-not-run`).
- Pages updated (`git status`, `log.md`): rules 2 (`rule-skill-sprint-open`; `rule-clean-branch`, also `built → draft` by the cascade on its new `pending` Estimate); estimates 2 (`estimate-plan-mode-verified`, `estimate-orchestration-signs-items-taken-together`); lessons 1 (`lesson-case-build-context-claims-a-run-it-did-not-make`, clustered), beside the new lesson clustered in the same run.
- `guppi cleanup` printed `1 page(s) moved`. `guppi render` rewrote `.claude/skills/sprint-open/SKILL.md`; `guppi sprint` rewrote `vault/wiki/sprint.md` (the milestone "The clean branch" is open again, `rule-clean-branch` `draft`); `guppi backlog` rewrote `vault/wiki/backlog.md` (15 items, 14 before: the new Insight, severity 2); `guppi glossary` left its file unchanged. None of generate, cleanup, render, sprint, backlog and glossary printed a line on stderr.
- `guppi archive` moved `raw/2026-11-29/1943` to `archive/plugin/2026-11-29/1943/raw`, no line on stderr; it kept 0009, the session of this run.

Synthesis. Greps: `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 81 lines; `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 19 lines.
- `lesson-case-build-foresees-the-output-of-a-command-it-did-not-run` — joined `lesson-case-build-context-claims-a-run-it-did-not-make` (status `new`) under the new Insight `insight-case-build-claims-the-output-of-a-run-it-did-not-make`; both lessons `clustered`. The lesson entry carries no `addressed_by`, so the Insight is born `open`.

## Readings due

14 Estimates: 0 `failed`, 14 `pending` (Grep of `^status: (pending|failed)` over `vault/wiki/estimates/`). Unticked `read` lines: `vault/raw/2026-11-30/0009/spec.md` lines 35 and 215 (`estimate-clean-branch-copy-passes-its-lint`); `vault/archive/plugin/2026-11-29/1943/raw/spec.md` lines 37 and 183 (`estimate-sprint-plugin-readings-due-taken-before-the-close`), the 1943 Spec as `guppi archive` moved it.

- `estimate-clean-branch-copy-passes-its-lint` — `rule-clean-branch` (draft) — `read` lines 35 and 215 of the 0009 Spec — method: `uv run --project .guppi pytest .guppi/tests/test_ship.py -k own_lint`; by hand, after the librarian's run of this session: the same command, its output recorded in the estimate line. This run: `generate` wrote the `method` of `estimate-plan-mode-verified` as `uv run --project .guppi pytest .guppi/tests/test_spec.py .guppi/tests/test_prespec.py, the pipeline over the children; by hand, at the Retro of a session whose Spec holds a create without a ref: …`, with no `make` target, status `passed`; `.guppi/tests/test_ship.py` still holds `WAITING_LINT_LINE` (line 1494); `guppi test` printed 2103 passed, 6 skipped, 2 deselected, exit 0; this run did not run `pytest .guppi/tests/test_ship.py -k own_lint`.
- `estimate-sprint-plugin-readings-due-taken-before-the-close` — `entity-sprint-plugin` (draft) — `read` lines 37 and 183 of the 1943 Spec — method: by hand, after the librarian's run of the session that sets this Estimate: its `ledger.md`, its `handoff.md` and `vault/wiki/estimates/`. This run: `vault/wiki/estimates/` holds the 14 `pending` Estimates of this list and no `failed` one; `estimate-orchestration-signs-items-taken-together` took a History line from Case 1111 and stands `pending`; this run read no ledger or handoff of session 1943.
- `estimate-sprint-plugin-case-guppi-level-trial-decided` — `entity-sprint-plugin` (draft) — method: by hand, in the session that closes the sprint `plugin`: the output of `guppi agents` and the findings of `ask-guppi`, the person's answer.
- `estimate-sprint-plugin-close-steps-run-from-the-line` — `entity-sprint-plugin` (draft) — method: by hand, at the end of Work Mode of the session that closes `entity-sprint-plugin`.
- `estimate-sprint-close-takes-the-readings-in-groups` — `rule-sprint-close` (draft) — method: by hand, after the Work Mode of a session that closed a sprint. Not seen.
- `estimate-skill-merge-main-joins-a-conflicted-page` — `rule-skill-merge-main` (draft) — method: by hand, after the first `/merge-main` whose merge of `main` leaves a conflicted page. Not seen.
- `estimate-orchestration-signs-items-taken-together` — `rule-orchestration` (draft) — method: by hand, after the first batch of items taken up together in Plan Mode under the new Render in which a summary carries a line Other Case naming a Case of the session. Not seen: the handoff says the batch of Cases 1109, 1110 and 1111 carried none.
- `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` — `rule-orchestration` (draft) — `deferred_by` `decision-case-1108` — method: by hand, after an acknowledging reply after `/pre-spec` that waits for the person's word. Not seen.
- `estimate-ask-query-before-a-create` — `rule-ask` (built) — `deferred_by` `decision-case-1108` — method: by hand, after the first build of `case-guppi` whose Case proposes a create without a ref, under the Render of `rule-ask`. Not seen.
- `estimate-case-build-runs-the-vault-query-first` — `rule-case-build` (built) — `deferred_by` `decision-case-1108` — method: by hand, after the first build of `case-guppi` on the Render that holds the sentence on when the vault query runs, whose Case proposes a create without a ref. Not seen.
- `estimate-case-build-keeps-the-old-form-until-the-writer-is-live` — `rule-case-build` (built) — `deferred_by` `decision-case-1108` — method: by hand, after the first Case built under the Render that names a test over a live file. Not seen.
- `estimate-case-build-offers-a-page-for-code-no-page-covers` — `rule-case-build` (built) — `deferred_by` `decision-case-1108` — method: by hand, at the Retro of the session whose Render asks context for why the page was chosen; by hand, after a session in which `case-guppi` settles a page for code that no page covers. Not seen.
- `estimate-carry-over-writes` — `rule-carry-over` (draft) — `deferred_by` `decision-case-1108` — method: `guppi render --check`; by hand, after a `/carry` of a session whose `frontier.md` holds an open line of the source `stop`. Not seen.
- `estimate-skill-pr-review-takes-a-pull-request-whole` — `rule-skill-pr-review` (draft) — `deferred_by` `decision-case-1108` — method: by hand, after the first pull request from an account other than the owner's is merged into `main` by `/pr-review` after the close of `plugin`. Not seen.

## Flags

- `incomplete`: ledger line 5 (Case 1110, `create` `estimate-clean-branch-copy-passes-its-lint`) carries `incomplete: [criterion]`; it is superseded by Case 1112 and was not applied; the page was written from line 9 with its Criterion.
- No entry is marked `failed`, `near` or `unparsed`. No failed Estimate. No MOC candidate found.
- Lint (`guppi check`): no line, exit 0.
- Stale defer: `rule-work-mode` · put off in 31 sessions (`backlog.md`).
- Handoff observation: the first run of `test_own_lint_passes_over_the_copy`, as Case 1110 set it, saw `guppi lint` over the bare clean version print three lines (`entities/entity-sprint: schema: missing field children`, `rules/rule-guppi-config: path: governs names guppi.toml, which does not exist`, and the expected line on `estimate-plan-mode-names-its-estimates`); Case 1112 settled the fork and the test now passes.
- Handoff observation: `/pre-spec` found the first `method` of `estimate-plan-mode-verified` in Case 1110 at odds with `rule-estimates-schema` (a reading by hand that names no place of evidence); its `case-guppi` fixed it before ratification.
- Handoff note: whether `git add -A` of Case 1109 also takes up a file Claude Code writes outside the vault, such as `.claude/settings.local.json`, was not checked.

## Next session

Cases
- Once the librarian's run writes the new `method` of `estimate-plan-mode-verified`, a Case removes the exception `WAITING_LINT_LINE` and its comment from `test_own_lint_passes_over_the_copy` (handoff, For the next session).
- Whether `git add -A` in the first commit of Case 1109 should leave out the files of Claude Code outside the vault, such as `.claude/settings.local.json`, needs a decision (handoff, For the next session).

Work
- `estimate-clean-branch-copy-passes-its-lint`: run `uv run --project .guppi pytest .guppi/tests/test_ship.py -k own_lint` now that the librarian's run of session 0009 has written the new `method` of `estimate-plan-mode-verified`; its `read` box stands at lines 35 and 215 of `vault/raw/2026-11-30/0009/spec.md`.

Ask the person
- none

## Readings at the close

- `uv run --project .guppi guppi test`: 2103 passed, 6 skipped, 2 deselected, exit 0.
- `uv run --project .guppi guppi check`: no line, exit 0.
- Pages under `vault/wiki/` (`ls *.md`): decisions 744, entities 5, estimates 416, insights 20, lessons 83, rules 90. Pages under `vault/archive/` (`find -name '*.md'`): 3622, after `guppi archive`.

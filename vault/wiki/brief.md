# Brief — 2026-11-30, librarian of session 1355

## Where things stand

- Session 1355 of the sprint `plugin`, 2026-11-30. Cases ratified: 1118 (1118.1, a hook keeps the Glob and Grep searches of `ask-guppi` off the archive; 1118.2 and 1118.3, new Criteria of the two Estimates of `rule-search-leaves-out-decisions`), 1119 (the milestone The clean branch moves to Closed) and 1120 (the line `Backlog: N items` of the Frontier takes the sign 📦) (handoff).
- Code: `.guppi/guppi/grepguard.py` judges a Glob of `ask-guppi` (new functions `glob_reaches`, `can_reach`, `part_matches`, `alternatives`, `judge_glob`, `archive_refused`), refuses a Grep of `ask-guppi` inside the archive, and `guarded_glob` takes a list of exclusions. Tests: `.guppi/tests/test_grepguard.py`, 69 passed. `guppi test` 2143 passed, 6 skipped, 2 deselected; `guppi style` clean (handoff).
- Readings: ledger line 8, `estimate-sprint-plugin-readings-due-taken-before-the-close`, `passed`; the five Retro readings of Cases 1118, 1119 and 1120 (lines 13 to 17), all `passed`. No lesson (handoff, yaml).
- `guppi materialize` printed `written with 17 entries` for `vault/raw/2026-11-30/1355/materialize.yaml` and `extended with 0 entries` for the yamls of 0009 and 1154. The ledger has 17 lines (`wc -l`); the `entries` list holds 15 records, for lines 1 to 12, 14, 15 and 17; lines 13 and 16, the Retro readings of the two new Estimates, are folded into the `create` entries of lines 3 and 7 (`folded: [13]`, `folded: [16]`), so every line is accounted for; `unparsed: []`. 6 records under `decisions` (1118, 1118.1, 1118.2, 1118.3, 1119, 1120).
- Entries by kind: 9 `update`, 2 `create` (both Estimates), 4 `estimate` readings (lines 8, 14, 15 and 17). After `generate`, every entry and every decision record carries `applied` (`grep`, 21 marks). None carries `failed`, `exists`, `incomplete`, `near`, `librarian` or `merged`.
- Index check: no `create` entry other than an Estimate, so no index Grep was run for it.
- Handoff instructions: (1) the ledger holds each decision line of 1118.1, 1118.2 and 1120 once (lines 1 to 5 and 9 to 11), and each page was applied once (`log.md`); (2) `insight-ask-guppi-search-reaches-the-archive` stands `actioned` with `addressed_by` `[[decision-case-1118.1]]`, and its two lessons went to the archive by the cascade; (3) after `render`, `.claude/settings.json` holds `{ "matcher": "Grep|Glob",` (line 45) and `guppi check` printed no line, exit 0; (4) after `guppi sprint`, `vault/wiki/sprint.md` holds one milestone under `## Milestones`, `### [ ] The plugin`, and `## Closed` ends with the line of the clean branch (case 1119).
- `guppi generate` printed 0 pages written or changed for 0009 and 1154, and 20 for 1355. It ticked every task line of Cases 1118, 1119 and 1120 in the 1355 Spec; after `render` no `- [ ]` line stands in that Spec (`grep`, 0). No unticked Spec line held `guppi sprint-close --apply`, so no close ran.
- Pages created (`git status`, `log.md`): decisions 6 (`decision-case-1118`, `decision-case-1118.1`, `decision-case-1118.2`, `decision-case-1118.3`, `decision-case-1119`, `decision-case-1120`); estimates 2 (`estimate-ask-keeps-its-searches-off-the-archive`, `estimate-sprint-plugin-clean-branch-milestone-is-closed`, both `passed`).
- Pages updated (`git status`, `log.md`): rules 4 (`rule-ask`, `rule-hook-registry`, `rule-orchestration`, `rule-skill-hi`); estimates 4 (`estimate-search-leaves-out-decisions-by-the-grep-hook`, `estimate-search-leaves-out-decisions-refuses-ask-guppi`, `estimate-orchestration-marks-the-frontier-by-signs`, each a new Criterion and then `passed`; `estimate-sprint-plugin-readings-due-taken-before-the-close`, `passed`); insights 1 (`insight-ask-guppi-search-reaches-the-archive`, `open → actioned`); entities 1 (`entity-sprint-plugin`).
- `generate` archived 2 lessons by the cascade of the actioned Insight and `guppi cleanup` printed `2 page(s) moved` to `vault/archive/plugin/2026-11-30/1355/lessons/`: `lesson-ask-searches-the-archive-by-a-fragment-of-a-slug`, `lesson-prespec-ask-guppi-glob-reached-the-archive`.
- `guppi render` rewrote `.claude/agents/ask-guppi.md`, `.claude/settings.json`, `.claude/skills/hi/SKILL.md` and `vault/wiki/orchestration.md` (`git status`). `guppi sprint` rewrote `vault/wiki/sprint.md`: the Done-when line of `estimate-sprint-plugin-readings-due-taken-before-the-close` is `[x]`, a new `[x]` line for `estimate-sprint-plugin-clean-branch-milestone-is-closed`, the milestone The clean branch gone and its line under `## Closed`. `guppi backlog` rewrote `vault/wiki/backlog.md`: 12 items, 13 before (the Insight left as `actioned`). `guppi glossary` left its file unchanged. None of generate, cleanup, render, sprint, backlog and glossary printed a line on stderr.
- `guppi archive` printed no line and exit 0: every unit under `vault/raw/` (2026-11-30 0009, 1154, 1355) is of today's date, so none moved and none was named as kept.

Synthesis. Greps: `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 80 lines; `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 21 lines. The yaml holds no `lesson` entry, so no lesson was compared.

## Readings due

12 Estimates: 0 `failed`, 12 `pending` (Grep of `^status: (pending|failed)` over `vault/wiki/estimates/`). No unticked `read` line stands in the 1355 Spec; each line below takes its place from the page's `method`.

- `estimate-sprint-plugin-case-guppi-level-trial-decided` — `entity-sprint-plugin` (draft) — method: by hand, in the session that closes the sprint `plugin`: the output of `guppi agents` over the transcripts of the Criterion and the findings of `ask-guppi`, the numbers and the person's answer.
- `estimate-sprint-plugin-close-steps-run-from-the-line` — `entity-sprint-plugin` (draft) — method: by hand, at the end of Work Mode of the session that closes `entity-sprint-plugin`: its `frontier.md`, ledger, `spec.md` and transcript.
- `estimate-sprint-close-takes-the-readings-in-groups` — `rule-sprint-close` (draft) — method: by hand, after the Work Mode of a session that closed a sprint: the closing Case in its `spec.md` and `ledger.md`. Not seen: no sprint was closed.
- `estimate-skill-merge-main-joins-a-conflicted-page` — `rule-skill-merge-main` (draft) — method: by hand, after the first `/merge-main` whose merge of `main` leaves a conflicted page. Not seen: `git log --merges` printed no commit, and no `merge.md` stands under `vault/raw/`.
- `estimate-orchestration-signs-items-taken-together` — `rule-orchestration` (draft) — method: by hand, after the first batch of items taken up together in Plan Mode in which a summary carries a line Other Case naming a Case of the session. Not seen: the handoff (Debt) says none came; `work.md` and `ledger.md` of 1355 hold no `Other Case` (`grep`).
- `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` — `rule-orchestration` (draft) — `deferred_by` `decision-case-1108` — method: by hand, after an acknowledging reply after `/pre-spec` that waits for the person's word. Not seen.
- `estimate-ask-query-before-a-create` — `rule-ask` (built) — `deferred_by` `decision-case-1108` — method: by hand, after the first build of `case-guppi` whose Case proposes a create without a ref, under the Render of `rule-ask`. Not seen.
- `estimate-case-build-runs-the-vault-query-first` — `rule-case-build` (built) — `deferred_by` `decision-case-1108` — method: by hand, after the first build of `case-guppi` on the Render that holds the sentence on when the vault query runs, whose Case proposes a create without a ref. Not seen.
- `estimate-case-build-keeps-the-old-form-until-the-writer-is-live` — `rule-case-build` (built) — `deferred_by` `decision-case-1108` — method: by hand, after the first Case built under the Render that names a test over a live file. Not seen.
- `estimate-case-build-offers-a-page-for-code-no-page-covers` — `rule-case-build` (built) — `deferred_by` `decision-case-1108` — method: by hand, at the Retro of the session whose Render asks context for why the page was chosen; by hand, after a session in which `case-guppi` settles a page for code that no page covers. Not seen.
- `estimate-carry-over-writes` — `rule-carry-over` (draft) — `deferred_by` `decision-case-1108` — method: `guppi render --check`; by hand, after a `/carry` of a session whose `frontier.md` holds an open line of the source `stop`. Not seen.
- `estimate-skill-pr-review-takes-a-pull-request-whole` — `rule-skill-pr-review` (draft) — `deferred_by` `decision-case-1108` — method: by hand, after the first pull request from an account other than the owner's is merged into `main` by `/pr-review` after the close of `plugin`. Not seen.

## Flags

- Entries marked `incomplete`, `failed`, `near` or `unparsed`: none in the 1355 yaml. The 0009 yaml, which `guppi materialize` named, still holds `incomplete: [criterion]` on its line-5 entry (`estimate-clean-branch-copy-passes-its-lint`, `superseded_by: ['1112']`), from its own run.
- Failed Estimates: none.
- MOC candidates: none.
- Contradictions: none found.
- Stale defer: `vault/wiki/backlog.md` gives `rule-work-mode` "put off in 31 sessions"; the other 11 items are put off in 0 sessions.
- Handoff observation: the Glob guard has had no live trial; the matcher `Grep|Glob` reached `.claude/settings.json` at this run's render, so the first `/pre-spec` after it is its first live run.
- Handoff observation: `grepguard.py` now imports `archive_root` from `cleanup.py`, which imports `generate` and `materialize`; the hook loads those modules on every call.
- Lint: `guppi check` printed no line, exit 0.
- Reads this frame says the job does not need: none.

## Next session

Cases
- C1, the merge of `main` into `plugin` by `/merge-main`, in a session of its own (handoff, For the next session).
- C2, the close of `plugin` by `/sprint-close`, in a session of its own (handoff, For the next session).

Work
- none

Ask the person
- none

## Readings at the close

- `uv run --project .guppi guppi test`: 2143 passed, 6 skipped, 2 deselected.
- `uv run --project .guppi guppi check`: no line, exit 0.
- Pages under `vault/wiki/` (`ls *.md`): decisions 755, entities 5, estimates 420, insights 21, lessons 78, rules 90. Files under `vault/archive/` (`find -name "*.md"`): 3628.

# Brief — 2026-12-01, librarian of session 1137

## Where things stand

- Session 1137 of the sprint `plugin`, 2026-12-01, the closing session of `plugin`. Case ratified: 1126, the closing Case (ratified, then built again on the findings of `/pre-spec` and ratified again) (handoff).
- No code file and no test changed. `guppi test` 2143 passed, 6 skipped, 2 deselected, before the work, after the last task and at Retro; `guppi style` clean. Work Mode ran `guppi agents` over 30 transcripts, counted the findings of `ask-guppi` by a script, and ran the preview of the close, read against the live vault (handoff).
- Readings: ledger lines 2 to 7, all `passed`. Lesson: ledger line 8, `lesson-hi-close-line-admitted-only-at-the-assembly` (handoff, yaml).
- `guppi materialize` printed `written with 8 entries` for `vault/raw/2026-12-01/1137/materialize.yaml` and `extended with 0 entries` for the yaml of 0033. The ledger has 8 lines (`wc -l`); the `entries` list holds 8 records, for lines 1 to 8, so every line is accounted for; `unparsed: []`. After `generate`, every entry and the one record under `decisions` carries `applied` (`grep`); none carries `failed`, `exists`, `incomplete`, `librarian` or `merged`; the lesson entry carries `near` (below, Flags).
- Entries by kind: 1 `update` (decision of case 1126), 6 `estimate` readings, 1 `lesson`.
- Index check: the one `create` entry is the lesson. The Grep `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 80 lines. No index line names the same cause; `lesson-sprint-close-line-stands-beside-open-work` is near (opened, below), so the entry got `near: lesson-sprint-close-line-stands-beside-open-work`.
- Handoff instructions: (1) after `generate`, `estimate-sprint-plugin-case-guppi-level-trial-decided`, `estimate-sprint-plugin-close-steps-run-from-the-line` and `estimate-sprint-close-takes-the-readings-in-groups` stood `status: passed` (`grep`), and then the close line ran. (2) The keep lines and the moves of the preview held at the close: `decision-case-1053.2`, `decision-case-1080` and `decision-case-1108` stand live; `raw/2026-12-01/0033` and the event logs of 2026-10-09 to 2026-11-30 moved (below). (3) The title line of the plan and of `spec.md` names "the refusals of /merge-main"; nothing of this run changes it (Flags).
- `guppi generate` printed 0 pages written or changed for 0033 and 10 for 1137. It ticked the `update` line, the five `read` lines of the readings of lines 3 to 7 and the close line, each in the table and in the task list of the Spec (`git diff`). It left unticked the `stop: read` line of `estimate-sprint-plugin-case-guppi-level-trial-decided`, the `read` line of `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` and the nine other carried `read` lines.
- Pages created (`log.md`): decisions 1 (`decision-case-1126`); lessons 1 (`lesson-hi-close-line-admitted-only-at-the-assembly`, `new`).
- Pages updated (`log.md`): entities 1 (`entity-sprint-plugin`, the History line of case 1126, then `draft → built` by the cascade); estimates 6 (the readings of ledger lines 2 to 7, all `passed`); rules 1 (`rule-sprint-close`, `draft → built` by the cascade).
- The close line `guppi sprint-close --sprint plugin --apply` with ten `--carry` flags exited 0. It printed `plugin: 856 page(s) marked archived; cleanup: 856 page(s) moved`, ten `unread: … carried into the next sprint` lines, and 33 `archive:` lines. `log.md` holds 856 `archived · cleanup` page lines: decisions 762, estimates 27, lessons 46, insights 20, entities 1 (`entity-sprint-plugin`); `entity-sprint` lost its child `entity-sprint-plugin`. The 46 lessons include the two of this sprint's close line: `lesson-hi-close-line-admitted-only-at-the-assembly`, created in this run, and `lesson-sprint-close-line-stands-beside-open-work`; both now stand under `vault/archive/plugin/`.
- The close moved `raw/2026-12-01/0033` to `archive/plugin/2026-12-01/0033/raw` and 32 event logs, `raw/2026-10-09/event_log.md` to `raw/2026-11-30/event_log.md`, to `archive/plugin/<date>/event_log.md`.
- `guppi cleanup` printed `0 page(s) moved`. `guppi render` changed no file (`git status`). `guppi sprint` wrote `vault/wiki/sprint.md`: `## plugin — closed`, "No sprint is open since the close of plugin." `guppi backlog` and `guppi glossary` left their files unchanged (`git status`).
- `guppi archive` printed nothing: it moved no unit and named none as kept; `raw/2026-12-01/1137`, the session of this run, stays.

Synthesis. Greps: `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 80 lines; `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 21 lines.
- `lesson-hi-close-line-admitted-only-at-the-assembly` — none: the nearest, `lesson-sprint-close-line-stands-beside-open-work`, has the close line taken onto the Frontier too early, like any other item; this lesson has it never admitted after the assembly of `/hi`; no Insight pattern names the close line of a sprint.

## Readings due

10 Estimates: 0 `failed`, 10 `pending` (Grep of `^status: (pending|failed)` over `vault/wiki/estimates/`, after the close). All ten were carried into the next sprint by the close line.

- `estimate-skill-merge-main-takes-the-base-from-github` — `rule-skill-merge-main` (draft) — read by the unticked line ``read `estimate-skill-merge-main-takes-the-base-from-github` `` of Case 1126 in `vault/raw/2026-12-01/1137/spec.md`; method: by hand, after the next `/merge-main`. Not seen: the last merge commit is `aab63813` of case 1122 (`git log --merges`).
- `estimate-skill-merge-main-joins-a-conflicted-page` — `rule-skill-merge-main` (draft) — read by the unticked line ``read `estimate-skill-merge-main-joins-a-conflicted-page` `` of Case 1126; method: by hand, after the first `/merge-main` whose merge of `main` leaves a conflicted page. Not seen: no `/merge-main` since `aab63813` (`git log --merges`).
- `estimate-ask-query-before-a-create` — `rule-ask` (built) — read by the unticked line ``read `estimate-ask-query-before-a-create` `` of Case 1126; method: by hand, after the first build of `case-guppi` whose Case proposes a create without a ref. Not seen (handoff, Debt). `deferred_by: decision-case-1108`.
- `estimate-case-build-runs-the-vault-query-first` — `rule-case-build` (built) — read by the unticked line ``read `estimate-case-build-runs-the-vault-query-first` `` of Case 1126; method: by hand, after the first build of `case-guppi` whose Case proposes a create without a ref. Not seen (handoff, Debt). `deferred_by: decision-case-1108`.
- `estimate-case-build-keeps-the-old-form-until-the-writer-is-live` — `rule-case-build` (built) — read by the unticked line ``read `estimate-case-build-keeps-the-old-form-until-the-writer-is-live` `` of Case 1126; method: by hand, after the first Case that names a test over a live file. Not seen (handoff, Debt). `deferred_by: decision-case-1108`.
- `estimate-case-build-offers-a-page-for-code-no-page-covers` — `rule-case-build` (built) — read by the unticked line ``read `estimate-case-build-offers-a-page-for-code-no-page-covers` `` of Case 1126; method: by hand, after a session whose `case-guppi` settles a page for code that no page covers. Not seen (handoff, Debt). `deferred_by: decision-case-1108`.
- `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` — `rule-orchestration` (draft) — read by the unticked line ``read `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` `` of Case 1126; method: by hand, after an acknowledging reply after `/pre-spec` that waits for the person's word. Not seen: none came in session 1137 (handoff, ledger line 7). `deferred_by: decision-case-1108`.
- `estimate-orchestration-signs-items-taken-together` — `rule-orchestration` (draft) — read by the unticked line ``read `estimate-orchestration-signs-items-taken-together` `` of Case 1126; method: by hand, after the first batch of items taken up together whose summary carries a line Other Case. Not seen: in `vault/raw/2026-12-01/1137/` the words "Other Case" stand in `handoff.md`, `spec.md` and `cases/case-1126.md`, each in the method text of this Estimate (`grep`).
- `estimate-carry-over-writes` — `rule-carry-over` (draft) — read by the unticked line ``read `estimate-carry-over-writes` `` of Case 1126; method: `guppi render --check`; by hand, after a `/carry` of a session whose `frontier.md` holds an open line of the source `stop`. Not seen (handoff, Debt). `deferred_by: decision-case-1108`.
- `estimate-skill-pr-review-takes-a-pull-request-whole` — `rule-skill-pr-review` (draft) — read by the unticked line ``read `estimate-skill-pr-review-takes-a-pull-request-whole` `` of Case 1126; method: by hand, after the first pull request from an account other than the owner's is merged into `main` by `/pr-review` after the close of `plugin`. Not seen: the last merge of a pull request is `ab99ab9d`, 2026-11-28 (`git log --merges`). `deferred_by: decision-case-1108`.

## Flags

- `near`: the lesson entry `lesson-hi-close-line-admitted-only-at-the-assembly` carries `near: lesson-sprint-close-line-stands-beside-open-work` (index check).
- stderr of `guppi sprint-close --apply` and of `guppi cleanup`, the same line in both: `cleanup: decisions/decision-case-1053.2: parent decision-case-1053 is archived; the page stays, decide it`.
- `incomplete`, `failed`, `unparsed`: none. Failed Estimates: none. MOC candidates, stale defers, contradictions: none found.
- Lint: `guppi check` printed nothing and exited 0.
- Handoff: the title line of the plan and of `vault/raw/2026-12-01/1137/spec.md` reads "the refusals of /merge-main", written for C1 before its Case was dropped; the session is the close of `plugin`.
- Read beyond the frame: the Grep for the close line over `vault/raw/2026-12-01/1137/spec.md` (`guppi sprint-close` or an unticked box) also printed lines 41 and 73, the `context` and `when` of Case 1126, beyond the unticked lines of `spec.md`; step 2, finding the close line, needed the Grep.

## Next session

Cases
- open the next sprint — no sprint is open since the close of plugin (`## For the next session`: `/sprint-open`, which merges `plugin` into `main`)
- the levels of the dispatch of `case-guppi` stay and are no longer on trial, and the setup Case and the opening Case keep `low` with the full pre-spec audit: a Case writes this into `rule-orchestration`, by the reading of `estimate-sprint-plugin-case-guppi-level-trial-decided` (`## For the next session`)
- `lesson-hi-close-line-admitted-only-at-the-assembly`: whether the close line of a sprint enters the Frontier once every other Cases line of the session closes, in the same session; the lesson now stands under `vault/archive/plugin/2026-12-01/1137/lessons/`, moved by the close (`## For the next session`)
- whether the wrong `note:` of `guppi prespec --check` on a Criterion line that stands is a bug worth a Case (`## For the next session`)
- `decision-case-1053.2` stands live while its parent `decision-case-1053` is archived; cleanup asks to decide it (stderr of `guppi cleanup`)

Work
- the unticked `stop: read` box of `estimate-sprint-plugin-case-guppi-level-trial-decided` in `vault/raw/2026-12-01/1137/spec.md` (lines 18 and 92); its reading, ledger line 2, stands `passed` and the Estimate is archived

Ask the person
- none

## Readings at the close

- `uv run --project .guppi guppi test`: 2143 passed, 6 skipped, 2 deselected.
- `uv run --project .guppi guppi check`: no output, exit 0.
- Pages under `vault/wiki/` (`ls`): decisions 4, entities 4, estimates 396, insights 1, lessons 35, rules 90; 11 files at the top of `vault/wiki/`.

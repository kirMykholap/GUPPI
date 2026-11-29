# Brief — 2026-11-30, librarian of session 1943

## Where things stand

- Session 1943 of the sprint `plugin`, 2026-11-29. Cases ratified: 1106 (one trial in the CLI on `master` gives the readings of `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` and `estimate-sprint-plugin-retro-loads-in-the-cli`), 1107 (the readings due before the close of `plugin` taken where their moment has come), 1108 (short-form defer of seven Estimates) (handoff).
- No code file or test changed. `guppi ship --allow-draft` wrote the copy into `C:/PROJECTS/guppi-copy-1943`, exit 0. `guppi test` 2102 passed, 6 skipped, 2 deselected; `guppi style` clean; `pytest -q .guppi/tests/test_recall.py` 8 passed (handoff).
- Readings, ledger lines 11 to 16, all `passed`: `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main`, `estimate-sprint-plugin-retro-loads-in-the-cli`, `estimate-sprint-plugin-review-check-left-the-sprint`, `estimate-case-build-goes-on-after-a-live-compaction`, `estimate-sprint-plugin-frontierguard-build-read-its-folders-readers`, `estimate-compact-recall-reloads`. Lesson, ledger line 17: `lesson-prespec-ask-guppi-glob-reached-the-archive` (handoff, yaml).
- `guppi materialize` printed `written with 17 entries` for `vault/raw/2026-11-29/1943/materialize.yaml` and `extended with 0 entries` for the yaml of 0238. The ledger has 17 lines (`wc -l`); the `entries` list holds 17 records, lines 1 to 17, so every line is accounted for; `unparsed: []`. 3 records under `decisions` (cases 1106, 1107, 1108).
- Entries by kind: 2 `update`, 1 `create` (an Estimate), 7 `defer`, 6 `estimate`, 1 `lesson`. After `generate`, 20 `applied` marks stand: the 17 entries and the 3 decision records (`grep`). The 7 `defer` entries carry `exists: true`. None carries `failed`, `incomplete`, `near`, `merged` or `librarian`.
- Index check: the one `create` other than an Estimate is the lesson. Grep `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 81 lines; no index line names the same root cause or a near one, so the entry was not changed.
- Handoff instructions: (1) the ledger holds each decision line of Cases 1106 and 1107 once (lines 1 to 3); (2) each of the seven Estimates of Case 1108 now holds `deferred_by: ["[[decision-case-1108]]"]` (Grep), and `backlog.md` lists all seven under `## Deferred`, 14 items in all, 7 before; (3) the two `update` entries of Case 1106 carry only `change`, and both Estimates went `pending → passed` by ledger lines 11 and 12 (`log.md`).
- `guppi generate` printed 0 pages written or changed for 0238 and 22 for 1943. It ticked the `update` and `read` lines of Case 1106 and the `create` line of Case 1107 in the 1943 Spec, and the `read` lines of Cases 1104 and 1105 in the 0238 Spec (`git diff`). No unticked Spec line holds `guppi sprint-close --apply`.
- Pages created (`git status`, `log.md`): decisions 3 (`decision-case-1106`, `decision-case-1107`, `decision-case-1108`); estimates 1 (`estimate-sprint-plugin-readings-due-taken-before-the-close`); lessons 1 (`lesson-prespec-ask-guppi-glob-reached-the-archive`).
- Pages updated (`git status`, `log.md`): estimates 13 (the six read `pending → passed`, two of them also by the `change` of Case 1106; the seven deferred by Case 1108); entities 1 (`entity-sprint-plugin`, the new Estimate added to its `estimates`); rules 3 (`rule-ask`, `rule-case-build`, `rule-compact-recall`, `draft → built` by the cascade).
- `guppi cleanup` printed `0 page(s) moved`. `guppi render` and `guppi glossary` left their files unchanged; `guppi sprint` rewrote `vault/wiki/sprint.md` (five Estimates `pending → passed`, the new Estimate added `pending`) and ticked the `guppi sprint` lines of the 1943 Spec; `guppi backlog` rewrote `vault/wiki/backlog.md` (`git status`, `git diff`). None of cleanup, render, sprint, backlog and glossary printed a line on stderr.
- `guppi archive` moved `raw/2026-11-29/0238` to `archive/plugin/2026-11-29/0238/raw`, no line on stderr; it kept 1943, the session of this run.

Synthesis. Greps: `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 81 lines; `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 19 lines.
- `lesson-prespec-ask-guppi-glob-reached-the-archive` — none: its cause is a glob whose `**` reaches `vault/archive/` over a path that holds it. The nearest index line, `insight-ask-guppi-reads-a-decision-outside-its-frame`, names a Read or Grep of a Decision page made for a reason the frame does not name, not the reach of a glob; the lesson stays `new`.

## Readings due

13 Estimates: 0 `failed`, 13 `pending` (Grep of `^status: (pending|failed)` over `vault/wiki/estimates/`). One unticked `read` line: `vault/raw/2026-11-29/1943/spec.md` lines 37 and 183 (`estimate-sprint-plugin-readings-due-taken-before-the-close`).

- `estimate-sprint-plugin-readings-due-taken-before-the-close` — `entity-sprint-plugin` (draft) — `read` lines 37 and 183 of the 1943 Spec — method: by hand, after the librarian's run of the session that sets this Estimate: its `ledger.md`, its `handoff.md` and `vault/wiki/estimates/`. This run: the ledger holds `estimate` lines 13, 14 and 15 for `estimate-sprint-plugin-review-check-left-the-sprint`, `estimate-case-build-goes-on-after-a-live-compaction` and `estimate-sprint-plugin-frontierguard-build-read-its-folders-readers`, and line 16 for `estimate-compact-recall-reloads`, which names a run of `.guppi/tests/test_recall.py` (8 passed) and the `SessionStart:compact` record after the person's `/compact` in Plan Mode; it holds no `estimate` line for `estimate-orchestration-signs-items-taken-together`, and `## Debt` of the handoff names the batches read (Cases 950 and 954 of session 2345, Case 1029 of 0807, Case 1055 of 0816, Cases 1106 and 1107 of 1943) and why none counts; the seven Estimates of Case 1108 stand `pending` with `deferred_by: ["[[decision-case-1108]]"]`; `estimate-sprint-plugin-case-guppi-level-trial-decided`, `estimate-sprint-plugin-close-steps-run-from-the-line`, `estimate-sprint-close-takes-the-readings-in-groups` and `estimate-skill-merge-main-joins-a-conflicted-page` stand `pending` with no `estimate` line in the ledger; `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` and `estimate-sprint-plugin-retro-loads-in-the-cli` were read by lines 11 and 12; the handoff names no acknowledging reply after `/pre-spec` that waited for the person.
- `estimate-sprint-plugin-case-guppi-level-trial-decided` — `entity-sprint-plugin` (draft) — method: by hand, in the session that closes the sprint `plugin`, the output of `guppi agents` and the findings of `ask-guppi`, the person's answer.
- `estimate-sprint-plugin-close-steps-run-from-the-line` — `entity-sprint-plugin` (draft) — method: by hand, at the end of Work Mode of the session that closes `entity-sprint-plugin`.
- `estimate-sprint-close-takes-the-readings-in-groups` — `rule-sprint-close` (draft) — method: by hand, after the Work Mode of a session that closed a sprint. Not seen.
- `estimate-skill-merge-main-joins-a-conflicted-page` — `rule-skill-merge-main` (draft) — method: by hand, after the first `/merge-main` whose merge of `main` leaves a conflicted page. Not seen.
- `estimate-orchestration-signs-items-taken-together` — `rule-orchestration` (draft) — method: by hand, after the first batch of items taken up together in Plan Mode under the new Render in which a summary carries a line Other Case naming a Case of the session. Not seen: the handoff names no batch that qualifies.
- `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` — `rule-orchestration` (draft) — `deferred_by` `decision-case-1108` — method: by hand, after an acknowledging reply after `/pre-spec` that waits for the person's word. Not seen.
- `estimate-ask-query-before-a-create` — `rule-ask` (built) — `deferred_by` `decision-case-1108` — method: by hand, after the first build of `case-guppi` whose Case proposes a create without a ref, under the Render of `rule-ask`. Not seen.
- `estimate-case-build-runs-the-vault-query-first` — `rule-case-build` (built) — `deferred_by` `decision-case-1108` — method: by hand, after the first build of `case-guppi` on the Render that holds the sentence on when the vault query runs, whose Case proposes a create without a ref. Not seen.
- `estimate-case-build-keeps-the-old-form-until-the-writer-is-live` — `rule-case-build` (built) — `deferred_by` `decision-case-1108` — method: by hand, after the first Case built under the Render that names a test over a live file. Not seen.
- `estimate-case-build-offers-a-page-for-code-no-page-covers` — `rule-case-build` (built) — `deferred_by` `decision-case-1108` — method: by hand, at the Retro of the session whose Render asks context for why the page was chosen; by hand, after a session in which `case-guppi` settles a page for code that no page covers. Not seen.
- `estimate-carry-over-writes` — `rule-carry-over` (draft) — `deferred_by` `decision-case-1108` — method: `guppi render --check`; by hand, after a `/carry` of a session whose `frontier.md` holds an open line of the source `stop`. Not seen.
- `estimate-skill-pr-review-takes-a-pull-request-whole` — `rule-skill-pr-review` (draft) — `deferred_by` `decision-case-1108` — method: by hand, after the first pull request from an account other than the owner's is merged into `main` by `/pr-review` after the close of `plugin`. Not seen.

## Flags

- No entry is marked `incomplete`, `failed`, `near` or `unparsed`. No failed Estimate. No MOC candidate found.
- Lint (`guppi check`): no line, exit 0.
- Stale defer: `rule-work-mode` · put off in 31 sessions (`backlog.md`).
- Contradiction, in the trial project `C:\PROJECTS\guppi-master-1943`: its brief flags a lint finding on a fresh install, `estimates/estimate-plan-mode-names-its-estimates: method: says by hand while estimate-prespec-hook-reports-a-method-that-waits-for-another-session names a test file` (handoff, Observations).
- Handoff observation: in the trial project the branch `master` holds no commit and is no ref; every commit of that session went onto the sprint branch `kirmykholap-hello-world`. Its `guppi check` printed `guppi ship --check skipped: no command ship in this project`.
- Handoff observation: the trial session wrote a lesson of its own, `lesson-case-build-context-states-a-rule-without-its-exception`, in the trial project.
- Handoff observation: `ask-guppi` read the body of Case 1108 under `## Deferred`, which its instruction excluded, as it reported itself.
- Handoff note: the reading of `estimate-case-build-goes-on-after-a-live-compaction` carries a caveat: after its compaction the build of Case 1017 edited its case file twice before it read `note-1017.md` again.
- Read outside the frame: lines 28 to 38 and 172 to 184 of `vault/raw/2026-11-29/1943/spec.md`, ticked lines that this run did not tick among them, read for the context of the unticked `guppi sprint` lines, for `Work` of Next session; the handoff did not ask for it.

## Next session

Cases
- C1, the merge of `main` into `plugin` by `/merge-main`, and C2, the close of `plugin` by `/sprint-close`, each in a session of its own; both were put off as items of the sprint (handoff, For the next session).
- A new project made by `git init -b master` leaves `master` with no commit once its first sprint branch is made; decide whether the setup Case or the opening Case makes a first commit on the main branch before `git switch -c <id>` (handoff, For the next session).
- A fresh install prints a lint finding on `estimate-plan-mode-names-its-estimates`; decide whether the shipped copy fixes that page or the lint rule (handoff, For the next session).
- `estimate-orchestration-signs-items-taken-together`: no batch in the transcripts has qualified so far; at the close it is carried or archived (handoff, For the next session).

Work
- none

Ask the person
- none

## Readings at the close

- `uv run --project .guppi guppi test`: 2102 passed, 6 skipped, 2 deselected, exit 0.
- `uv run --project .guppi guppi check`: no line, exit 0.
- Pages under `vault/wiki/` (`ls *.md`): decisions 741, entities 5, estimates 414, insights 19, lessons 82, rules 90. Pages under `vault/archive/` (`find -name '*.md'`): 3611.

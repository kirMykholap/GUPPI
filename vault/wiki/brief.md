# Brief — 2026-11-29, librarian of session 0238

## Where things stand

- Session 0238 of the sprint `plugin`, 2026-11-29. Cases ratified: 1104 (`estimate-sprint-plugin-retro-loads-in-the-cli` read again after its fix, narrowed at `/pre-spec`), 1105 (`estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` read again on the fixed texts) (handoff).
- No code file or test changed. `guppi test` 2102 passed, 6 skipped, 2 deselected; `guppi style` clean (handoff).
- Readings: L1 `estimate-ratification-case-id-carries-the-sprint` passed; L4 `estimate-guppi-repository-readme-names-the-approach-and-its-sources` passed. Lesson: L5 `lesson-case-build-kept-a-method-whose-event-had-come` (handoff, yaml).
- `guppi materialize` printed `written with 5 entries` for `vault/raw/2026-11-29/0238/materialize.yaml` and `extended with 0 entries` for the yaml of 2135. The ledger has 5 lines (`wc -l`); the `entries` list holds 5 records, lines 1 to 5, so every line is accounted for; `unparsed: []`. 2 records under `decisions` (cases 1104, 1105).
- Entries by kind: 2 `update`, 2 `estimate`, 1 `lesson`. After `generate`, the 5 entries and the 2 decision records carry `applied` (`grep`). None carries `failed`, `exists`, `incomplete`, `near`, `merged` or `librarian`.
- Index check: the one `create` is the lesson. Grep `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 80 lines; no index line names the same root cause or a near one, so the entry was not changed.
- Handoff instructions: (1) both updated Estimates now stand `pending`, each with its new `method` and its Criterion replaced whole; `## Result` keeps the old `failed` Result, `## History` keeps its `status: pending → failed` line and gains the line `updated: the Criterion replaced whole …` with the link of its Decision; `checked` is unchanged, 2026-11-28 on both pages (`git diff`). Neither History nor `log.md` holds a line `status: failed → pending`. (2) After `generate`, `guppi check` printed nothing and exited 0, so no `unread: failed` line stands for either Estimate. (3) The lesson of L5 joined no Insight (Synthesis below).
- `guppi generate` printed 0 pages written or changed for 2135 and 9 for 0238. It ticked the `update` lines of Cases 1104 and 1105 in the 0238 Spec, and the `read` lines of `estimate-ratification-case-id-carries-the-sprint` and `estimate-guppi-repository-readme-names-the-approach-and-its-sources` in the 2135 Spec (`git diff`). No unticked Spec line holds `guppi sprint-close --apply`.
- Pages created (`git status`, `log.md`): decisions 2 (`decision-case-1104`, `decision-case-1105`); lessons 1 (`lesson-case-build-kept-a-method-whose-event-had-come`).
- Pages updated (`git status`, `log.md`): estimates 4 (`estimate-ratification-case-id-carries-the-sprint` and `estimate-guppi-repository-readme-names-the-approach-and-its-sources` `pending → passed`; `estimate-sprint-plugin-retro-loads-in-the-cli` and `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` by their entries); entities 1 (`entity-guppi-repository`, `draft → built` by the cascade); rules 1 (`rule-ratification`, `draft → built` by the cascade).
- `guppi cleanup` printed `0 page(s) moved`. `guppi render`, `guppi backlog` and `guppi glossary` left their files unchanged; `guppi sprint` rewrote `vault/wiki/sprint.md`, its two lines of the Estimates updated here from `failed` to `pending` (`git status`, `git diff`). None of cleanup, render, sprint, backlog and glossary printed a line on stderr.
- `guppi archive` moved `raw/2026-11-28/2135` to `archive/plugin/2026-11-28/2135/raw`, no line on stderr; it kept 0238, the session of this run.

Synthesis. Greps: `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 80 lines; `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 19 lines.
- `lesson-case-build-kept-a-method-whose-event-had-come` — none: no index line of either Grep names a Case that keeps the `method` of a failed Estimate word for word without checking whether its event already came before the fix. The nearest Insights of `case-guppi` name a recommendation not checked against the governing rule, sibling texts not checked against each other, and claims about code or a tool not checked; the lesson stays `new`.

## Readings due

18 Estimates: 0 `failed`, 18 `pending` (Grep of `^status: (pending|failed)` over `vault/wiki/estimates/`). Unticked `read` lines: `vault/raw/2026-11-29/0238/spec.md` lines 21 and 69 (`estimate-sprint-plugin-retro-loads-in-the-cli`), 24 and 122 (`estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main`).

- `estimate-sprint-plugin-retro-loads-in-the-cli` — `entity-sprint-plugin` (draft) — `read` lines 21 and 69 of the 0238 Spec — method: by hand, after the librarian's run of the session that sets this method and a later call of `/retro` by the agent at the end of `/work` in the Claude Code CLI, in this repository or in a project installed from a copy that `guppi ship --allow-draft` wrote after that run; its transcript. This run: this is the librarian's run of session 0238, which set the method; line 4 of `.claude/skills/retro/SKILL.md` holds `allowed-tools` with its three commands; no call of `/retro` has come after this run.
- `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` — `entity-sprint-plugin` (draft) — `read` lines 24 and 122 of the 0238 Spec — method: by hand, after the librarian's run of the session that sets this method, an install from a copy of `guppi ship --allow-draft` in a project made by `git init -b master`, that session taken to its librarian's run. This run: this is the librarian's run of session 0238, which set the method; it ran no `guppi ship` and no install.
- `estimate-sprint-plugin-review-check-left-the-sprint` — `entity-sprint-plugin` (draft) — method: by hand, after the librarian's run of this session, the live `entity-sprint-plugin` and `vault/wiki/estimates/`. This run: the `estimates` of `entity-sprint-plugin` hold 23 links, `estimate-sprint-plugin-pull-requests-reviewed-on-github` not among them (the slug stands once in the page, on its History line of 2026-10-10); the sentence that opens with "Done when" names the close steps, the README, CI and the install, and no pull request from another account; the `## Backlog` line "The check of a pull request from another account: …" stands; no file of that slug under `vault/wiki/estimates/`, and a Glob finds one at `vault/archive/plugin/2026-11-28/1722/estimates/estimate-sprint-plugin-pull-requests-reviewed-on-github.md`, its `status` not read.
- `estimate-sprint-plugin-case-guppi-level-trial-decided` — `entity-sprint-plugin` (draft) — method: by hand, in the session that closes the sprint `plugin`, the output of `guppi agents` and the findings of `ask-guppi`, the person's answer.
- `estimate-sprint-plugin-close-steps-run-from-the-line` — `entity-sprint-plugin` (draft) — method: by hand, at the end of Work Mode of the session that closes `entity-sprint-plugin`.
- `estimate-sprint-plugin-frontierguard-build-read-its-folders-readers` — `entity-sprint-plugin` (draft) — method: by hand, after a `case-guppi` build of the sprint `plugin` whose Case adds a file outside `vault/wiki/`, its agent transcript and case file.
- `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` — `rule-orchestration` (draft) — method: by hand, after an acknowledging reply after `/pre-spec` that waits for the person's word, its transcript. The handoff names Case 1104 built again and ratified again after `/pre-spec`; it names no such reply.
- `estimate-orchestration-signs-items-taken-together` — `rule-orchestration` (draft) — method: by hand, after the first batch of items taken up together in Plan Mode under the Render in which a summary carries a line Other Case naming a Case of the session. Not seen in `git log`, the ledger or the handoff.
- `estimate-ask-query-before-a-create` — `rule-ask` (draft) — method: by hand, after the first build of `case-guppi` whose Case proposes a create without a ref, under the Render of `rule-ask`; its transcript. Not seen: both Cases of this session are an `update`.
- `estimate-case-build-runs-the-vault-query-first` — `rule-case-build` (draft) — method: by hand, after the first build of `case-guppi` on the Render that holds the sentence on when the vault query runs, whose Case proposes a create without a ref; its transcript. Not seen.
- `estimate-case-build-goes-on-after-a-live-compaction` — `rule-case-build` (draft) — method: by hand, after the first compaction of a `case-guppi` in a working session; its transcript, note and event log. Not seen.
- `estimate-case-build-keeps-the-old-form-until-the-writer-is-live` — `rule-case-build` (draft) — method: by hand, after the first Case built under the Render that names a test over a live file which changes a reader in code and the text it reads. Not seen.
- `estimate-case-build-offers-a-page-for-code-no-page-covers` — `rule-case-build` (draft) — method: by hand, at the Retro of the session whose Render asks context for why the page was chosen; by hand, after a session in which `case-guppi` settles a page for code that no page covers. Not seen.
- `estimate-compact-recall-reloads` — `rule-compact-recall` (draft) — method: `pytest .guppi/tests/test_recall.py` on a temp project; by hand, after the first compaction in Plan Mode of a later session with a Cases file beside its plan file. Not seen.
- `estimate-carry-over-writes` — `rule-carry-over` (draft) — method: `guppi render --check`; by hand, after a `/carry` of a session whose `frontier.md` holds an open line of the source `stop`. Not seen.
- `estimate-skill-merge-main-joins-a-conflicted-page` — `rule-skill-merge-main` (draft) — method: by hand, after the first `/merge-main` whose merge of `main` leaves a conflicted page. Not seen.
- `estimate-skill-pr-review-takes-a-pull-request-whole` — `rule-skill-pr-review` (draft) — method: by hand, after the first pull request from an account other than the owner's is merged into `main` by `/pr-review` after the close of `plugin`. Not seen.
- `estimate-sprint-close-takes-the-readings-in-groups` — `rule-sprint-close` (draft) — method: by hand, after the Work Mode of a session that closed a sprint. Not seen.

## Flags

- No entry is marked `incomplete`, `failed`, `near` or `unparsed`. No failed Estimate. No MOC candidate and no contradiction found.
- Lint (`guppi check`): no line, exit 0.
- Stale defer: `rule-work-mode` · put off in 31 sessions (`backlog.md`).
- Handoff note: `case-guppi` of Case 1103 took the authorship of superpowers and the contents of `mattpocock/skills` from WebFetch, unchecked; the person's "ok" on `README.md` stands as the reading of `estimate-guppi-repository-readme-names-the-approach-and-its-sources`, and no one checked those two facts against their sources.
- Hook `shellwrite`: after `guppi archive` moved the 2135 folder, it turned the CRLF line endings of `vault/archive/plugin/2026-11-28/2135/raw/report.md` into LF.

## Next session

Cases
- The merge of `main` into `plugin` by `/merge-main`, then the close of `plugin` by `/sprint-close`, each in a session of its own (handoff, For the next session).
- Before the close: the trial on `master` of `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main`, and a session run in the CLI whose Retro gives the reading of `estimate-sprint-plugin-retro-loads-in-the-cli`; if either does not come before the close, the close archives that Estimate as not passed (handoff, For the next session).

Work
- none

Ask the person
- none

## Readings at the close

- `uv run --project .guppi guppi test`: 2102 passed, 6 skipped, 2 deselected, exit 0.
- `uv run --project .guppi guppi check`: no line, exit 0.
- Pages under `vault/wiki/` (`ls *.md`): decisions 738, entities 5, estimates 413, insights 19, lessons 81, rules 90. Pages under `vault/archive/` (`find -name '*.md'`): 3601.

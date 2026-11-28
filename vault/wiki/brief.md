# Brief — 2026-11-28, librarian of session 1134

## Where things stand

- Session 1134 of the sprint `plugin`, 2026-11-28. Cases ratified: 1092 (a map of the Cases holds no marker line), 1093 (`rule-orchestration` names the working note of `case-guppi`), 1094 (1094.1 the job `test-linux` of `checks.yml`; 1094.2 the Criterion of `estimate-clean-branch-prod-commits-only-a-tested-copy` replaced), 1095 (1095.1 to 1095.6, a new `method` and Criterion for six Estimates of `entity-sprint-plugin`) (handoff).
- Code: `.guppi/guppi/ratified.py` — `case_map` writes no `MAP_OPEN` and no `MAP_CLOSE`; `map_spans`, `map_in`, `ends_map` and `cut_spans` find each map one document at a time; `without_map`, `without_maps` and `rebuild_spec_maps` use them. `.github/workflows/checks.yml` — the job `test-linux` on `ubuntu-latest`. Tests in `.guppi/tests/test_ratified.py` and `.guppi/tests/test_spec.py`. `guppi test` 2082 passed, 6 skipped, 2 deselected; `guppi style` clean (handoff).
- Readings: L1 `estimate-spec-write-shows-the-boxes-in-the-plan-file` passed at `/hi`; at Retro `estimate-spec-write-map-has-no-marker-lines` (folded L15), `estimate-orchestration-names-the-working-note-of-case-guppi` (folded L16) and the six Estimates of Case 1095 (L17 to L22) passed. No lesson (handoff, yaml).
- `guppi materialize` printed `written with 22 entries` for `vault/raw/2026-11-28/1134/materialize.yaml` and `extended with 0 entries` for the yaml of 0041. The ledger has 22 lines (`wc -l`); the `entries` list holds 20 records, lines 1 to 14 and 17 to 22, and lines 15 and 16 are folded into the creates of lines 3 and 5, so every line is accounted for; `unparsed: []`. 12 records under `decisions`.
- Entries by kind: 3 `create` (all estimates), 10 `update`, 7 `estimate`, 0 `lesson`. After `generate`, the yaml holds 32 `applied` marks: the 20 entries and the 12 decision records (`grep`). None carries `failed`, `exists`, `incomplete`, `near`, `librarian` or `merged`.
- Index check: the three `create` entries are Estimates, which have no index, so no Grep of a category was run; no entry merged, none marked `near`.
- Handoff instructions: (1) the `old` texts of the `replace` pairs of `rule-spec-write`, `rule-orchestration` and `rule-github-repository` each stood once on their pages before `generate` (Grep, 1 hit each); after it, each page holds its new sentence once (Grep for `(as set in case 1092|1093|1094).`, 1 hit each), and `guppi render` rewrote `vault/wiki/orchestration.md` (`git status`). (2) Case 1094.2 set `estimate-clean-branch-prod-commits-only-a-tested-copy` `passed → pending` and dropped its line "`.github/workflows/checks.yml` does not change"; the cascade set `rule-clean-branch` `built → draft` (`git diff`, `log.md`), and `guppi sprint` wrote the milestone The clean branch as `### [ ]` with its item line again. (3) The six `update` lines of Case 1095 stand in `log.md` before the six `pending → passed` lines of L17 to L22, in ledger order; each of the six pages ends `passed`.
- `guppi generate` printed 27 pages written or changed for 1134 and 0 for 0041, no line on stderr. It ticked every task line of the four Cases in `vault/raw/2026-11-28/1134/spec.md` but the `read` lines of `estimate-github-repository-checks-run-the-tests-on-linux` (lines 59, 278) and `estimate-clean-branch-prod-commits-only-a-tested-copy` (lines 62, 308); the render lines of 1093 (lines 52, 215) were ticked after `guppi render` (`git diff`, `grep`). No unticked Spec line holds `guppi sprint-close --apply`. The cascade set `rule-clean-branch` `built → draft` and `rule-spec-write` `draft → built` (`log.md`).
- Pages created (`git status`, `log.md`): decisions 12 (`decision-case-1092`, `1093`, `1094`, `1094.1`, `1094.2`, `1095`, `1095.1` to `1095.6`); estimates 3 (`estimate-spec-write-map-has-no-marker-lines`, `estimate-orchestration-names-the-working-note-of-case-guppi`, `estimate-github-repository-checks-run-the-tests-on-linux`).
- Pages updated (`git status`, `log.md`): estimates 8 (`estimate-spec-write-shows-the-boxes-in-the-plan-file`, `estimate-clean-branch-prod-commits-only-a-tested-copy` and the six of Case 1095); rules 4 (`rule-spec-write`, `rule-orchestration`, `rule-github-repository` by their entries; `rule-clean-branch` by the cascade).
- `guppi cleanup` printed `0 page(s) moved`. `guppi render` printed nothing and wrote `vault/wiki/orchestration.md`; `guppi render --check` exit 0, no line. `guppi sprint` rewrote `sprint.md` (seven readings ticked `passed`; The clean branch open with its item; The plugin as one line `— 2 items`); `guppi backlog` and `guppi glossary` left their files unchanged (`git status`). None of cleanup, render, sprint, backlog and glossary printed a line on stderr.

Synthesis. Greps: `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 76 lines; `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 19 lines.
- No `lesson` entry in the yaml; nothing clustered.

## Readings due

21 Estimates: 0 `failed`, 21 `pending` (Grep of `^status: (pending|failed)` over `vault/wiki/estimates/`). Unticked `read` lines: `vault/raw/2026-11-28/1134/spec.md` lines 59 and 278 (`estimate-github-repository-checks-run-the-tests-on-linux`) and 62 and 308 (`estimate-clean-branch-prod-commits-only-a-tested-copy`); no other Spec under `vault/raw/` holds an unticked line (`grep`).

- `estimate-github-repository-checks-run-the-tests-on-linux` — `rule-github-repository` (draft) — `read` lines 59 and 278 of the 1134 Spec — method: by hand, `checks.yml` read against the Criterion; by hand, after a push of a branch other than `prod` to GitHub, `gh run view --log` of the run of `checks.yml` and the required checks of the ruleset on `main`. `git status -sb`: `plugin` is ahead 5 of `origin/plugin`; no push seen since `checks.yml` changed.
- `estimate-clean-branch-prod-commits-only-a-tested-copy` — `rule-clean-branch` (draft) — `read` lines 62 and 308 of the 1134 Spec — method: by hand, `prod.yml` read against the Criterion; by hand, after a run of `prod.yml` on GitHub whose step `guppi ship` exits 0, `gh run view --log` of that run. The handoff says it waits for such a run.
- `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` — `rule-orchestration` (draft) — method: by hand, after an acknowledging reply after `/pre-spec` that waits for the person's word, its transcript.
- `estimate-orchestration-signs-items-taken-together` — `rule-orchestration` (draft) — method: by hand, after the first batch taken up together in Plan Mode in which a summary carries a line Other Case naming a Case of the session.
- `estimate-compact-recall-reloads` — `rule-compact-recall` (draft) — method: `pytest test_recall.py`; by hand, after the first compaction in Plan Mode of a later session with a Cases file beside its plan file.
- `estimate-carry-over-writes` — `rule-carry-over` (draft) — method: `guppi render --check`; by hand, after a `/carry` of a session whose `frontier.md` holds an open line of the source `stop`.
- `estimate-hi-writes-frontier` — `rule-skill-hi` (draft) — method: by hand, after the reply that acknowledges the opening Case of `/sprint-open` in the session after the close of a sprint, the person's answer.
- `estimate-ask-query-before-a-create` — `rule-ask` (draft) — method: by hand, after the first build of `case-guppi` whose Case proposes a create without a ref. The three creates of this yaml each carry a `ref`.
- `estimate-case-build-runs-the-vault-query-first` — `rule-case-build` (draft) — method: by hand, after the first build whose Case proposes a create without a ref.
- `estimate-case-build-goes-on-after-a-live-compaction` — `rule-case-build` (draft) — method: by hand, after the first compaction of a `case-guppi` in a working session. The handoff names none.
- `estimate-case-build-keeps-the-old-form-until-the-writer-is-live` — `rule-case-build` (draft) — method: by hand, after the first Case built under the Render that names a test over a live file and changes a reader in code and the text or the writer it reads.
- `estimate-case-build-offers-a-page-for-code-no-page-covers` — `rule-case-build` (draft) — method: by hand, at the Retro of the session whose Render asks `context` for why the page was chosen; by hand, after a session in which `case-guppi` settles a page for code that no page covers.
- `estimate-skill-merge-main-joins-a-conflicted-page` — `rule-skill-merge-main` (draft) — method: by hand, after the first `/merge-main` whose merge of `main` leaves a conflicted page. `git log --merges` printed no merge commit; the handoff says `/merge-main` built no Case.
- `estimate-skill-pr-review-takes-a-pull-request-whole` — `rule-skill-pr-review` (draft) — method: by hand, after the first pull request from another account merged by `/pr-review` after the close of `plugin`.
- `estimate-sprint-close-takes-the-readings-in-groups` — `rule-sprint-close` (draft) — method: by hand, after the Work Mode of a session that closed a sprint, its closing Case and ledger.
- `estimate-sprint-plugin-case-guppi-level-trial-decided` — `entity-sprint-plugin` (draft) — method: by hand, in the session that closes the sprint `plugin`, the output of `guppi agents` and the findings of `ask-guppi`, the person's answer.
- `estimate-sprint-plugin-close-steps-run-from-the-line` — `entity-sprint-plugin` (draft) — method: by hand, at the end of Work Mode of the session that closes `entity-sprint-plugin`.
- `estimate-sprint-plugin-pull-requests-reviewed-on-github` — `entity-sprint-plugin` (draft) — method: by hand, a pull request from a second account read on GitHub, before the close of the sprint.
- `estimate-sprint-plugin-frontierguard-build-read-its-folders-readers` — `entity-sprint-plugin` (draft) — method: by hand, after a `case-guppi` build of the sprint `plugin` whose Case adds a file outside `vault/wiki/`, its agent transcript and case file.
- `estimate-sprint-plugin-retro-loads-in-the-cli` — `entity-sprint-plugin` (draft) — method: by hand, after a call of `/retro` by the agent at the end of `/work` in the Claude Code CLI, the transcript of that session.
- `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` — `entity-sprint-plugin` (draft) — method: by hand, after the librarian's run of the session that sets this method, an install from a copy of `guppi ship --allow-draft` in a project made by `git init -b master`, taken to its own librarian's run. This run ran no `guppi ship` and no install.

`guppi archive` printed no line on stdout or stderr, exit 0, and moved nothing (3540 files under `vault/archive/` before and after). `raw/2026-11-28/0041` is dated the day of the run, so it is not looked at; `raw/2026-11-28/1134` is the session of the run; `raw/2026-10-14/1907` holds no `ledger.md`, so it is no unit (`.guppi/guppi/archive.py`, `ls`). No `pending` Estimate's `method` names the archive step.

## Flags

- No entry `incomplete`, `failed`, `near` or `unparsed`. No failed Estimate.
- Lint (`guppi check`, exit 0): no line.
- No MOC candidate, no stale defer and no contradiction printed by `guppi check`, `guppi backlog` or this run.
- Cascade: `rule-clean-branch` went `built → draft`, since its Estimate `estimate-clean-branch-prod-commits-only-a-tested-copy` is `pending` again; the milestone The clean branch of `sprint.md` is open again, and The plugin is written as one line `— 2 items` (`git diff`).
- Handoff note: the task of `.guppi/tests/test_spec.py` in Case 1092 asks to "append a plan with no Cases file before a later approval and find its map kept whole"; the test written takes a plan file with no Cases file that holds its Case itself, since a document with a map and no Case loses its map at its own rebuild.
- Handoff note: the `Stop` check of `rule-case-check` refused the showing of 1092 once after its rebuild, as its file differed from the stored text; `case-guppi` wrote the file again with no change of contract.
- Handoff note: `/sprint-close` was not run, since the ledger of this session holds decision lines other than a `defer`; `/merge-main` built no Case, since `git merge-base --is-ancestor` exit 0.
- Handoff observation: whether the full suite passes on Linux is not known until the first run of `test-linux`; `test-linux` blocks no merge.
- Handoff observation: the maps of past `spec.md` files keep the old form until a ticker of the librarian's run rebuilds them; the code reads both forms.

## Next session

Cases
- The close of `plugin` by `/sprint-close`, in a session of its own; the branch already holds `main` of GitHub, so no `/merge-main` session is needed before it unless `main` moves (handoff, For the next session).
- Push `plugin` to GitHub before or at the close, so that the first run of `test-linux` gives the reading of `estimate-github-repository-checks-run-the-tests-on-linux` (handoff, For the next session).

Work
- none

Ask the person
- none

## Readings at the close

- `uv run --project .guppi guppi test`: exit 0, 2082 passed, 6 skipped, 2 deselected.
- `uv run --project .guppi guppi check`: exit 0, no line.
- Live pages (`find vault/wiki/<category> -name "*.md"`): decisions 716, rules 90, entities 5, estimates 408, lessons 76, insights 19; 11 files at the root of `vault/wiki/`. Files under `vault/archive/` (`find -name "*.md"`): 3540 before and after `guppi archive`.

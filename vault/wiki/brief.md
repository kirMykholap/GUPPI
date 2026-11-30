# Brief — 2026-12-01, librarian of session 0033

## Where things stand

- Session 0033 of the sprint `plugin`, 2026-12-01. Cases ratified: 1123; 1124 (1124.1, 1124.2, 1124.3, 1124.4). Both were built again on the findings of `/pre-spec` and ratified again (handoff).
- No code file and no test changed. The one task of Work Mode was the by-hand walk of the new step 3 of `/merge-main` in Bash: `gh api` printed `ab99ab9d424c23400de8090faacd70f6e6d79b73` as `main`; of 100 listed commits all 100 are held by HEAD; `git merge-base --independent` printed one base, `ab99ab9d424c23400de8090faacd70f6e6d79b73`. `guppi test` 2143 passed, 6 skipped, 2 deselected, before and after the work; `guppi style` clean (handoff).
- Readings: ledger lines 11, 12 and 13, `estimate-hi-writes-frontier`, `estimate-skill-sprint-close-leads-the-closing-session` and `estimate-skill-sprint-open-merges-the-closed-sprint-branch`, all `passed`. Lesson: ledger line 14, `lesson-sprint-close-line-stands-beside-open-work`, `addressed_by: decision-case-1124.1` (handoff, yaml).
- `guppi materialize` printed `written with 14 entries` for `vault/raw/2026-12-01/0033/materialize.yaml` and `extended with 0 entries` for the yaml of 2346. The ledger has 14 lines (`wc -l`); the `entries` list holds 14 records, for lines 1 to 14, so every line is accounted for; `unparsed: []`. After `generate`, every entry and every record under `decisions` carries `applied` (`grep`); none carries `failed`, `exists`, `incomplete`, `near`, `librarian` or `merged`.
- Entries by kind: 9 `update`, 1 `create` (an Estimate), 3 `estimate` readings, 1 `lesson`.
- Index check: the one `create` entry is an Estimate, which has no index, so no Grep of a category ran for it.
- Handoff instructions: (1) both updates of `rule-skill-merge-main`, by 1123 and 1124.4, were applied (`log.md`); after `render`, `.claude/skills/merge-main/SKILL.md` holds step 3 of 1123 — `per_page=100`, `git merge-base --independent`, the stop "When the compare names 300 files" and the sentence "Run each command of this skill in the Bash tool" — and the wording "commit of `main` on GitHub into the branch" of 1124.4, each found once by `grep -cF`. (2) `.claude/skills/sprint-close/SKILL.md` holds "Run each command of this skill in the Bash tool" once and "start `/merge-main` in this session" once (`grep -cF`). (3) After `guppi sprint`, the milestone `### [ ] The plugin` of `vault/wiki/sprint.md` holds one line, ``- [ ] the close of `plugin` — `/sprint-close`, a session of its own``; `guppi sprint` left the file unchanged (`git status`).
- `guppi generate` printed 0 pages written or changed for 2346 and 16 for 0033. It ticked every task line of the Spec of 0033 but the two `read` lines of `estimate-skill-merge-main-takes-the-base-from-github` and the two of `estimate-skill-merge-main-joins-a-conflicted-page` (`git diff`). No unticked Spec line held `guppi sprint-close --apply`, so no close ran.
- Pages created (`git status`, `log.md`): decisions 6 (`decision-case-1123`, `decision-case-1124`, `decision-case-1124.1`, `decision-case-1124.2`, `decision-case-1124.3`, `decision-case-1124.4`); estimates 1 (`estimate-skill-merge-main-takes-the-base-from-github`, `pending`); lessons 1 (`lesson-sprint-close-line-stands-beside-open-work`, `new`).
- Pages updated (`git status`, `log.md`): rules 4 (`rule-skill-merge-main`, by two entries; `rule-skill-hi`; `rule-skill-sprint-close`; `rule-skill-sprint-open`); estimates 4 (`estimate-hi-writes-frontier`, `estimate-skill-sprint-close-leads-the-closing-session`, `estimate-skill-sprint-open-merges-the-closed-sprint-branch`, each with a new Criterion and then `passed`; `estimate-skill-merge-main-joins-a-conflicted-page`, a new Criterion, `pending`).
- `guppi cleanup` printed `0 page(s) moved`. `guppi render` rewrote `.claude/skills/hi/SKILL.md`, `.claude/skills/merge-main/SKILL.md`, `.claude/skills/sprint-close/SKILL.md` and `.claude/skills/sprint-open/SKILL.md` (`git status`). `guppi sprint`, `guppi backlog` and `guppi glossary` left their files unchanged (`git status`); `vault/wiki/backlog.md` holds 12 items. None of generate, cleanup, render, sprint, backlog and glossary printed a line on stderr.
- `guppi archive` moved 1 unit: `raw/2026-11-30/2346` to `archive/plugin/2026-11-30/2346/raw`. It named no unit as kept; `raw/2026-12-01/0033`, the session of this run, stays.

Synthesis. Greps: `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 79 lines; `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 20 lines.
- `lesson-sprint-close-line-stands-beside-open-work` — none: no index line of either Grep names a close line or a merge line of a sprint taken onto the Frontier before the last work of the sprint.

## Readings due

13 Estimates: 0 `failed`, 13 `pending` (Grep of `^status: (pending|failed)` over `vault/wiki/estimates/`).

- `estimate-sprint-plugin-case-guppi-level-trial-decided` — `entity-sprint-plugin` (draft) — method: by hand, in the session that closes the sprint `plugin`: the output of `guppi agents` over the transcripts of the Criterion and the findings of `ask-guppi`, the numbers and the person's answer.
- `estimate-sprint-plugin-close-steps-run-from-the-line` — `entity-sprint-plugin` (draft) — method: by hand, at the end of Work Mode of the session that closes `entity-sprint-plugin`: its `frontier.md`, ledger, `spec.md` and transcript.
- `estimate-sprint-close-takes-the-readings-in-groups` — `rule-sprint-close` (draft) — method: by hand, after the Work Mode of a session that closed a sprint: the closing Case in its `spec.md` and `ledger.md`. Not seen: no sprint was closed.
- `estimate-skill-merge-main-takes-the-base-from-github` — `rule-skill-merge-main` (draft) — read by the unticked line ``read `estimate-skill-merge-main-takes-the-base-from-github` `` of Case 1123 in `vault/raw/2026-12-01/0033/spec.md`; method: by hand, after the next `/merge-main`. Not seen: the last merge commit is `aab63813` of case 1122 (`git log --merges`), before the rule changed.
- `estimate-skill-merge-main-joins-a-conflicted-page` — `rule-skill-merge-main` (draft) — read by the unticked line ``read `estimate-skill-merge-main-joins-a-conflicted-page` `` of Case 1124.4 in `vault/raw/2026-12-01/0033/spec.md`; method: by hand, after the first `/merge-main` whose merge of `main` leaves a conflicted page. Not seen: the one `/merge-main` so far, merge commit `aab63813` (`git log --merges`), changed no file.
- `estimate-orchestration-signs-items-taken-together` — `rule-orchestration` (draft) — method: by hand, after the first batch of items taken up together in Plan Mode in which a summary carries a line Other Case naming a Case of the session. Not seen: the files of `vault/raw/2026-12-01/0033/` hold no `Other Case` (`grep`, none).
- `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` — `rule-orchestration` (draft) — `deferred_by` `decision-case-1108` — method: by hand, after an acknowledging reply after `/pre-spec` that waits for the person's word, read in the transcript of its session. The handoff names a `/pre-spec` run in this session; its transcript was not read.
- `estimate-ask-query-before-a-create` — `rule-ask` (built) — `deferred_by` `decision-case-1108` — method: by hand, after the first build of `case-guppi` whose Case proposes a create without a ref, under the Render of `rule-ask`. Not seen: the one `create` of this session carries a ref (yaml).
- `estimate-case-build-runs-the-vault-query-first` — `rule-case-build` (built) — `deferred_by` `decision-case-1108` — method: by hand, after the first build of `case-guppi` on the Render that holds the sentence on when the vault query runs, whose Case proposes a create without a ref. Not seen: the one `create` of this session carries a ref (yaml).
- `estimate-case-build-keeps-the-old-form-until-the-writer-is-live` — `rule-case-build` (built) — `deferred_by` `decision-case-1108` — method: by hand, after the first Case built under the Render that names a test over a live file. Not seen: no code file and no test changed this session (handoff).
- `estimate-case-build-offers-a-page-for-code-no-page-covers` — `rule-case-build` (built) — `deferred_by` `decision-case-1108` — method: by hand, at the Retro of the session whose Render asks context for why the page was chosen; by hand, after a session in which `case-guppi` settles a page for code that no page covers. Not seen.
- `estimate-carry-over-writes` — `rule-carry-over` (draft) — `deferred_by` `decision-case-1108` — method: `guppi render --check`; by hand, after a `/carry` of a session whose `frontier.md` holds an open line of the source `stop`. Not seen: the session folder holds no `carry.md`.
- `estimate-skill-pr-review-takes-a-pull-request-whole` — `rule-skill-pr-review` (draft) — `deferred_by` `decision-case-1108` — method: by hand, after the first pull request from an account other than the owner's is merged into `main` by `/pr-review` after the close of `plugin`. Not seen: `plugin` is not closed.

## Flags

- Entries marked `incomplete`, `failed`, `near` or `unparsed`: none in the 0033 yaml.
- Failed Estimates: none.
- MOC candidates: none.
- Contradictions: none found by this run. The handoff names one open question on `rule-skill-merge-main` and the Criterion of `estimate-skill-merge-main-joins-a-conflicted-page`; it stands in its line of Next session.
- Stale defer: `vault/wiki/backlog.md` gives `rule-work-mode` "put off in 31 sessions"; the other 11 items are put off in 0 sessions.
- Handoff note: after the pre-spec rebuild, `guppi prespec --check` printed a `note:` that 1124.4 no longer carries the Criterion line of `estimate-skill-merge-main-joins-a-conflicted-page` that starts "When the branch is `main`, when the first heading of `vault/wiki/sprint.md` mark…"; `ask-guppi` had judged the dropped lines carried before that rebuild and was not asked again. The Criterion this run wrote onto the page holds a line that starts so, its second `－` line (yaml, line 10; `grep -cF` on the page: 1).
- Handoff observation: the walk of step 3 listed 100 commits and all were held; a `main` more than 100 commits past the last held one would stop the step with no kept commit.
- Handoff observation: the frontier line of the sprint close (C1) was put off `· sprint · defer`, since `/sprint-close` refuses a session that ratified another Case.
- Lint: `guppi check` printed no line, exit 0.
- Reads this frame says the job does not need: none.

## Next session

Cases
- The close of `plugin` by `/sprint-close`, in a session of its own; under 1124.2 its step 1 checks the branch against `main` on GitHub; the branch holds `ab99ab9d` today, so no merge is due unless `main` moves (handoff, For the next session).
- Whether `rule-skill-merge-main` still promises the refusals of `/merge-main` (on the main branch, on a closed sprint) that the replaced Criterion of `estimate-skill-merge-main-joins-a-conflicted-page` no longer carries; if so, a Case puts that line back (handoff, For the next session).

Work
- none

Ask the person
- none

## Readings at the close

- `uv run --project .guppi guppi test`: 2143 passed, 6 skipped, 2 deselected.
- `uv run --project .guppi guppi check`: no line, exit 0.
- Entries under `vault/wiki/` folders (`ls | wc -l`): decisions 766, entities 6, estimates 424, insights 22, lessons 81, rules 91. Files under `vault/archive/` (`find -name "*.md"`): 3681.

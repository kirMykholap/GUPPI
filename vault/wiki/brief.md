# Brief — 2026-11-30, librarian of session 2346

## Where things stand

- Session 2346 of the sprint `plugin`, 2026-11-30. Cases ratified: 1122 (1122.1, 1122.2, 1122.3), the merge of `main` at `ab99ab9d424c23400de8090faacd70f6e6d79b73` into `plugin`; Case 1121, ratified first, is superseded by 1122 whole (handoff).
- No code file and no test changed. Work Mode ran `git fetch origin` and `git merge --no-ff --no-commit ab99ab9d424c23400de8090faacd70f6e6d79b73`; `git diff --cached --name-only` printed nothing, and the merge was committed with the message that names case 1122. `guppi test` 2143 passed, 6 skipped, 2 deselected; `guppi style` clean (handoff).
- Readings: ledger lines 7 and 8, `estimate-sprint-plugin-branch-holds-the-merge-of-main` and `estimate-sprint-plugin-merge-line-is-closed`, both `passed`. Lesson: ledger line 9, `lesson-merge-main-base-from-stale-origin-main` (handoff, yaml).
- `guppi materialize` printed `written with 9 entries` for `vault/raw/2026-11-30/2346/materialize.yaml` and `extended with 0 entries` for the yamls of 0009, 1154 and 1355. The ledger has 9 lines (`wc -l`); the `entries` list holds 7 records, for lines 1 to 6 and 9; lines 7 and 8, the readings of the two new Estimates, are folded into the `create` entries of lines 2 and 4 (`folded: [7]`, `folded: [8]`), so every line is accounted for; `unparsed: []`. 5 records under `decisions` (1121, 1122.1, 1122.2, 1122.3, 1122).
- Entries by kind: 3 `update`, 2 `create` (both Estimates), 1 `lesson`, and the `update` of line 1 (case 1121), which carries `superseded_by: ['1122.1', '1122.2']`. After `generate`, 11 records carry `applied` (`grep`): the 6 entries of lines 2 to 6 and 9 and the 5 decision records; the entry of line 1 carries no `applied`, as the supersede retires it. None carries `failed`, `exists`, `incomplete`, `near`, `librarian` or `merged`.
- Index check: one `create` entry other than an Estimate, the lesson of line 9. Grep `^(root_cause|deferred_by):` over `vault/wiki/lessons/`: 77 lines. No index line names the same cause or a close one, so the entry stands as it was.
- Handoff instructions: (1) `decision-case-1121` was created, marked superseded by `decision-case-1122.1` and `decision-case-1122.2`, and moved to the archive by `cleanup`; `entity-sprint-plugin` took one `updated` line, that of 1122.2 (`log.md`). (2) After `guppi sprint`, `vault/wiki/sprint.md` holds one line under `### [ ] The plugin`, ``- [ ] the close of `plugin` — `/sprint-close`, a session of its own``, and `## Closed` ends with the line of the merge of `main` that names `ab99ab9d424c23400de8090faacd70f6e6d79b73` (`git diff`). (3) After `render`, step 4 of `.claude/skills/merge-main/SKILL.md` holds the item on the two one-off Estimates with `once: true` and the item ``with no file that both sides changed, the `update` of the sprint page and these two Estimates are its decision lines`` (`git diff`). (4) The Criterion of `estimate-skill-merge-main-joins-a-conflicted-page` is replaced whole; its `status` stands `pending`, as it stood before the run (`git diff` shows no change of the line).
- `guppi generate` printed 0 pages written or changed for 0009, 1154 and 1355, and 11 for 2346. It ticked every task line of Cases 1122.1, 1122.2 and 1122.3 in the 2346 Spec but the two `read estimate-skill-merge-main-joins-a-conflicted-page` lines (`git diff`). No unticked Spec line held `guppi sprint-close --apply`, so no close ran.
- Pages created (`git status`, `log.md`): decisions 5 (`decision-case-1121`, archived by `cleanup` in the same run; `decision-case-1122`, `decision-case-1122.1`, `decision-case-1122.2`, `decision-case-1122.3`); estimates 2 (`estimate-sprint-plugin-branch-holds-the-merge-of-main`, `estimate-sprint-plugin-merge-line-is-closed`, both `passed`); lessons 1 (`lesson-merge-main-base-from-stale-origin-main`, `new`).
- Pages updated (`git status`, `log.md`): entities 1 (`entity-sprint-plugin`: the merge line leaves the milestone The plugin for `## Closed`, two Estimates added); rules 1 (`rule-skill-merge-main`); estimates 1 (`estimate-skill-merge-main-joins-a-conflicted-page`, a new Criterion).
- `guppi cleanup` printed `1 page(s) moved`: `decision-case-1121` to `vault/archive/plugin/2026-12-01/2346/decisions/`. `guppi render` rewrote `.claude/skills/merge-main/SKILL.md` (`git status`). `guppi sprint` rewrote `vault/wiki/sprint.md`: two new `[x]` lines for the two new Estimates, the merge line gone from The plugin and added under `## Closed`. `guppi backlog` and `guppi glossary` left their files unchanged (`git diff --stat` printed nothing); `vault/wiki/backlog.md` holds 12 items. None of generate, cleanup, render, sprint, backlog and glossary printed a line on stderr.
- `guppi archive` moved 3 units: `raw/2026-11-30/0009`, `raw/2026-11-30/1154` and `raw/2026-11-30/1355`, each to `archive/plugin/2026-11-30/<HHMM>/raw`. It named no unit as kept; `raw/2026-11-30/2346`, the session of this run, stays.

Synthesis. Greps: `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 77 lines; `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 21 lines.
- `lesson-merge-main-base-from-stale-origin-main` — none: no index line of either Grep names a merge base taken from a stale remote-tracking ref of `main`.

## Readings due

12 Estimates: 0 `failed`, 12 `pending` (Grep of `^status: (pending|failed)` over `vault/wiki/estimates/`). One unticked `read` line stands in the 2346 Spec, for `estimate-skill-merge-main-joins-a-conflicted-page`; each other line takes its place from the page's `method`.

- `estimate-sprint-plugin-case-guppi-level-trial-decided` — `entity-sprint-plugin` (draft) — method: by hand, in the session that closes the sprint `plugin`: the output of `guppi agents` over the transcripts of the Criterion and the findings of `ask-guppi`, the numbers and the person's answer.
- `estimate-sprint-plugin-close-steps-run-from-the-line` — `entity-sprint-plugin` (draft) — method: by hand, at the end of Work Mode of the session that closes `entity-sprint-plugin`: its `frontier.md`, ledger, `spec.md` and transcript.
- `estimate-sprint-close-takes-the-readings-in-groups` — `rule-sprint-close` (draft) — method: by hand, after the Work Mode of a session that closed a sprint: the closing Case in its `spec.md` and `ledger.md`. Not seen: no sprint was closed.
- `estimate-skill-merge-main-joins-a-conflicted-page` — `rule-skill-merge-main` (draft) — read by the unticked line ``read `estimate-skill-merge-main-joins-a-conflicted-page` `` of Case 1122.3 in `vault/raw/2026-11-30/2346/spec.md`; method: by hand, after the first `/merge-main` whose merge of `main` leaves a conflicted page. Not seen: the one `/merge-main` so far, merge commit `aab63813` (`git log --merges`), staged no file (handoff).
- `estimate-orchestration-signs-items-taken-together` — `rule-orchestration` (draft) — method: by hand, after the first batch of items taken up together in Plan Mode in which a summary carries a line Other Case naming a Case of the session. Not seen: the files of `vault/raw/2026-11-30/2346/` hold no `Other Case` (`grep`, 0).
- `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` — `rule-orchestration` (draft) — `deferred_by` `decision-case-1108` — method: by hand, after an acknowledging reply after `/pre-spec` that waits for the person's word, read in the transcript of its session. The handoff names a `/pre-spec` run in this session; its transcript was not read.
- `estimate-ask-query-before-a-create` — `rule-ask` (built) — `deferred_by` `decision-case-1108` — method: by hand, after the first build of `case-guppi` whose Case proposes a create without a ref, under the Render of `rule-ask`. Not seen: each `create` of this session carries a ref (yaml).
- `estimate-case-build-runs-the-vault-query-first` — `rule-case-build` (built) — `deferred_by` `decision-case-1108` — method: by hand, after the first build of `case-guppi` on the Render that holds the sentence on when the vault query runs, whose Case proposes a create without a ref. Not seen: each `create` of this session carries a ref (yaml).
- `estimate-case-build-keeps-the-old-form-until-the-writer-is-live` — `rule-case-build` (built) — `deferred_by` `decision-case-1108` — method: by hand, after the first Case built under the Render that names a test over a live file. Not seen.
- `estimate-case-build-offers-a-page-for-code-no-page-covers` — `rule-case-build` (built) — `deferred_by` `decision-case-1108` — method: by hand, at the Retro of the session whose Render asks context for why the page was chosen; by hand, after a session in which `case-guppi` settles a page for code that no page covers. Not seen.
- `estimate-carry-over-writes` — `rule-carry-over` (draft) — `deferred_by` `decision-case-1108` — method: `guppi render --check`; by hand, after a `/carry` of a session whose `frontier.md` holds an open line of the source `stop`. Not seen.
- `estimate-skill-pr-review-takes-a-pull-request-whole` — `rule-skill-pr-review` (draft) — `deferred_by` `decision-case-1108` — method: by hand, after the first pull request from an account other than the owner's is merged into `main` by `/pr-review` after the close of `plugin`. Not seen: `plugin` is not closed.

## Flags

- Entries marked `incomplete`, `failed`, `near` or `unparsed`: none in the 2346 yaml.
- Failed Estimates: none.
- MOC candidates: none.
- Contradictions: none found.
- Stale defer: `vault/wiki/backlog.md` gives `rule-work-mode` "put off in 31 sessions"; the other 11 items are put off in 0 sessions.
- Handoff observation: step 3 of `/merge-main` took its base from the stale local `origin/main` (`a8ec5d49`) and listed 300 files on both sides (the API cap); `merge.md` records the true base from the parents of the commit of `main`. The lesson `lesson-merge-main-base-from-stale-origin-main` records it.
- Handoff observation: in PowerShell, `gh api repos/{owner}/{repo}/...` fails, as the braces are parsed as a script block; the commands of `/merge-main` ran in Bash.
- Handoff observation: `guppi prespec --check` printed three `note:` lines on the final plan: two old lines of the Criterion of `estimate-skill-merge-main-joins-a-conflicted-page` not carried, which 1122.3 left out on purpose, and a `then` line of 1122.3 that shares most words with 1122.1.
- A hook (`frontierguard`) refused a Bash command of this run that named `frontier.md`; the file was read by Read instead.
- Lint: `guppi check` printed no line, exit 0.
- Reads this frame says the job does not need: none.

## Next session

Cases
- The close of `plugin` by `/sprint-close`, in a session of its own (handoff, For the next session).
- The fix of the cause of `lesson-merge-main-base-from-stale-origin-main`: step 3 of `rule-skill-merge-main` could take `<base>` from the parents of the commit of `main` on GitHub instead of the local `origin/main` (handoff, For the next session).

Work
- Ledger line 1 (case 1121) was not applied: its entry carries `superseded_by: ['1122.1', '1122.2']` (yaml).

Ask the person
- none

## Readings at the close

- `uv run --project .guppi guppi test`: 2143 passed, 6 skipped, 2 deselected.
- `uv run --project .guppi guppi check`: no line, exit 0.
- Pages under `vault/wiki/` (`ls *.md`): decisions 759, entities 5, estimates 422, insights 21, lessons 79, rules 90. Files under `vault/archive/` (`find -name "*.md"`): 3671.

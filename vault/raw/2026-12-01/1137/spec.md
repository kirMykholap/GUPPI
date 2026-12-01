<!-- approved 12:02:07 · session eba2e3b0 -->

# Session 1137 — the refusals of /merge-main

**Map of the Cases** — cut from the Cases below, which follow whole; each box copies the box of its task line below and is no task of its own.

| Case | Name | ⛔ open stops | 🔍 open checks |
|---|---|---|---|
| 1126 | The sprint plugin closes | 1 | 15 |

```mermaid
flowchart TD
    c1126["⛔ 🧩 1126 — The sprint plugin closes"]
```

- 🧩 **1126 — The sprint plugin closes** · `vault/raw/2026-12-01/1137/cases/case-1126.md`
  - [ ] update `entity-sprint-plugin` — the close of the sprint, case 1126: its readings taken in the closing session, the close line run by the librarian
  - [ ] ⛔ stop: read `estimate-sprint-plugin-case-guppi-level-trial-decided` — in Work Mode: run `guppi agents` over the transcripts of its Criterion, read the findings of `ask-guppi` in them, and ask the person whether the levels stay, go or stay on trial
  - [ ] 🔍 read `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` — in Work Mode, when an acknowledging reply after `/pre-spec` that waits for the person's word stands in the transcript of this session; otherwise carried
  - [x] by hand: in Work Mode, after the readings above, run the preview `uv run --project .guppi guppi sprint-close --sprint plugin` with the same `--carry` flags as the close line and without `--apply`, and read its output: the lines "not settled" name exactly `estimate-sprint-plugin-case-guppi-level-trial-decided`, `estimate-sprint-plugin-close-steps-run-from-the-line` and `estimate-sprint-close-takes-the-readings-in-groups`, and no other refusal line stands. Any other refusal line stops Work Mode for the person's word.
  - [ ] 🔍 read `estimate-sprint-close-archives-the-decisions` — in Work Mode, from the output of the preview
  - [ ] 🔍 read `estimate-sprint-close-archives-done-insights-and-lone-lessons` — in Work Mode, from the output of the preview
  - [ ] 🔍 read `estimate-sprint-close-archives-the-sprint-page-and-keeps-the-rest` — in Work Mode, from the output of the preview
  - [x] by hand: in Work Mode, a reading that reads `failed`, or `passed` for an Estimate the close line carries, stops Work Mode for the person's word; a new Case in Work Mode replaces this Case and fixes the close line
  - [ ] 🔍 read `estimate-sprint-plugin-close-steps-run-from-the-line` — the last task of Work Mode
  - [ ] 🔍 read `estimate-sprint-close-takes-the-readings-in-groups` — at Retro of this session
  - [ ] 🔍 read `estimate-skill-merge-main-takes-the-base-from-github` — after the next `/merge-main`, carried
  - [ ] 🔍 read `estimate-skill-merge-main-joins-a-conflicted-page` — after the first `/merge-main` that leaves a conflicted page, carried
  - [ ] 🔍 read `estimate-ask-query-before-a-create` — after a build of `case-guppi` that proposes a create without a ref, carried
  - [ ] 🔍 read `estimate-case-build-runs-the-vault-query-first` — after a build of `case-guppi` that proposes a create without a ref, carried
  - [ ] 🔍 read `estimate-case-build-keeps-the-old-form-until-the-writer-is-live` — after the first Case that names a test over a live file, carried
  - [ ] 🔍 read `estimate-case-build-offers-a-page-for-code-no-page-covers` — after a session where `case-guppi` settles a page for code no page covers, carried
  - [ ] 🔍 read `estimate-orchestration-signs-items-taken-together` — after the first batch of items taken up together whose summary carries an Other Case line, carried
  - [ ] 🔍 read `estimate-carry-over-writes` — after a `/carry` of a session whose `frontier.md` holds an open `stop` line, carried
  - [ ] 🔍 read `estimate-skill-pr-review-takes-a-pull-request-whole` — after a pull request from another account merged by `/pr-review`, carried
  - [ ] `uv run --project .guppi guppi sprint-close --sprint plugin --apply --carry estimate-skill-merge-main-takes-the-base-from-github --carry estimate-skill-merge-main-joins-a-conflicted-page --carry estimate-ask-query-before-a-create --carry estimate-case-build-runs-the-vault-query-first --carry estimate-case-build-keeps-the-old-form-until-the-writer-is-live --carry estimate-case-build-offers-a-page-for-code-no-page-covers --carry estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec --carry estimate-orchestration-signs-items-taken-together --carry estimate-carry-over-writes --carry estimate-skill-pr-review-takes-a-pull-request-whole`

## Case 1126 — The sprint plugin closes

> **context:**
> A sprint closes in three steps. Work Mode of the closing session takes each reading whose moment has come, the reading whose moment is the end of Work Mode as its last task. Retro takes the reading whose moment is after Work Mode. Then the librarian runs the close line `uv run --project .guppi guppi sprint-close --sprint plugin --apply` after `guppi generate`, as `rule-skill-sprint-close` sets it. The close moves to `vault/archive/` the sprint page, each Estimate it lists, each Decision page of `plugin` that no page staying live names in `deferred_by` or `addressed_by` (`kept_decisions` of `.guppi/guppi/generate.py`; the carried Estimates name `decision-case-1108`, so it stays), its `actioned` Insights and its `error` lessons that stand `new` and that no `open` Insight lists, then the finished sessions of `vault/raw/` and the old event logs. I read `Close` of `.guppi/guppi/sprint_close.py` (its `__init__`, `judge_estimates`, `settled`, `judge_insights_and_lessons`, `judge_decisions` and `estimate_lines`). With `--apply` it refuses while a live Estimate that stands `pending` or `failed` is not named by `--carry` or `--archive-unread`. It refuses `--carry` on an Estimate of the sprint page, and it refuses a named slug that does not stand `pending` or `failed`. A Grep of `^status: (pending|failed)` over `vault/wiki/estimates/` printed 13 files, none `failed`. They fall into seven groups by the moment their `method` names. Group 1 holds the two pending Estimates of `entity-sprint-plugin`, read in this session: `estimate-sprint-plugin-case-guppi-level-trial-decided`, read in Work Mode with the person's answer, and `estimate-sprint-plugin-close-steps-run-from-the-line`, read as the last task of Work Mode, after the preview, since its Criterion reads the transcript up to the end of Work Mode. Group 2 is `estimate-sprint-close-takes-the-readings-in-groups`, read at Retro of this session. The readings of groups 1 and 2 land on the pages at `guppi generate`, before the close line runs, so the close line does not name them. Group 3 holds the two Estimates of `/merge-main`. Group 4 holds the four Estimates of a later build of `case-guppi`. Group 5 holds the two Estimates of a later reply of the main agent. Group 6 is `estimate-carry-over-writes`, after a later `/carry`. Group 7 is `estimate-skill-pr-review-takes-a-pull-request-whole`, after a pull request from another account. The person chose to carry groups 3 to 7 by `--carry`. The branch holds `main`, since step 1 of the skill exited 0, and the opening Case of the next sprint holds the merge of `plugin` into `main`, so this Case holds no merge line (case 775.2). A reading written in Work Mode reaches its page only at `guppi generate`, so the preview of the close in Work Mode still lists groups 1 and 2 as not settled. The person chose to expect exactly those three lines and to stop on any other refusal line. `estimate-sprint-close-takes-the-readings-in-groups` already checks this Case, and its Criterion stands, since it describes this session as built. The model of this Case is Case 755, the close of `migration`. The close line is fixed before the readings, and a reading can break it: an Estimate of the sprint page that reads `failed` is settled only by `--archive-unread` (`settled`), and an Estimate that the line carries but that reads `passed` is refused by `judge_estimates`. The person chose, at `/pre-spec`, that Work Mode stops on such a reading for the person's word, and that a new Case in Work Mode replaces this Case and fixes the close line: `--archive-unread` for an Estimate of the sprint page, as step 4 of `rule-skill-sprint-close` sets it, and the person's choice for any other. `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` waits for an acknowledging reply after `/pre-spec` that waits for the person's word, and this session runs `/pre-spec`, so its moment may come here. Work Mode reads it when such a reply stands in the transcript of this session; it stays carried, since `--carry` takes a `failed` reading, and a `passed` reading stops Work Mode as above. Four Estimates of `rule-sprint-close` stand `passed` and speak of this close: `estimate-sprint-close-archives-the-decisions`, `estimate-sprint-close-archives-done-insights-and-lone-lessons` and `estimate-sprint-close-archives-the-sprint-page-and-keeps-the-rest`, whose `method` reads the preview of the close over the live vault, so Work Mode reads them again from the preview it runs; and `estimate-sprint-close-runs-in-the-librarian-run`, which checks the librarian's run that no reading of this session reaches, so its Criterion stands. What the close moves is theirs, so the `then` of this Case holds only what the spec and the ledger show at Retro. The session ledger holds the decision line of this Case and no lesson line, so no lesson needs a mark. The decision line is an `update` of `entity-sprint-plugin` with `change` alone, as the ledger needs a decision line of the closing Case. The check of this file listed the files that name `entity-sprint-plugin`: `entity-sprint`, the Estimates of the sprint page and others that name it as their origin or target, `lesson-case-build-numbers-a-new-case-from-the-case-files-alone`, `rule-guppi-config`, `rule-morph`, `rule-spec-box`, `.guppi/guppi/lint.py`, `.guppi/tests/test_casecheck.py`, `.guppi/tests/test_lint.py` and `.guppi/tests/test_prespec.py`. Each one stands. This Case adds only a History line to the sprint page and changes none of its text, so no sentence of those files becomes false. The move of the page at the close is the ratified behaviour of `rule-sprint-close`, which this Case does not change.

> **problem:**
> The sprint `plugin` has reached its last milestone, the close. The close needs its readings sorted and taken, a choice for each Estimate still unread after Work Mode, and the close line that the librarian runs.

> **recommend:**
> - **What happens to the nine checks that wait for a later session**
>   - Recommended: (a) carry all nine by `--carry`.
>   - Answer: agreed, (a).
> - **What happens to the check of `/pr-review`**
>   - Recommended: (a) carry it.
>   - Answer: agreed, (a).
> - **What the trial run of the close in Work Mode should show**
>   - Recommended: (a) run the preview with the same `--carry` flags and expect exactly the three Estimates of groups 1 and 2 as not settled; any other refusal line stops Work Mode for the person's word.
>   - Answer: agreed, (a).
> - **What Work Mode does when a reading of this session reads failed**
>   - Recommended: (a) Work Mode stops for the person's word, and a new Case in Work Mode replaces this Case and puts the flag into the close line: `--archive-unread` for an Estimate of the sprint page, as step 4 of `rule-skill-sprint-close` sets it, and the person's choice for `estimate-sprint-close-takes-the-readings-in-groups`.
>   - Answer: agreed, (a).
> - **Change**
>   - Asked: the findings of `/pre-spec`: read `estimate-sprint-plugin-close-steps-run-from-the-line` last in Work Mode; word what the close moves as the code does; read `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` when its moment comes in this session; name the four Estimates of `rule-sprint-close` that speak of the close and read the three archive ones from the preview; fix the claim about the ledger; keep in `then` only what Retro can read.
>   - Taken: each finding fixed in `context`, `when`, `then` and `tasks`; a passed reading of a carried Estimate stops Work Mode as a failed one does.

> **given:**
> `entity-sprint-plugin`: the sprint page that closes, with the Estimates it lists.
> **＋** `vault/wiki/estimates/`: the Estimates that stand `pending`, sorted into groups by the moment of their `method`.
> **＋** `.guppi/guppi/sprint_close.py`: the close command that the librarian runs from the close line.
> **＋** `vault/raw/2026-12-01/1137/spec.md`: the Spec of this session, which holds the close line.
> **＋** `estimate-sprint-close-takes-the-readings-in-groups`: the Estimate that Retro reads, which checks the closing Case.
> **＋** `estimate-sprint-plugin-close-steps-run-from-the-line`: the Estimate of the sprint page that Work Mode reads last.
> **＋** `vault/archive/`: where the close moves the sprint page and its Estimates.

> **when:**
> The session that closes `entity-sprint-plugin` runs its Work Mode and its Retro, with the close line `uv run --project .guppi guppi sprint-close --sprint plugin --apply` in `vault/raw/2026-12-01/1137/spec.md`; someone reads its `spec.md` and its `ledger.md` at Retro.

> **then:**
> Work Mode reads each pending Estimate of `entity-sprint-plugin`, `estimate-sprint-plugin-close-steps-run-from-the-line` as its last task.
> **＋** After its other readings, Work Mode runs the close line without `--apply`, and the preview lists as not settled only the pending Estimates of `entity-sprint-plugin` and `estimate-sprint-close-takes-the-readings-in-groups`; any other refusal line stops Work Mode until the person gives their word.
> **＋** A reading of this session that reads `failed`, or that reads `passed` an Estimate the close line carries, stops Work Mode until the person gives their word, and a new Case in Work Mode replaces this Case and fixes the close line.
> **＋** Retro reads `estimate-sprint-close-takes-the-readings-in-groups`.
> **＋** The close line names by `--carry` each Estimate under `vault/wiki/estimates/` whose `method` waits for an event that has not come before the close line was written.
> **－** Work Mode neither runs nor ticks the close line.
> **－** The close line names no Estimate of `entity-sprint-plugin` and not `estimate-sprint-close-takes-the-readings-in-groups`.

```then
update:
- slug: entity-sprint-plugin
  change: 'the close of the sprint, case 1126: its readings taken in the closing session, the close line run by the librarian'
```

```tasks
- [ ] update `entity-sprint-plugin`
- [ ] stop: read `estimate-sprint-plugin-case-guppi-level-trial-decided` — in Work Mode: run `guppi agents` over the transcripts of its Criterion, read the findings of `ask-guppi` in them, and ask the person whether the levels stay, go or stay on trial
- [ ] read `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` — in Work Mode, when an acknowledging reply after `/pre-spec` that waits for the person's word stands in the transcript of this session; otherwise carried
- [x] by hand: in Work Mode, after the readings above, run the preview `uv run --project .guppi guppi sprint-close --sprint plugin` with the same `--carry` flags as the close line and without `--apply`, and read its output: the lines "not settled" name exactly `estimate-sprint-plugin-case-guppi-level-trial-decided`, `estimate-sprint-plugin-close-steps-run-from-the-line` and `estimate-sprint-close-takes-the-readings-in-groups`, and no other refusal line stands. Any other refusal line stops Work Mode for the person's word.
- [ ] read `estimate-sprint-close-archives-the-decisions` — in Work Mode, from the output of the preview
- [ ] read `estimate-sprint-close-archives-done-insights-and-lone-lessons` — in Work Mode, from the output of the preview
- [ ] read `estimate-sprint-close-archives-the-sprint-page-and-keeps-the-rest` — in Work Mode, from the output of the preview
- [x] by hand: in Work Mode, a reading that reads `failed`, or `passed` for an Estimate the close line carries, stops Work Mode for the person's word; a new Case in Work Mode replaces this Case and fixes the close line
- [ ] read `estimate-sprint-plugin-close-steps-run-from-the-line` — the last task of Work Mode
- [ ] read `estimate-sprint-close-takes-the-readings-in-groups` — at Retro of this session
- [ ] read `estimate-skill-merge-main-takes-the-base-from-github` — after the next `/merge-main`, carried
- [ ] read `estimate-skill-merge-main-joins-a-conflicted-page` — after the first `/merge-main` that leaves a conflicted page, carried
- [ ] read `estimate-ask-query-before-a-create` — after a build of `case-guppi` that proposes a create without a ref, carried
- [ ] read `estimate-case-build-runs-the-vault-query-first` — after a build of `case-guppi` that proposes a create without a ref, carried
- [ ] read `estimate-case-build-keeps-the-old-form-until-the-writer-is-live` — after the first Case that names a test over a live file, carried
- [ ] read `estimate-case-build-offers-a-page-for-code-no-page-covers` — after a session where `case-guppi` settles a page for code no page covers, carried
- [ ] read `estimate-orchestration-signs-items-taken-together` — after the first batch of items taken up together whose summary carries an Other Case line, carried
- [ ] read `estimate-carry-over-writes` — after a `/carry` of a session whose `frontier.md` holds an open `stop` line, carried
- [ ] read `estimate-skill-pr-review-takes-a-pull-request-whole` — after a pull request from another account merged by `/pr-review`, carried
- [ ] `uv run --project .guppi guppi sprint-close --sprint plugin --apply --carry estimate-skill-merge-main-takes-the-base-from-github --carry estimate-skill-merge-main-joins-a-conflicted-page --carry estimate-ask-query-before-a-create --carry estimate-case-build-runs-the-vault-query-first --carry estimate-case-build-keeps-the-old-form-until-the-writer-is-live --carry estimate-case-build-offers-a-page-for-code-no-page-covers --carry estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec --carry estimate-orchestration-signs-items-taken-together --carry estimate-carry-over-writes --carry estimate-skill-pr-review-takes-a-pull-request-whole`
```

<!-- approved 20:45:23 · session 9573ad15 -->

# Session 1943 — the Cases of session 2026-11-29/1943

**Map of the Cases** — cut from the Cases below, which follow whole; each box copies the box of its task line below and is no task of its own.

| Case | Name | ⛔ open stops | 🔍 open checks |
|---|---|---|---|
| 1106 | One trial in the CLI on master gives both open readings | 0 | 2 |
| 1107 | The readings due before the close of plugin taken where their moment has come | 0 | 1 |

```mermaid
flowchart TD
    c1106["🧩 1106 — One trial in the CLI on master gives both open readings"]
    c1107["🧩 1107 — The readings due before the close of plugin taken where their moment has come"]
    c1106 --> c1107
```

- 🧩 **1106 — One trial in the CLI on master gives both open readings** · `vault/raw/2026-11-29/1943/cases/case-1106.md`
  - [x] `uv run --project .guppi guppi ship --allow-draft C:/PROJECTS/guppi-copy-1943`: the agent writes the copy into a new empty folder and reads that the command exits 0.
  - [x] stop: the person makes the project in a terminal: `mkdir C:\PROJECTS\guppi-master-1943`, `cd C:\PROJECTS\guppi-master-1943`, `git init -b master`, then `claude` to open the Claude Code CLI there.
  - [x] stop: the person installs the plugin in that CLI: `/plugin marketplace add C:/PROJECTS/guppi-copy-1943`, `/plugin install guppi@guppi-marketplace`, `/guppi:install`, then quits and opens `claude` again in the same folder.
  - [x] stop: the person types `/hi` and takes that session through its setup Case, its opening Case, `/work` with its `/retro` at the end, and its librarian's run, answering each question as it comes, then tells the agent the session has ended.
  - [ ] update `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` — taken up for one trial in the CLI on master, session 2026-11-29/1943
  - [ ] update `estimate-sprint-plugin-retro-loads-in-the-cli` — taken up for one trial in the CLI on master, session 2026-11-29/1943
  - [ ] 🔍 read `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main`
  - [ ] 🔍 read `estimate-sprint-plugin-retro-loads-in-the-cli`
- 🧩 **1107 — The readings due before the close of plugin taken where their moment has come** · `vault/raw/2026-11-29/1943/cases/case-1107.md`
  - [ ] create `estimate-sprint-plugin-readings-due-taken-before-the-close` — Whether the session that takes up the readings due before the close of plugin reads each Estimate whose moment has come or that it sets up, and leaves the rest pending, put off or for the closing session
  - [x] by hand: read `estimate-sprint-plugin-review-check-left-the-sprint` against its Criterion from the live `entity-sprint-plugin`, `vault/wiki/estimates/` and the archived page of the old pull-request Estimate.
  - [x] by hand: read `estimate-case-build-goes-on-after-a-live-compaction` against its Criterion from the first compacted build, Case 1017, its agent transcript, `note-1017.md` and the event log of session 0316.
  - [x] by hand: read `estimate-sprint-plugin-frontierguard-build-read-its-folders-readers` against its Criterion from the build of Case 1076, its agent transcript and its case file, and from the build of Case 1103 where the first one fails.
  - [x] by hand: read `estimate-orchestration-signs-items-taken-together` against its Criterion from the first batch, in this order, whose summary carries a line Other Case naming a Case of its session: the batch of Cases 950 and 954 in the main transcript of session 2345, the batch of Case 1029 of session 0807, the batch of Case 1055 of session 0816, then this session's batch of Cases 1106 and 1107; a batch whose summaries carry no such line is passed over.
  - [x] `uv run --project .guppi pytest .guppi/tests/test_recall.py`
  - [x] by hand: read `estimate-compact-recall-reloads` against its Criterion from the text of its hook after the person's `/compact` in Plan Mode, in the transcript of this session.
  - [ ] `uv run --project .guppi guppi sprint`
  - [ ] 🔍 read `estimate-sprint-plugin-readings-due-taken-before-the-close` — Whether the session that takes up the readings due before the close of plugin reads each Estimate whose moment has come or that it sets up, and leaves the rest pending, put off or for the closing session

**Deferred:** 1108 — The readings whose event will not come before the close of plugin put off

## Case 1106 — One trial in the CLI on master gives both open readings

> **context:**
> Two one-off Estimates of the sprint `plugin` stand `pending`, and each waits for a trial by hand. `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` needs a project made by `git init -b master`, the plugin installed from a copy that `uv run --project .guppi guppi ship --allow-draft` wrote after the librarian's run of session 0238, then `/hi` and that session taken to its librarian's run. `estimate-sprint-plugin-retro-loads-in-the-cli` needs a call of `/retro` by the agent at the end of `/work` in the Claude Code CLI, in the repository of GUPPI or in a project installed from such a copy. Session 0238 replaced both Criteria (Cases 1104 and 1105), and its librarian's run has ended (commits `0c7bca8e` and `ed339e23`), so a copy written now is one that both methods accept. This session runs in the VS Code extension, so neither reading can come from it. The brief says that an Estimate with no reading before the close is archived as not passed. The person chose one trial in the CLI that gives both readings, and asked that each step the person does by hand be a `stop:` task with its commands written whole. A failed reading is recorded with a lesson, and its fix is left to a later Case. The Case changes no page and no code: it closes its promise with the two Estimates it names, whose Criteria already state what the trial must show and stand as Case 1104 and Case 1105 wrote them. Its decision lines are `update` lines with only `change`, so the two pages are named in the session. The install commands come from the Criterion of `estimate-guppi-package-is-ready-after-the-install`; `ship` takes an empty folder as its argument, by the `folder` argument of `.guppi/guppi/ship.py`. The session ledger does not exist yet, so the Case closes no lesson. Case 1107 surveys every open Estimate of the sprint. Its finished file, which I read whole, names these two Estimates in its `given` as the ones Case 1106 sets up and reads. A `－` line of its `then` says that its check does not judge them. Its reading of `estimate-orchestration-signs-items-taken-together` may take the batch of Cases 1106 and 1107 as evidence. Nothing in it clashes with this Case. The check of the file named three files that name the two Estimates, and each stands. `entity-sprint-plugin` lists both in its `estimates` field and names them in its History. Both stay there, since this Case keeps both Estimates on that page and changes neither its fields nor its text. The Criterion of `estimate-morph-sets-up-the-project-at-the-first-hi` says that a new install is read by the one-off Estimate on `master`, and this Case keeps that. `lesson-case-build-kept-a-method-whose-event-had-come` warns against keeping a method whose event has already come. Here the methods wait for a trial after the librarian's run of 0238, and that trial has not come yet, so both methods stand.

> **problem:**
> Two one-off checks of the sprint need a trial that this session cannot give in its own client, and each is archived as not passed if no trial comes before the close.

> **recommend:**
> - **One trial session or two**
>   - Recommended: (a) one trial in the CLI, in a fresh project made by `git init -b master`, through `/work`, `/retro` and the librarian's run.
>   - Answer: agreed, (a); each step by hand is to be a `stop:` task that gives the person instructions.
> - **What happens when a check fails**
>   - Recommended: (a) record the failed reading and a lesson, and leave the fix to a later Case.
>   - Answer: agreed, (a).

> **given:**
> `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main`: the one-off check of a setup on `master`, read by this trial.
> **＋** `estimate-sprint-plugin-retro-loads-in-the-cli`: the one-off check of a load of `/retro` in the CLI, read by the same trial.
> **＋** `entity-sprint-plugin`: the live sprint page that both checks target.
> **＋** `.guppi/guppi/ship.py`: the command that writes the copy the trial installs.
> **＋** `rule-where-to-stop`: the rule of the `stop:` tasks and the commands given whole.

> **when:**
> In Work Mode of this session, the agent writes a copy by `uv run --project .guppi guppi ship --allow-draft` into an empty folder, and the person runs one session of a new project made by `git init -b master` in the Claude Code CLI, from the install of the plugin `guppi` from that copy to the librarian's run of that session.

> **then:**
> The transcript, ledger and files of that one session give the reading of `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` and of `estimate-sprint-plugin-retro-loads-in-the-cli`.
> **＋** Work Mode stops before each step the person does by hand and gives the commands of that step whole.
> **＋** Each reading is recorded as an `estimate` line, `passed` or `failed`, with the transcript named.
> **－** A failed reading gets no fix in this Case: it gets a lesson, and its fix is left to a later Case.

```then
update:
- slug: estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main
  change: taken up for one trial in the CLI on master, session 2026-11-29/1943
- slug: estimate-sprint-plugin-retro-loads-in-the-cli
  change: taken up for one trial in the CLI on master, session 2026-11-29/1943
```

```tasks
- [x] `uv run --project .guppi guppi ship --allow-draft C:/PROJECTS/guppi-copy-1943`: the agent writes the copy into a new empty folder and reads that the command exits 0.
- [x] stop: the person makes the project in a terminal: `mkdir C:\PROJECTS\guppi-master-1943`, `cd C:\PROJECTS\guppi-master-1943`, `git init -b master`, then `claude` to open the Claude Code CLI there.
- [x] stop: the person installs the plugin in that CLI: `/plugin marketplace add C:/PROJECTS/guppi-copy-1943`, `/plugin install guppi@guppi-marketplace`, `/guppi:install`, then quits and opens `claude` again in the same folder.
- [x] stop: the person types `/hi` and takes that session through its setup Case, its opening Case, `/work` with its `/retro` at the end, and its librarian's run, answering each question as it comes, then tells the agent the session has ended.
- [ ] update `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main`
- [ ] update `estimate-sprint-plugin-retro-loads-in-the-cli`
- [ ] read `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main`
- [ ] read `estimate-sprint-plugin-retro-loads-in-the-cli`
```

## Case 1107 — The readings due before the close of plugin taken where their moment has come

> **context:**
> Each Estimate waits for the moment its `method` names, such as the first compaction of a `case-guppi`, and the brief lists each one still `pending` under Readings due. Some of those moments have already come and nobody read the Estimate. Some can be set up in this session. Others will not come before the close of `plugin`. A Grep of `^status: (draft|pending|failed)` over `vault/wiki/` printed 27 lines: `entity-sprint-plugin`, 18 Estimates and 8 rule pages. Case 1106 owns two of the Estimates, `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` and `estimate-sprint-plugin-retro-loads-in-the-cli`, and this Case leaves them to it. The 8 rules (`rule-ask`, `rule-carry-over`, `rule-case-build`, `rule-compact-recall`, `rule-orchestration`, `rule-skill-merge-main`, `rule-skill-pr-review`, `rule-sprint-close`) are `draft` only because some of their Estimates are unread. No Estimate stands `failed`. So, by `is_draft_core` of `.guppi/guppi/pages.py`, which I read whole, no draft page with `core: true` that was `built` before blocks `guppi ship`. The brief reports that `uv run --project .guppi guppi check` printed no line at its last run.
>
> I read each of the 16 Estimates with its History, and searched for the moment of each. A Grep of `"subtype":"compact_boundary"` over the agent transcripts `**/subagents/*.jsonl` under `~/.claude/projects/c--PROJECTS-GUPPI/` printed 5 files. They are the builds of Cases 1017 (session 0316), 1070 and 1071 (session 1515), 1078 (session 0947) and 1087 (session 2214), each compacted below 400000 tokens. `note-1017.md` stands in `vault/archive/plugin/2026-11-03/0316/raw/cases/`. So the moment of `estimate-case-build-goes-on-after-a-live-compaction` has come. A Grep of `\.gitignore` over the case files of `vault/**/2026-11-2*/**/cases/` printed 10 files: this Case's own `case-1107.md`, `case-1103.md`, `case-1087.md`, `case-1076.md`, `case-1079.md`, `case-1057.md`, `case-1046.md`, `case-1049.md`, `case-1048.md` and `case-1043.md`. Of those after Case 1057.4 replaced the Criterion of `estimate-sprint-plugin-frontierguard-build-read-its-folders-readers`, the context of Case 1076 reads the folders of a new picture under `plugin/assets/`. The context of Case 1103 reads the folders of the new `plugin/case-study.md`. So fresh builds that add a file outside `vault/wiki/` have come. A Grep of `\\n\*\*Other Case:\*\*` over the same agent transcripts printed 5 files: the transcript of this build, which holds the pattern itself, the builds of Cases 1055 and 1029, and two builds of session 2345 (Cases 954 and 950.2), whose main transcript `850a2e1e-ab70-422f-8401-df00a3a64d5e.jsonl` opens on 2026-10-30. The `method` of `estimate-orchestration-signs-items-taken-together` takes the first batch in which a summary carries such a line naming a Case of the session, so Work Mode reads the batches in their order: session 2345 first, then the builds of Cases 1029 (session 0807) and 1055 (session 0816), then this session's batch of Cases 1106 and 1107, each only where a summary of it carries such a line. The line of the build of Case 1029 opens with "none", and the line of the build of Case 1055 names the Frontier item C1, so either may not count; the reading judges that against the `method` (as the `/pre-spec` finding asked). `estimate-sprint-plugin-review-check-left-the-sprint` waited for the librarian's run of session 1722, which has run. I read each of its lines against the pages: the `estimates` of `entity-sprint-plugin` do not list the old pull-request Estimate, the sentence that opens with "Done when" names no pull request, the Backlog line stands, and `vault/archive/plugin/2026-11-28/1722/estimates/estimate-sprint-plugin-pull-requests-reviewed-on-github.md` holds `status: archived`.
>
> For the seven Estimates the person puts off, the event was not seen. A Grep of `\]\[create\]\[(rule|entity|insight)-` over `vault/**/2026-11-*/**/ledger.md` printed 3 lines and over `vault/**/2026-10-3*/**/ledger.md` printed 4 lines, each with `{ref:`. So no Case that creates a page with no parent was ratified for `estimate-ask-query-before-a-create` and `estimate-case-build-runs-the-vault-query-first`. A Grep of `"type":"text","text":"STOP:` over the main transcripts `*.jsonl` printed 3 files, and none of the five replies it found is an acknowledging reply after `/pre-spec`. A Grep of `(on the text before the change|old text and the new|old form beside the new|both the old .{0,20} and the new)` over `vault/archive/plugin/**/cases/case-*.md` printed `case-868.md` and `case-797.md`, the Cases that set that Estimate. A Grep of `no (live )?page (names|covers)` over `vault/**/2026-11-2*/**/cases/case-*.md` printed `case-1041.md` alone. No `/carry` and no pull request from another account came. `rule-page-generation` says that an Estimate a `defer` put off keeps no page from `built` (case 1097.1). `Close` of `.guppi/guppi/sprint_close.py`, which I read in `__init__`, `judge_estimates` and `settled`, lists every Estimate that stands `pending` or `failed`, a put-off one too, so the close still asks the person to carry or archive each. The defers are short Cases that the main agent writes at the close of Plan Mode, as `orchestration.md` sets them, so this Case holds none of them.
>
> For `estimate-compact-recall-reloads`, the Claude Code page https://code.claude.com/docs/en/vs-code says that `/compact` can be run by hand in the extension. The page https://code.claude.com/docs/en/hooks lists `compact` as a value of the `SessionStart` matcher and says that hook events fire in sessions in IDE extensions too. The four Estimates of the closing session and of the merge stay where their `method` puts them, as the person chose: `estimate-sprint-plugin-case-guppi-level-trial-decided`, `estimate-sprint-plugin-close-steps-run-from-the-line`, `estimate-sprint-close-takes-the-readings-in-groups` and `estimate-skill-merge-main-joins-a-conflicted-page`.
>
> What the person does, and when. First, after the main agent's reply that acknowledges the first ratification of Case 1106 or Case 1107, and before `/pre-spec`, the person types `/compact` alone in the prompt of the VS Code extension and presses Enter. Once the extension shows that the conversation was compacted, the person sends the next answer as usual. Second, at the close of Plan Mode, the person gives the word to put off the seven Estimates, and the main agent writes one short defer per Estimate. Each of the seven stays put off and is not read in this session, `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` too: if an acknowledging reply after `/pre-spec` that waits for the person comes anyway, its place in the transcript goes as a line into `handoff.md` for a later session. Case 1108, the short defer of the seven ratified at the close of Plan Mode, sets them off with no condition, and this Case keeps no exception against it. Work Mode holds no step for the person: each reading is taken by the main agent. So this Case holds no `stop:` task, since a `stop:` task waits in Work Mode and both steps of the person fall in Plan Mode.
>
> Choices of form: one Case with no sub-cases, since its one promise is that the due readings are taken. The promise is checked by a new one-off Estimate on the live sprint page, `estimate-sprint-plugin-readings-due-taken-before-the-close`. A Glob of `vault/**/*readings-due*` printed nothing, so the slug is free. The `create` has a `ref`, so no vault query of `ask-guppi` runs. A Grep of `entity-sprint-plugin|wiki/sprint\.md|"sprint\.md"` over `.guppi/tests/` printed 13 files. A Grep of `(REPO|ROOT|parents\[\d\]).{0,80}(sprint\.md|entity-sprint-plugin)` over the same folder printed nothing, so this Case reads no test as a reader of the live sprint page. A Grep of `lesson\[error\]|\{addresses:` over the session's `ledger.md` printed nothing, so no `error` lesson is open. I read the finished file of Case 1106 whole after its last build ended. It updates its two Estimates with a `change` and takes their readings from one trial in the CLI, in a new project made on `master`, with the person's steps as `stop:` tasks in Work Mode. Its `context` names this Case's `given` line and the `－` line of `then` that leave those two Estimates to it. It changes no page and no moment of this Case: it changes no field or text of `entity-sprint-plugin` and no Estimate that this Case reads or puts off, and its `stop:` tasks fall in Work Mode, while the two steps of the person in this Case fall in Plan Mode. So nothing between the two Cases clashes.

> **problem:**
> Eighteen Estimates of the vault stand `pending`, and they keep eight rule pages in `draft`. Case 1106 reads two of them. Some of the other sixteen wait for a moment that has already come or can be set up now, and some for a moment that will not come before the close.

> **recommend:**
> - **The Estimates whose moment has already come**
>   - Recommended: (a) read all four in Work Mode of this session.
>   - Answer: agreed, (a).
> - **The reading of the hook after a compaction**
>   - Recommended: (a) the person types `/compact` in Plan Mode of this session, after the first ratification and before `/pre-spec`.
>   - Answer: agreed, (a); the person asked for each step done by hand to be a `stop:` task, or, in Plan Mode, a clear instruction with each command written whole.
> - **The Estimates whose moment will not come before the close**
>   - Recommended: (a) the person puts them off at the close of Plan Mode.
>   - Answer: agreed, (a); the same request for clear instructions.
> - **The decision on the levels of the dispatch of `case-guppi`**
>   - Recommended: (a) keep it in the closing session.
>   - Answer: agreed, (a).
> - **Change**
>   - Asked: `/pre-spec` found that the reading of `estimate-orchestration-signs-items-taken-together` skipped the batches of Cases 1029 and 1055 and dropped the condition on this session's batch.
>   - Taken: the task reads the batches in their order, each only where a summary of it carries a line Other Case naming a Case of its session.
> - **Change**
>   - Asked: `/pre-spec` found that the `then` neither names nor leaves out the two Estimates of Case 1106, which this session also sets up.
>   - Taken: a `－` line of `then` leaves them to Case 1106.
> - **Change**
>   - Asked: `/pre-spec` found that six of the sixteen Estimates belong to the sprint `migration`.
>   - Taken: the `problem` speaks of the Estimates of the vault.
> - **Change**
>   - Asked: `/pre-spec` found that the exception for the acknowledging reply after `/pre-spec` contradicts the defer of Case 1108; the person agreed to drop it.
>   - Taken: the Estimate stays put off and is not read in this session; a reply that comes anyway goes as a line into `handoff.md`.
> - **Change**
>   - Asked: the confirmation of `/pre-spec` found that the `problem` counts sixteen pending Estimates, while the vault holds eighteen, the count of the `context`; the person agreed to fix it.
>   - Taken: the `problem` says that eighteen Estimates stand `pending`, two of which Case 1106 reads.

> **given:**
> `estimate-sprint-plugin-readings-due-taken-before-the-close`: the new one-off check of this Case.
> **＋** `entity-sprint-plugin`: the live sprint page, the target of the new check.
> **＋** `estimate-sprint-plugin-review-check-left-the-sprint`, `estimate-case-build-goes-on-after-a-live-compaction` and `estimate-sprint-plugin-frontierguard-build-read-its-folders-readers`: the Estimates whose moment has come.
> **＋** `estimate-orchestration-signs-items-taken-together`: the Estimate whose moment may have come.
> **＋** `estimate-compact-recall-reloads` and `.guppi/tests/test_recall.py`: the Estimate whose moment the person sets up, and its test.
> **＋** `rule-page-generation`: the rule by which a put-off Estimate keeps no page from `built`.
> **＋** `orchestration.md`: the short defers at the close of Plan Mode.
> **＋** `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` and `estimate-sprint-plugin-retro-loads-in-the-cli`: the Estimates that Case 1106 sets up and reads.

> **when:**
> Someone reads the ledger and the handoff of the session that sets `estimate-sprint-plugin-readings-due-taken-before-the-close`, and the live Estimates, after the librarian's run of that session.

> **then:**
> The ledger holds an `estimate` line for each of `estimate-sprint-plugin-review-check-left-the-sprint`, `estimate-case-build-goes-on-after-a-live-compaction` and `estimate-sprint-plugin-frontierguard-build-read-its-folders-readers`, each read from the evidence its `method` names.
> **＋** The ledger holds an `estimate` line for `estimate-compact-recall-reloads`, read from a run of `.guppi/tests/test_recall.py` and from the text of its hook after a compaction that the person asked for in Plan Mode of that session.
> **＋** The ledger holds an `estimate` line for `estimate-orchestration-signs-items-taken-together`, or the handoff says which batch was read and why none counts.
> **－** An Estimate that the person put off at the close of Plan Mode is not read, and it stands `pending` with its `deferred_by` not empty.
> **－** The Estimates whose `method` names the closing session of `entity-sprint-plugin`, or the first merge of the main branch into the sprint branch, are not read in that session.
> **－** `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` and `estimate-sprint-plugin-retro-loads-in-the-cli` are not judged by this check: the trial of their own Case reads them.
> **－** An acknowledging reply that waits for the person after the check of the plan before its approval, if one comes in that session, gives no reading there: the handoff names where it stands, for a later session.

```then
create:
- slug: estimate-sprint-plugin-readings-due-taken-before-the-close
  ref: entity-sprint-plugin
  kind: QA
  once: true
  purpose: Whether the session that takes up the readings due before the close of plugin reads each Estimate whose moment has come or that it sets up, and leaves the rest pending, put off or for the closing session
  method: 'by hand, after the librarian''s run of the session that sets this Estimate: its ledger.md, its handoff.md and vault/wiki/estimates/ read against the Criterion'
  tags:
  - sprint
  - workflow
```

```tasks
- [ ] create `estimate-sprint-plugin-readings-due-taken-before-the-close`
- [x] by hand: read `estimate-sprint-plugin-review-check-left-the-sprint` against its Criterion from the live `entity-sprint-plugin`, `vault/wiki/estimates/` and the archived page of the old pull-request Estimate.
- [x] by hand: read `estimate-case-build-goes-on-after-a-live-compaction` against its Criterion from the first compacted build, Case 1017, its agent transcript, `note-1017.md` and the event log of session 0316.
- [x] by hand: read `estimate-sprint-plugin-frontierguard-build-read-its-folders-readers` against its Criterion from the build of Case 1076, its agent transcript and its case file, and from the build of Case 1103 where the first one fails.
- [x] by hand: read `estimate-orchestration-signs-items-taken-together` against its Criterion from the first batch, in this order, whose summary carries a line Other Case naming a Case of its session: the batch of Cases 950 and 954 in the main transcript of session 2345, the batch of Case 1029 of session 0807, the batch of Case 1055 of session 0816, then this session's batch of Cases 1106 and 1107; a batch whose summaries carry no such line is passed over.
- [x] `uv run --project .guppi pytest .guppi/tests/test_recall.py`
- [x] by hand: read `estimate-compact-recall-reloads` against its Criterion from the text of its hook after the person's `/compact` in Plan Mode, in the transcript of this session.
- [ ] `uv run --project .guppi guppi sprint`
- [ ] read `estimate-sprint-plugin-readings-due-taken-before-the-close`
```

## Deferred

## Case 1108 — The readings whose event will not come before the close of plugin put off

> **context:**
> The person put off seven Estimates at the close of Plan Mode of session 1943, as Case 1107 recommended and the person agreed. For each one, the event that its `method` waits for was not seen before the close of `plugin`. No Case was ratified that creates a page with no parent. No acknowledging reply after `/pre-spec` that waits for the person was seen. No Case was built under the Render that names a test over a live file. No page was settled for code that no page covers. No `/carry` and no pull request from another account came. If an acknowledging reply after `/pre-spec` that waits for the person comes in this Plan Mode, `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` is read at Retro anyway.

> **problem:**
> No reading of these seven Estimates can be taken before the close of `plugin`, since the event each one waits for has not come.

```then
defer:
  - slug: estimate-ask-query-before-a-create
    type: estimate
    purpose: "Its reading waits for a build of case-guppi whose Case proposes a create without a ref; put off at the close of Plan Mode of session 1943"
  - slug: estimate-case-build-runs-the-vault-query-first
    type: estimate
    purpose: "Its reading waits for a build of case-guppi whose Case proposes a create without a ref; put off at the close of Plan Mode of session 1943"
  - slug: estimate-case-build-keeps-the-old-form-until-the-writer-is-live
    type: estimate
    purpose: "Its reading waits for a Case that changes a reader and the text it reads, or a test over a live file; put off at the close of Plan Mode of session 1943"
  - slug: estimate-case-build-offers-a-page-for-code-no-page-covers
    type: estimate
    purpose: "Its reading waits for a session in which case-guppi settles a page for code that no page covers; put off at the close of Plan Mode of session 1943"
  - slug: estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec
    type: estimate
    purpose: "Its reading waits for an acknowledging reply after /pre-spec that waits for the person; put off at the close of Plan Mode of session 1943"
  - slug: estimate-carry-over-writes
    type: estimate
    purpose: "Its reading waits for a /carry of a session whose frontier.md holds an open line of the source stop; put off at the close of Plan Mode of session 1943"
  - slug: estimate-skill-pr-review-takes-a-pull-request-whole
    type: estimate
    purpose: "Its reading waits for a pull request from another account merged by /pr-review after the close of plugin; put off at the close of Plan Mode of session 1943"
```

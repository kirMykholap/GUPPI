<!-- approved 00:16:53 · session 2542b15c -->

# Session 2346 — Plan Mode of 2026-11-30

**Map of the Cases** — cut from the Cases below, which follow whole; each box copies the box of its task line below and is no task of its own.

| Case | Name | ⛔ open stops | 🔍 open checks |
|---|---|---|---|
| 1122 | The branch plugin takes in main and closes its merge line | 0 | 3 |

```mermaid
flowchart TD
    c1122["🧩 1122 — The branch plugin takes in main and closes its merge line"]
    c1122_1["🧩 1122.1 — The branch plugin holds the merge of main"]
    c1122_2["🧩 1122.2 — The merge line of the sprint page moves to Closed"]
    c1122_3["🧩 1122.3 — Every merge Case closes its line and checks itself"]
    c1122 --> c1122_1
    c1122 --> c1122_2
    c1122 --> c1122_3
```

- 🧩 **1122 — The branch plugin takes in main and closes its merge line** · `vault/raw/2026-11-30/2346/cases/case-1122.md`
- 🧩 **1122.1 — The branch plugin holds the merge of main** · `vault/raw/2026-11-30/2346/cases/case-1122.md`
  - [x] `git fetch origin`: bring in the commit of `main` that this session read.
  - [x] `git merge --no-ff --no-commit ab99ab9d424c23400de8090faacd70f6e6d79b73`: merge that commit into `plugin` without committing.
  - [x] `git diff --cached --name-only`: the merge stages no file; any output stops the run for the person.
  - [ ] create `estimate-sprint-plugin-branch-holds-the-merge-of-main` — Whether the branch plugin holds the commit ab99ab9d424c23400de8090faacd70f6e6d79b73 of main through one merge commit that changed no file; read once
  - [x] `git commit -m "merge: main ab99ab9d424c23400de8090faacd70f6e6d79b73 into plugin — case 1122"`: commit the merge, the last task of this session after the other tasks of Case 1122.
  - [ ] 🔍 read `estimate-sprint-plugin-branch-holds-the-merge-of-main` — Whether the branch plugin holds the commit ab99ab9d424c23400de8090faacd70f6e6d79b73 of main through one merge commit that changed no file; read once
- 🧩 **1122.2 — The merge line of the sprint page moves to Closed** · `vault/raw/2026-11-30/2346/cases/case-1122.md`
  - [ ] update `entity-sprint-plugin` — the merge of main ab99ab9d424c23400de8090faacd70f6e6d79b73 into plugin done; the merge line leaves the milestone The plugin for Closed
  - [ ] create `estimate-sprint-plugin-merge-line-is-closed` — Whether the milestone The plugin holds the close line alone and Closed holds the merge of main at ab99ab9d424c23400de8090faacd70f6e6d79b73; read once
  - [ ] `uv run --project .guppi guppi sprint`
  - [ ] 🔍 read `estimate-sprint-plugin-merge-line-is-closed` — Whether the milestone The plugin holds the close line alone and Closed holds the merge of main at ab99ab9d424c23400de8090faacd70f6e6d79b73; read once
- 🧩 **1122.3 — Every merge Case closes its line and checks itself** · `vault/raw/2026-11-30/2346/cases/case-1122.md`
  - [ ] update `rule-skill-merge-main` — a merge Case moves the merge line of the sprint page to Closed and creates two one-off Estimates of the sprint page that check the merge in its session
  - [ ] update `estimate-skill-merge-main-joins-a-conflicted-page` — the Criterion replaced whole — the merge line moves to Closed, and the merge Case creates two one-off Estimates of the sprint page
  - [ ] `uv run --project .guppi guppi render`: `.claude/skills/merge-main/SKILL.md`
  - [ ] 🔍 read `estimate-skill-merge-main-joins-a-conflicted-page`

## Case 1122 — The branch plugin takes in main and closes its merge line

> **context:**
> `/merge-main` merges the commit of `main` on GitHub into the branch of the open sprint before its close, as `.claude/skills/merge-main/SKILL.md` sets it. Case 1122 builds Case 1121 again after the findings of `/pre-spec`. Case 1121 had a decision line in the ledger and no sub-cases, so this Case takes a new number, its decision lines carry `{supersedes:case 1121}`, and the file of Case 1121 stays as it is. The facts come from `vault/raw/2026-11-30/2346/merge.md`. `gh api` printed `ab99ab9d424c23400de8090faacd70f6e6d79b73` as the commit of `main`. Its parents are `a8ec5d49fce03ae1c31f8af2ecf72df5d37af74c`, the old `main`, and `973ea837b2205641087d45227905140f72f65e2c`, the tip of `plugin` that PR #1 merged. `git merge-base --is-ancestor 973ea837b2205641087d45227905140f72f65e2c HEAD` exited 0, and `gh api compare 973ea837b2205641087d45227905140f72f65e2c...ab99ab9d424c23400de8090faacd70f6e6d79b73` printed ahead 1, behind 0, files 0. So `main` changed no file over the branch. The two long file lists of `merge.md` run from the stale local `origin/main` at `a8ec5d49`; the files they name on the side of `main` were changed by the commits of `plugin` that PR #1 merged, and HEAD already holds them. No file needs a joined text and no file that a command writes can be left in conflict, so the Case holds no `git checkout --theirs`, no command that writes such a file again for the merge, and no `git add`. The outcome of the merge in the working tree was not run, since Plan Mode writes nothing into `.git`; it rests on the compare of `merge.md`. So 1122.1 runs `git diff --cached --name-only` after the merge and before any later task, and output that is not empty stops Work Mode on the first condition of `vault/wiki/where-to-stop.md`. The merge line of the milestone The plugin of `entity-sprint-plugin` has no wikilink, so by `rule-sprint` it is a note: it is never ticked, and it keeps its milestone open until an `update` removes it. An `update` with only a `change`, as the skill set it, would leave the line open for the closing session. The person chose that the `update` moves the line to `## Closed`, as Cases 794, 1075 and 1119 did, and that `rule-skill-merge-main` sets this for every merge Case (1122.2, 1122.3). No Estimate that stands could read the merge in this session: `estimate-skill-sprint-close-leads-the-closing-session` reads the text of a skill, and its target is `rule-skill-sprint-close`. The person chose that every merge Case creates its own one-off Estimates of the live sprint page, each with `once: true`, read in its own session; 1122.1 and 1122.2 create them for this merge, and 1122.3 writes the term into the skill. The new term makes two lines of the Criterion of `estimate-skill-merge-main-joins-a-conflicted-page` false: the line that the sprint page takes only a `change`, and the line that its `update` is the only decision line. So 1122.3 replaces that Criterion whole. The Estimate stays `pending`, since its `method` waits for a merge that leaves a conflicted page. A Grep for ``only a `change`|one decision line`` over `vault/wiki/`, `.claude/`, `.guppi/guppi/` and `.guppi/tests/` printed `.claude/agents/case-guppi.md`, `.claude/skills/merge-main/SKILL.md`, `.claude/skills/pr-review/SKILL.md`, `.guppi/guppi/prespec.py`, `estimate-case-build-marks-the-lesson-its-case-fixes.md`, `estimate-prespec-matches-lines-and-items.md`, `estimate-skill-merge-main-joins-a-conflicted-page.md`, `estimate-skill-pr-review-takes-a-pull-request-whole.md`, `estimate-sprint-close-runs-in-the-librarian-run.md`, `log.md`, `rule-case-build.md`, `rule-orchestration.md`, `rule-skill-merge-main.md` and `rule-skill-pr-review.md`. The merge-main hits enter the Case. The hits of `/pr-review` stand: its review Case records a pull request, which is no milestone line. The other hits speak of decision lines in general, not of the merge Case. The texts that name the moved line stand too. `estimate-sprint-plugin-plugin-milestone-holds-the-merge-and-the-close` quotes it, and `estimate-sprint-plugin-readings-due-taken-before-the-close` names the first merge of the main branch; both are one-off Estimates that have passed, so the Case gives them no `update`. The librarian writes `vault/wiki/brief.md` again. The check of the file listed the other texts that name `entity-sprint-plugin`, `rule-skill-merge-main`, a `SKILL.md` or `/merge-main`, and each stands. By their purpose lines, the pages speak of other promises. `rule-page-generation`, `rule-vault-layout`, `rule-documentation` and `entity-glossary` name the joined texts as what a merge writes besides the script, and the new `update` of the sprint page is applied by the script, so they stay true. `vault/wiki/sprint.md` and `vault/wiki/backlog.md` are rendered by their commands. `.claude/skills/pr-review/SKILL.md` and `.guppi/guppi/gitstate.py` name `/merge-main` only as the step before the close. A Grep for `entity-sprint-plugin` over `.guppi/` showed that the code and the tests use the slug as a string or on a page under a temporary folder. The two lines of the old Criterion of `estimate-skill-merge-main-joins-a-conflicted-page` that 1122.3 leaves out are the ones the new term makes false. Only the librarian's run writes the History line of a page. The ledger of the session holds no `error` lesson, so no decision line carries `{addresses:...}`. The Case archives nothing.

> **problem:**
> The branch `plugin` does not hold the merge commit `ab99ab9d424c23400de8090faacd70f6e6d79b73` of `main`, so `/sprint-close` refuses to close the sprint. The merge line of the sprint page would stay open after the merge, and no check could read the merge in its own session.

> **recommend:**
> - **Does the rule make every merge Case carry its own checks?**
>   - Recommended: (a) the rule allows them for every merge Case.
>   - Answer: agreed, (a).
> - **Change**
>   - Asked: `/pre-spec` found that an `update` of the sprint page with only a `change` leaves the merge line, a note, open. The person chose that the `update` moves the line to `## Closed`, and that a sub-case changes `rule-skill-merge-main` so that every merge Case does the same.
>   - Taken: 1122.2 moves the line to `## Closed`, and 1122.3 sets this in the skill. The `context` now says that the lists of `merge.md` name files and which texts name the merge line. The `then` no longer names the History line, which the librarian writes.

### Case 1122.1 — The branch plugin holds the merge of main

> **given:**
> `.claude/skills/merge-main/SKILL.md`: the skill whose step 4 sets the terms of the merge Case.
> **＋** `vault/raw/2026-11-30/2346/merge.md`: the output of `git` and `gh api` that this session read.
> **＋** `estimate-sprint-plugin-branch-holds-the-merge-of-main`: the new one-off check of the merge.
> **＋** `entity-sprint-plugin`: its target, the live sprint page.
> **＋** `vault/wiki/where-to-stop.md`: the stops of the run in Work Mode.

> **when:**
> Work Mode of the session of `vault/raw/2026-11-30/2346/merge.md` runs the merge tasks of this Case on the branch `plugin`, after `git fetch origin` brings in the commit `ab99ab9d424c23400de8090faacd70f6e6d79b73` of `main`.

> **then:**
> `git diff --cached --name-only` prints nothing after `git merge --no-ff --no-commit ab99ab9d424c23400de8090faacd70f6e6d79b73` and before the commit.
> **＋** HEAD is a merge commit whose message names this Case and whose second parent is `ab99ab9d424c23400de8090faacd70f6e6d79b73`.
> **＋** `git merge-base --is-ancestor ab99ab9d424c23400de8090faacd70f6e6d79b73 HEAD` exits 0.
> **－** No file takes a joined text, and no Estimate is set `pending` for the merge.

```then
create:
- slug: estimate-sprint-plugin-branch-holds-the-merge-of-main
  ref: entity-sprint-plugin
  kind: QA
  purpose: Whether the branch plugin holds the commit ab99ab9d424c23400de8090faacd70f6e6d79b73 of main through one merge commit that changed no file; read once
  method: 'by hand, at the end of Work Mode of the session that ratified this Criterion: the output of git diff --cached --name-only before the commit, git log -1 --format="%P %s" HEAD and git merge-base --is-ancestor ab99ab9d424c23400de8090faacd70f6e6d79b73 HEAD read against the Criterion, written into the estimate line'
  once: true
  tags:
  - git
  - sprint
```

```tasks
- [x] `git fetch origin`: bring in the commit of `main` that this session read.
- [x] `git merge --no-ff --no-commit ab99ab9d424c23400de8090faacd70f6e6d79b73`: merge that commit into `plugin` without committing.
- [x] `git diff --cached --name-only`: the merge stages no file; any output stops the run for the person.
- [ ] create `estimate-sprint-plugin-branch-holds-the-merge-of-main`
- [x] `git commit -m "merge: main ab99ab9d424c23400de8090faacd70f6e6d79b73 into plugin — case 1122"`: commit the merge, the last task of this session after the other tasks of Case 1122.
- [ ] read `estimate-sprint-plugin-branch-holds-the-merge-of-main`
```

### Case 1122.2 — The merge line of the sprint page moves to Closed

> **given:**
> `entity-sprint-plugin`: the live sprint page, whose milestone The plugin loses the merge line.
> **＋** `estimate-sprint-plugin-merge-line-is-closed`: the new one-off check of the page.
> **＋** `rule-sprint`: the rule of the milestones, the notes and `vault/wiki/sprint.md`.
> **＋** `vault/wiki/sprint.md`: the file rendered from the sprint page.
> **＋** `/sprint-close`: the skill named by the close line.

> **when:**
> Someone reads the `## Milestones` and the `## Closed` of `entity-sprint-plugin` in the Spec, at the Retro of the session that ratified this Criterion.

> **then:**
> The milestone The plugin holds the close line ``- the close of `plugin` — `/sprint-close`, a session of its own`` alone.
> **＋** `## Closed` holds, after the lines it held, a line for the merge of `main` into `plugin` that names `ab99ab9d424c23400de8090faacd70f6e6d79b73`.
> **－** The Purpose, the `## Backlog` and the words of the close line stay as they were.

```then
create:
- slug: estimate-sprint-plugin-merge-line-is-closed
  ref: entity-sprint-plugin
  kind: QA
  purpose: Whether the milestone The plugin holds the close line alone and Closed holds the merge of main at ab99ab9d424c23400de8090faacd70f6e6d79b73; read once
  method: 'by hand, at the Retro of the session that ratified this Criterion: the update of entity-sprint-plugin in the Spec read against the Criterion, recorded in the estimate line'
  once: true
  tags:
  - sprint
  - workflow
update:
- slug: entity-sprint-plugin
  replace:
  - old: |-
      - the merge of `main` into `plugin` — `/merge-main`, a session of its own
      - the close of `plugin`
    new: '- the close of `plugin`'
  - old: read on the tag `prod-0.3.0` (case 1119)
    new: |-
      read on the tag `prod-0.3.0` (case 1119)
      - The merge of `main` into `plugin`: `main` at `ab99ab9d424c23400de8090faacd70f6e6d79b73` merged by `/merge-main`, with no file changed (case 1122)
  change: the merge of main ab99ab9d424c23400de8090faacd70f6e6d79b73 into plugin done; the merge line leaves the milestone The plugin for Closed
```

```tasks
- [ ] update `entity-sprint-plugin`
- [ ] create `estimate-sprint-plugin-merge-line-is-closed`
- [ ] `uv run --project .guppi guppi sprint`
- [ ] read `estimate-sprint-plugin-merge-line-is-closed`
```

### Case 1122.3 — Every merge Case closes its line and checks itself

> **given:**
> `rule-skill-merge-main`: the rule whose Render is the skill.
> **＋** `.claude/skills/merge-main/SKILL.md`: the file rendered from it.
> **＋** `estimate-skill-merge-main-joins-a-conflicted-page`: its Criterion is replaced whole.
> **＋** `rule-page-generation`, `rule-vault-layout`, `rule-documentation`, `entity-glossary`, `.claude/agents/librarian-guppi.md` and `vault/wiki/glossary.md`: the texts that name what a merge writes.
> **＋** `.claude/skills/sprint-close/SKILL.md` and `.claude/skills/pr-review/SKILL.md`: the close and the review after the merge.
> **＋** `raw/<date>/<hi HHMM>/merge.md` and `raw/<date>/<hi HHMM>/spec.md`: the output that the merge Case reads, and the Spec whose tasks Work Mode runs.
> **＋** `entity-sprint-<id>`, `vault/wiki/sprint.md` and `origin/main`: the live sprint page, the file rendered from it, and the `main` of GitHub.
> **＋** `vault/wiki/brief.md`, `vault/wiki/log.md` and `vault/wiki/tags.md`: the files that the librarian or git writes at a merge.

> **when:**
> The person types `/merge-main` on `UserPromptSubmit` in Plan Mode, or the main agent calls it on `PreToolUse Skill`, in a session on the branch of an open sprint, `.claude/skills/merge-main/SKILL.md` rendered from `rule-skill-merge-main`; Work Mode then runs the tasks of `raw/<date>/<hi HHMM>/spec.md`.

> **then:**
> Writing nothing into the tree or into `.git` and running no `git fetch`, the main agent reads by `gh api` the commit of `main` on GitHub and the files that `main` changed since the last commit of `main` that the branch holds, and by `git` the files that the branch changed. It writes that output and the text on both sides of each file that both sides changed into `raw/<date>/<hi HHMM>/merge.md`, and dispatches `case-guppi` for the merge Case with that path.
> **＋** The merge Case is the one Case of the session; its tasks run `git fetch origin`, merge the commit of `main` that the session read into the branch, and commit the merge with a message that names the Case.
> **＋** Each conflicted file that a command writes takes the text of `main` and is written again by `uv run --project .guppi guppi render`, `uv run --project .guppi guppi glossary`, `uv run --project .guppi guppi sprint` or `uv run --project .guppi guppi backlog`, and `vault/wiki/brief.md` by the librarian; git keeps the lines of both sides of `vault/wiki/log.md` and `vault/wiki/tags.md` by their `merge=union` lines in `.gitattributes`.
> **＋** For each other file that both sides changed, the merge Case shows its text on the branch and on `main` and holds the joined text that the person signs or corrects; Work Mode writes that text into the file, and runs `git add` on each such path before the commit.
> **＋** Its decision lines update the live sprint page `entity-sprint-<id>`, which takes the merge line out of its milestone and adds a line for the merge to `## Closed`, its `change` naming the merge; they create two one-off Estimates of that page, each with `once: true`, one read at the end of Work Mode of the session on the merge commit and one read at its Retro on the `update` of the page in the Spec; they update each joined page under `vault/wiki/` with only a `change`; and each Estimate whose Criterion speaks of a joined text, but for a one-off Estimate, one with `once: true`, that has passed, is set `pending` by a sub-case of its own, whose `when` and `then` are that Criterion; the librarian writes no other text of a joined page.
> **＋** `rule-page-generation`, `rule-vault-layout`, `rule-documentation`, `entity-glossary`, `.claude/agents/librarian-guppi.md` and `vault/wiki/glossary.md` name that joined text, and the lines of `log.md` and `tags.md` that git joins, as what a merge of `main` writes into `vault/wiki/` besides the script.
> **＋** `.claude/skills/merge-main/SKILL.md` says that the pull request into `main` follows `/sprint-close` of `.claude/skills/sprint-close/SKILL.md`, and that another person runs `git push` and `gh pr create --base main` after the close, for the owner to review by `/pr-review` of `.claude/skills/pr-review/SKILL.md`.
> **－** With no file that both sides changed, the update of the sprint page and the two one-off Estimates are the decision lines of the merge Case.
> **－** When the branch is `main`, when the first heading of `vault/wiki/sprint.md` marks the last sprint closed, or when the branch already holds `origin/main`, no Case is built and nothing is merged; the main agent tells the person why.
> **－** The merge Case archives nothing: what goes to the archive is what `/sprint-close` of `.claude/skills/sprint-close/SKILL.md` moves.

```then
update:
- slug: rule-skill-merge-main
  replace:
  - old: its decision lines are an `update` of the live sprint page `entity-sprint-<id>` with only a `change` that names the merge and `<hash>`, and
    new: its decision lines are an `update` of the live sprint page `entity-sprint-<id>` that takes the merge line out of its milestone, adds a line for the merge to `## Closed` and names the merge and `<hash>` in its `change`, and
  - old: with no file that both sides changed, the `update` of the sprint page is its one decision line;
    new: |-
      it creates two one-off Estimates of the live sprint page, each with `once: true`: one whose `method` reads, at the end of Work Mode of its session, the output of `git diff --cached --name-only` before the commit, the parents of the merge commit and `git merge-base --is-ancestor <hash> HEAD`, and one whose `method` reads the `update` of the sprint page in the Spec at the Retro of its session;
         - with no file that both sides changed, the `update` of the sprint page and these two Estimates are its decision lines;
  change: a merge Case moves the merge line of the sprint page to Closed and creates two one-off Estimates of the sprint page that check the merge in its session
- slug: estimate-skill-merge-main-joins-a-conflicted-page
  set:
    status: pending
  change: the Criterion replaced whole — the merge line moves to Closed, and the merge Case creates two one-off Estimates of the sprint page
```

```tasks
- [ ] update `rule-skill-merge-main`
- [ ] update `estimate-skill-merge-main-joins-a-conflicted-page`
- [ ] `uv run --project .guppi guppi render`: `.claude/skills/merge-main/SKILL.md`
- [ ] read `estimate-skill-merge-main-joins-a-conflicted-page`
```

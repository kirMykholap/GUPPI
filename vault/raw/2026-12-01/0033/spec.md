<!-- approved 01:24:27 · session f12ca718 -->

# Session 0033 — the merge base of /merge-main

**Map of the Cases** — cut from the Cases below, which follow whole; each box copies the box of its task line below and is no task of its own.

| Case | Name | ⛔ open stops | 🔍 open checks |
|---|---|---|---|
| 1123 | /merge-main takes the base from main on GitHub | 0 | 1 |
| 1124 | The close of a sprint comes last, and the merge of main is a step of the close | 0 | 4 |

```mermaid
flowchart TD
    c1123["🧩 1123 — /merge-main takes the base from main on GitHub"]
    c1124["🧩 1124 — The close of a sprint comes last, and the merge of main is a step of the close"]
    c1124_1["🧩 1124.1 — The close line comes onto the Frontier last"]
    c1124_2["🧩 1124.2 — /sprint-close starts the merge of main when the branch lacks it"]
    c1124_3["🧩 1124.3 — The opening Case of a sprint writes no merge line"]
    c1124_4["🧩 1124.4 — /merge-main runs at any time and from the close"]
    c1123 --> c1124
    c1124 --> c1124_1
    c1124 --> c1124_2
    c1124 --> c1124_3
    c1124 --> c1124_4
```

- 🧩 **1123 — /merge-main takes the base from main on GitHub** · `vault/raw/2026-12-01/0033/cases/case-1123.md`
  - [x] by hand, in Bash, before the render: run the walk of the new step 3 over the commit of `main` on GitHub and HEAD, and read that it prints one base that HEAD holds; output that differs stops Work Mode.
  - [ ] update `rule-skill-merge-main` — step 3 takes the base from the commits of main on GitHub, not the local origin/main, stops on a cut file list, and the commands run in Bash
  - [ ] create `estimate-skill-merge-main-takes-the-base-from-github` — Whether /merge-main takes the base of its file lists from the commits of main on GitHub that the branch holds, not from the local origin/main, and stops on a cut list
  - [ ] `uv run --project .guppi guppi render`: `.claude/skills/merge-main/SKILL.md`
  - [ ] 🔍 read `estimate-skill-merge-main-takes-the-base-from-github` — Whether /merge-main takes the base of its file lists from the commits of main on GitHub that the branch holds, not from the local origin/main, and stops on a cut list
- 🧩 **1124 — The close of a sprint comes last, and the merge of main is a step of the close** · `vault/raw/2026-12-01/0033/cases/case-1124.md`
- 🧩 **1124.1 — The close line comes onto the Frontier last** · `vault/raw/2026-12-01/0033/cases/case-1124.md`
  - [ ] update `rule-skill-hi` — the close line of the sprint enters the Frontier only when no other Cases line does
  - [ ] update `estimate-hi-writes-frontier` — the Criterion replaced whole — the close line of the sprint comes onto the Frontier last
  - [ ] `uv run --project .guppi guppi render`: `.claude/skills/hi/SKILL.md`
  - [ ] 🔍 read `estimate-hi-writes-frontier`
- 🧩 **1124.2 — /sprint-close starts the merge of main when the branch lacks it** · `vault/raw/2026-12-01/0033/cases/case-1124.md`
  - [ ] update `rule-skill-sprint-close` — step 1 runs its commands in Bash and starts /merge-main in its session when the branch does not hold the main branch, and the close goes on in a later session
  - [ ] update `estimate-skill-sprint-close-leads-the-closing-session` — the Criterion replaced whole — on a branch that does not hold the main branch, /sprint-close starts /merge-main and the close waits for a later session
  - [ ] `uv run --project .guppi guppi render`: `.claude/skills/sprint-close/SKILL.md`
  - [ ] 🔍 read `estimate-skill-sprint-close-leads-the-closing-session`
- 🧩 **1124.3 — The opening Case of a sprint writes no merge line** · `vault/raw/2026-12-01/0033/cases/case-1124.md`
  - [ ] update `rule-skill-sprint-open` — the opening Case writes no merge line; /sprint-close starts the merge of the main branch
  - [ ] update `estimate-skill-sprint-open-merges-the-closed-sprint-branch` — the Criterion replaced whole — the opening Case writes no /merge-main line
  - [ ] `uv run --project .guppi guppi render`: `.claude/skills/sprint-open/SKILL.md`
  - [ ] 🔍 read `estimate-skill-sprint-open-merges-the-closed-sprint-branch`
- 🧩 **1124.4 — /merge-main runs at any time and from the close** · `vault/raw/2026-12-01/0033/cases/case-1124.md`
  - [ ] update `rule-skill-merge-main` — /merge-main runs at any time during the sprint and from /sprint-close; the merge Case takes a merge line out of the milestone only where one stands
  - [ ] update `estimate-skill-merge-main-joins-a-conflicted-page` — the Criterion replaced whole — /merge-main runs at any time and from /sprint-close, and the merge Case takes a merge line out only where one stands
  - [ ] `uv run --project .guppi guppi render`: `.claude/skills/merge-main/SKILL.md`
  - [ ] 🔍 read `estimate-skill-merge-main-joins-a-conflicted-page`

## Case 1123 — /merge-main takes the base from main on GitHub

> **context:**
> `/merge-main` lists the files that each side changed since the base, the last commit of `main` that the sprint branch holds. Step 3 of `rule-skill-merge-main` takes that base from `git merge-base HEAD origin/main`. Step 2 runs no `git fetch` before the merge Case is ratified, because `rule-default-mode` lets the agent write nothing before a Case, so the local `origin/main` goes stale. In session 2346 it still stood at the old `main`, while `main` on GitHub was the merge of the `plugin` branch itself. `vault/raw/2026-11-30/2346/merge.md` records it. The base came out as `a8ec5d49`, and the compare listed 300 files, the most GitHub lists. The parents of the `main` commit showed the true base, `973ea837`, which HEAD holds, and the compare from it printed 0 files. `lesson-merge-main-base-from-stale-origin-main` records this cause.
> The person chose four things. Step 3 walks back through the latest commits of `main` on GitHub, up to 100. It keeps each commit that HEAD holds and takes the newest of them by `git merge-base --independent`. When no commit is kept, or more than one is left, it stops. When the compare names 300 files, it stops too. The skill says that its commands run in the Bash tool. A new lasting Estimate checks this.
> The docs behind these steps: GitHub's List commits (https://docs.github.com/en/rest/commits/commits#list-commits) says that `sha` takes a SHA or a branch, `per_page` is at most 100 and each item holds `parents`; it does not state the order of the list, so the step does not rely on it. GitHub's Compare two commits (same page, #compare-two-commits) says that the list of files includes up to 300 changed files for the entire comparison. The git manual (https://git-scm.com/docs/git-merge-base) says that `--independent` lists the given commits that cannot be reached from any other, and that `--is-ancestor` exits 0 when the first commit is an ancestor and 1 when not, and with another non-zero status on an error. The gh manual (https://cli.github.com/manual/gh_api) says that `{owner}` and `{repo}` are filled from the repository of the current folder and that the method is `GET` with no parameters added, so each new call only reads. The PowerShell failure is the handoff observation that `vault/wiki/brief.md` holds under its Flags.
> Not run: the walk has not been run over the state of the repository. The one run of a part of it is the parents call in the 2346 `merge.md`. So the first task runs the walk in Work Mode before the render.
> The frame. `estimate-skill-merge-main-joins-a-conflicted-page` stands. Its Criterion promises the files since the last commit of `main` that the branch holds, which stays true, and its `－` line on a branch that already holds `origin/main` speaks of step 2, which this Case does not change. The new Estimate checks the base itself, since that Estimate is read only after a merge that leaves a conflicted page. A Grep of `{vault/wiki,.claude,.guppi/guppi}/**` for `rule-skill-merge-main|merge-main/SKILL|origin/main` printed 20 files. Besides the page, its Render, `vault/wiki/brief.md` and `vault/wiki/log.md`, they are: `.claude/skills/sprint-close/SKILL.md`, `.claude/skills/sprint-open/SKILL.md`, `vault/wiki/case-schema.md`, `vault/wiki/rules/rule-case-protocol.md`, `vault/wiki/rules/rule-plan-mode.md`, `vault/wiki/rules/rule-skill-sprint-close.md`, `vault/wiki/rules/rule-skill-sprint-open.md`, `vault/wiki/rules/rule-where-to-stop.md`, `vault/wiki/where-to-stop.md`, the lesson page and six Estimates: `estimate-skill-merge-main-joins-a-conflicted-page`, which stands as said above, `estimate-clean-branch-pages-name-no-fixed-main-branch`, `estimate-clean-branch-refuses-a-draft-core-page`, `estimate-guppi-repository-stops-in-the-merge-tasks`, `estimate-skill-sprint-open-merges-the-closed-sprint-branch`, `estimate-skill-sprint-close-leads-the-closing-session`. Of these, a Grep of `vault/wiki/rules`, `vault/wiki/where-to-stop.md`, `vault/wiki/case-schema.md` and `.claude` for `merge-base|<base>|step 3|300` printed `merge-base` only in the merge-main page and skill and in step 1 of `rule-skill-sprint-close` and its skill. That step checks whether the branch holds `main` by `--is-ancestor`, a different moment, and stands. It writes `gh api repos/{owner}/{repo}/...` too, but its shell is left to a later Case, since the item names only `/merge-main`. `estimate-clean-branch-pages-name-no-fixed-main-branch` fails on `main` written as a branch name in the clean version. `estimate-clean-branch-refuses-a-draft-core-page` says that `rule-skill-merge-main` carries no `core`, so the clean version does not hold the new text. A Grep of `.guppi` for `merge-main|merge_main` printed only a docstring of `.guppi/guppi/gitstate.py`, which speaks of the main branch of a sprint and stands. No test reads `.claude/skills/merge-main/SKILL.md` by name. The session holds no ledger yet. The lesson stands in the ledger of session 2346, so no `{addresses:...}` mark is written (case 284.2). No page is created without a `ref`, and a Glob `vault/**/*merge-main-takes*` printed nothing, so the new slug is free. The check of this file named more files that name `rule-skill-merge-main`, `/merge-main` or a `SKILL.md`. `rule-plan-mode` names the page only as its child, and stands. `estimate-guppi-repository-stops-in-the-merge-tasks` speaks of the merge tasks of Work Mode, not step 3, and stands. The sprint pages, `rule-where-to-stop`, `where-to-stop.md` and `.claude/skills/pr-review/SKILL.md` speak of the merge line, the stops of Work Mode and pull requests, and stand. The other files name some other `SKILL.md` and speak of other skills. `vault/raw/2026-12-01/0033/cases/case-1124.md` names `rule-skill-merge-main` too. Case 1124 is built at the same time as this Case, so this build reads none of its files. Its text is to be read beside this Case once its build has ended. The Case is whole: one promise, the base, with the stops and the shell as parts of the same step.

> **problem:**
> Step 3 of `/merge-main` takes the base from a local copy of `main` that no fetch keeps up to date. When `main` has moved on, the file lists start from a wrong commit and can show every file of the branch as changed on both sides.

> **recommend:**
> - **Where step 3 takes the base**
>   - Recommended: (b) a walk back through main's history on GitHub: keep each listed commit the branch holds, take the newest by `git merge-base --independent`, stop when none or more than one is left.
>   - Answer: (b), as recommended.
> - **Which shell the commands run in**
>   - Recommended: (a) one sentence in the skill: its commands run in the Bash tool.
>   - Answer: (a), as recommended.
> - **What step 3 does when the file list is cut**
>   - Recommended: (a) stop at 300: write into `merge.md` that the list may be cut, build no Case and tell the person.
>   - Answer: (a), as recommended.
> - **How the fix is checked**
>   - Recommended: (b) a new lasting check of the rule, read by hand after the next `/merge-main`.
>   - Answer: (b), as recommended.

> **given:**
> `rule-skill-merge-main`: the rule of `/merge-main`, whose step 3 changes.
> **＋** `.claude/skills/merge-main/SKILL.md`: the skill rendered from it.
> **＋** `estimate-skill-merge-main-takes-the-base-from-github`: the new check of the base.
> **＋** `rule-default-mode`: the agent writes nothing before a Case.
> **＋** `origin/main`: the local copy of `main` that step 3 no longer reads.
> **＋** `raw/<date>/<hi HHMM>/merge.md`: the file into which step 3 writes its output.

> **when:**
> The main agent runs step 3 of `.claude/skills/merge-main/SKILL.md`, rendered from `rule-skill-merge-main`, at `/merge-main`, after step 2 read the commit of `main` on GitHub.

> **then:**
> The main agent takes the base from the latest commits of `main` that `gh api` lists on GitHub: the newest of them that the branch holds.
> **＋** The main agent does not read the local `origin/main` for the base.
> **＋** The file lists written into `raw/<date>/<hi HHMM>/merge.md` start from that base.
> **＋** The main agent runs the commands of the skill in the Bash tool.
> **－** When the branch holds no listed commit, or more than one newest commit is left, the main agent writes that into `merge.md`, builds no Case and tells the person.
> **－** When the compare of GitHub names 300 files, the main agent writes into `merge.md` that the list may be cut, builds no Case and tells the person.
> **－** Before the merge Case is ratified, nothing is written into `.git` and no `git fetch` runs.

```then
create:
- slug: estimate-skill-merge-main-takes-the-base-from-github
  ref: rule-skill-merge-main
  kind: QA
  purpose: Whether /merge-main takes the base of its file lists from the commits of main on GitHub that the branch holds, not from the local origin/main, and stops on a cut list
  method: 'by hand, after the next /merge-main: its raw/<date>/<hi HHMM>/merge.md, the commands it records and the Render of rule-skill-merge-main read against the Criterion'
  tags:
  - git
  - workflow
update:
- slug: rule-skill-merge-main
  replace:
  - old: The merge Case is the one Case of this session (case 790).
    new: 'The merge Case is the one Case of this session (case 790). Run each command of this skill in the Bash tool: `gh api` fills `{owner}` and `{repo}` from the repository, while PowerShell reads the braces as a script block (as set in case 1123).'
  - old: 3. `git merge-base HEAD origin/main` prints `<base>`, the last commit of `main` that the branch holds.
    new: '3. `gh api "repos/{owner}/{repo}/commits?sha=<hash>&per_page=100" --jq ''.[].sha''` lists the latest commits of `main` on GitHub, up to 100; the local `origin/main` is not read, since no fetch keeps it up to date (as set in case 1123). Keep each listed commit for which `git merge-base --is-ancestor <commit> HEAD` exits 0, and run `git merge-base --independent` on the kept commits: the one commit it prints is `<base>`, the last commit of `main` that the branch holds. When no listed commit is kept, or `git merge-base --independent` prints more than one commit, write that output into `raw/<date>/<hi HHMM>/merge.md`, build no Case, and tell the person.'
  - old: Write the output of these commands, as they printed it, into `raw/<date>/<hi HHMM>/merge.md`. Under it,
    new: 'Write the output of these commands, as they printed it, into `raw/<date>/<hi HHMM>/merge.md`. When the compare names 300 files, the most that GitHub lists, the list may be cut: write that into `merge.md`, build no Case, and tell the person (as set in case 1123). Under it,'
  change: step 3 takes the base from the commits of main on GitHub, not the local origin/main, stops on a cut file list, and the commands run in Bash
```

```tasks
- [x] by hand, in Bash, before the render: run the walk of the new step 3 over the commit of `main` on GitHub and HEAD, and read that it prints one base that HEAD holds; output that differs stops Work Mode.
- [ ] update `rule-skill-merge-main`
- [ ] create `estimate-skill-merge-main-takes-the-base-from-github`
- [ ] `uv run --project .guppi guppi render`: `.claude/skills/merge-main/SKILL.md`
- [ ] read `estimate-skill-merge-main-takes-the-base-from-github`
```

## Case 1124 — The close of a sprint comes last, and the merge of main is a step of the close

> **context:**
> Today `/sprint-open` writes the close line as the last item of the last milestone of the sprint page and, where the project holds `/merge-main`, a merge line just before it. At `/hi` the Frontier takes each item of the current milestone, each line of the brief's Next session, the readings and lessons of the Tail and each item the person adds, so the close line can stand beside other work. In this session it stood as C1 beside C2, a line of the brief, and in sprint `plugin` the merge of `main` ran as a milestone item in session 2346 (case 1122) before a later change to the branch (case 1123). The person chose three things. The close line enters the Frontier only when no other line enters `## Cases`; the lines under `## Work` and `## Ask` do not hold it back, and the person may still type `/sprint-close`. The merge is no milestone item: when the branch does not hold the main branch on GitHub, `/sprint-close` starts `/merge-main` in its session, the merge Case is the one Case of that session, and the close goes on in a later session from the same line. `/merge-main` stays a command the person may type at any time during the sprint.
> The Case splits by promise into four sub-cases, a choice of form. 1124.1 changes the Frontier step of `rule-skill-hi` and replaces the Criterion of `estimate-hi-writes-frontier`, whose `+` line on the kinds of items names the items of the current milestone and so speaks of the close line; its `method` already reads the new Render in the Spec at Retro, so it stands, and the page has no `purpose` field. 1124.2 changes step 1 and the opening paragraph of `rule-skill-sprint-close` and replaces the Criterion of `estimate-skill-sprint-close-leads-the-closing-session`, whose first line says that the skill tells the person to bring the branch up in a session of its own; its `purpose` says the skill refuses on such a branch and its `method` reads only the rendered file, so both are set anew, the `method` in the form the Estimates of `rule-skill-sprint-open` use. 1124.3 takes the merge line out of step 3 of `rule-skill-sprint-open` and replaces the Criterion and the `purpose` of `estimate-skill-sprint-open-merges-the-closed-sprint-branch`, which promise that line. 1124.4 changes the timing words of `rule-skill-merge-main` and the `update` of the sprint page that its merge Case writes, which now adds the merge to `## Closed` and takes out a merge line only where an older sprint page holds one; it replaces the Criterion of `estimate-skill-merge-main-joins-a-conflicted-page`, whose `+` line says the merge Case takes the merge line out of the milestone.
> The frame. Case 1123 of this session changes `rule-skill-merge-main` too: its pairs take step 3 and the sentence `The merge Case is the one Case of this session (case 790).`, and the pairs of 1124.4 take the Purpose sentence on the timing, the `description`, the sentence before that one and a sub-point of step 4, so no anchor is shared and the two texts do not contradict each other. A Grep of `{vault/wiki,.claude,.guppi/guppi,.guppi/tests}/**` for `merge line|/merge-main|merge-main/SKILL|rule-skill-merge-main` printed 34 files. Besides the four pages, their skills, their Estimates and the files of `brief.md`, `backlog.md`, `sprint.md` and `log.md`, the hits stand. `entity-sprint-plugin` and its one-off Estimates `estimate-sprint-plugin-plugin-milestone-holds-the-merge-and-the-close`, `estimate-sprint-plugin-merge-line-is-closed` and `estimate-sprint-plugin-branch-holds-the-merge-of-main` record the merge of case 1122; each has `once: true` and has passed, so no `update` is given to them (case 1063.1), and the milestone The plugin already holds only the close line. `rule-skill-pr-review`, its Estimate, `rule-where-to-stop`, `where-to-stop.md` and `estimate-guppi-repository-stops-in-the-merge-tasks` speak of the merge Case and its tasks, which do not change. `case-schema.md` and `rule-case-protocol` name `/merge-main` only as a writer of a Criterion. `rule-page-generation`, `rule-vault-layout`, `rule-documentation`, `rule-git-context`, `entity-glossary` and `rule-plan-mode` name it only in History lines or as a child, `estimate-clean-branch-refuses-a-draft-core-page` names the page for its `core`, `estimate-sprint-plugin-skills-name-the-main-branch-by-its-setting` names `/merge-main` and `estimate-sprint-close-runs-in-the-librarian-run` a merge line only in a Result, the lesson `lesson-merge-main-base-from-stale-origin-main` is Case 1123's, and the docstring of `.guppi/guppi/gitstate.py` says only that a sprint branch takes the main branch by its merge Case, which stays true. `vault/wiki/orchestration.md`, rendered from `rule-orchestration`, says that the person's pick of the close line ratifies the defer of each other open Cases line; that sentence stands, since step 2 of `/sprint-close` still puts off a line the person adds after the Frontier is shown or a line that stands when the person types the command. `estimate-skill-sprint-open-asks-the-opening-questions` names only the close line, and `estimate-sprint-plugin-close-steps-run-from-the-line` only the steps run from that line, so both stand. No code of `.guppi/guppi/` judges the Frontier against the milestones: a Grep of `frontier*`, `prespec*` and `brief*` there for `sprint\.md|sprint_items|current milestone` printed nothing. Of the tests, `test_the_shipped_pages_name_no_fixed_main_branch` of `.guppi/tests/test_ship.py` reads the live pages that `ship.plan` gives through `fixed_main_places` and fails on `main` written as a fixed branch name; the new texts of `rule-skill-hi`, `rule-skill-sprint-close`, `rule-skill-sprint-open` and their Estimates name the main branch only as `{{main_branch}}` or `<main>`, and the new texts of `rule-skill-merge-main` and its Estimate write `main` as their present text does, a page that `estimate-clean-branch-refuses-a-draft-core-page` says carries no `core`. A Grep of `.guppi/tests` for `sprint-close/SKILL|sprint-open/SKILL|merge-main/SKILL|skills/hi|rule-skill-hi|rule-skill-sprint-close|rule-skill-sprint-open|rule-skill-merge-main|estimate-hi-writes-frontier|estimate-skill-sprint` printed `test_frontierguard.py`, `test_guard.py`, `test_ledger.py`, `test_lint.py`, `test_prespec.py`, `test_ratified.py`, `test_ship.py` and `test_sprint.py`; besides the test of `test_ship.py` above, their hits use a page written under a temporary folder, a path string or a comment. The check of this file named more files that name these pages or skills. The Frontier Estimates of `rule-orchestration` and `rule-skill-hi` (the signs, the closing of a line, the reply after the opening Case, the readings and the conserved Spec of `/hi`), `rule-frontier-hook`, `insight-frontier-line-closed-by-the-case-built-on-its-item` and `lesson-hi-brief-line-judged-apart-from-a-broad-milestone-line` speak of how a line is shown or closed, not of which items enter, and stand. The row of the Frontier in `glossary.md` and `entity-glossary` names its three lists, which stay. `rule-brief` names `/sprint-close` as the moment of a reading of the sprint page, `rule-session` names `rule-skill-sprint-close` in History, `estimate-sprint-plugin-readings-due-taken-before-the-close` has passed with `once: true`, the Estimates of `rule-sprint-close` speak of what the close moves, and `.claude/agents/librarian-guppi.md` runs the close line of the Spec, so all stand. `.claude/skills/hi/SKILL.md` and the other `SKILL.md` files are rendered from their pages, and the rest name some other `SKILL.md` or `/hi` for other steps. The then lines of 1124.4 change three lines of the Criterion of `estimate-skill-merge-main-joins-a-conflicted-page` on purpose: its `when`, its line on the `update` of the sprint page, and its `－` line on a branch that already holds `main`, which now names the commit of `main` on GitHub. The then lines that the check finds alike across 1124.2, 1124.3 and 1124.4 belong to three different Estimates, each a promise of its own skill: the close, the opening of a sprint and the merge. The findings of `/pre-spec` changed four things. 1124.4 names the commit of `main` on GitHub, not `origin/main`, in the new Render sentence and in the `－` line of its Criterion, since Case 1123 has step 3 read no local `origin/main`. Case 1123 was built again for a count in its `context`, and its finished file `vault/raw/2026-12-01/0033/cases/case-1123.md` was read beside this Case. Its three pairs on `rule-skill-merge-main` take the sentence `The merge Case is the one Case of this session (case 790).`, step 3 and the sentence that writes `merge.md`; the four pairs of 1124.4 take other text, so no anchor overlaps, though the new intro sentence of 1124.4 stands just before the first of them on the same line. The new step 3 of Case 1123 reads no local `origin/main`, and 1124.4 now names only the commit of `main` on GitHub. The `context` of Case 1123 says that the `－` line of `estimate-skill-merge-main-joins-a-conflicted-page` on `origin/main` stands; 1124.4 rewords that line to the commit of `main` on GitHub, which is what step 2 checks, so the two do not clash, and that `context` needs no change. Case 1123 also leaves the shell of step 1 of `rule-skill-sprint-close` to a later Case, which 1124.2 is. 1124.2 has step 1 run its commands in the Bash tool, in the same sentence that Case 1123 adds to `rule-skill-merge-main`, with its own case in the bracket, as the person chose for `/merge-main` in Case 1123; the Flags of `vault/wiki/brief.md` record that `gh api repos/{owner}/{repo}/...` fails in PowerShell, as the braces are read as a script block. 1124.2 also words the failure of `gh api` so that it starts no other skill. 1124.1 gives the reason of the new clause as every other line of `## Cases`, as its Criterion does. 1124.3 carries the four `－` lines of the old Criterion that step 4 of `rule-skill-sprint-open` still promises. The session's ledger holds no `error` lesson, so no `{addresses:...}` mark is written. No page is created.

> **problem:**
> The close line of a sprint can stand on the Frontier beside other work, and the merge of `main` is a milestone item that can run long before the last change of the sprint. The close should come only after every other item, and the merge should come inside the close, after the last work.

> **recommend:**
> - **Which open items keep the close line off the Frontier**
>   - Recommended: (b) every other line under `## Cases` of the Frontier; lines under `## Work` and `## Ask` do not hold it back, and the person may still type `/sprint-close`.
>   - Answer: (b), as recommended.
> - **Where the merge runs once it is a step of the close**
>   - Recommended: (a) two sessions, both from the close line: the first runs the merge Case alone when the branch does not hold `main`, and the close goes on in a later session.
>   - Answer: (a), as recommended.
> - **Whether you can still type `/merge-main` in the middle of a sprint**
>   - Recommended: (a) yes, at any time; the close checks the branch again.
>   - Answer: (a), as recommended.

### Case 1124.1 — The close line comes onto the Frontier last

> **given:**
> `rule-skill-hi`: the rule of `/hi`, whose Frontier step changes.
> **＋** `.claude/skills/hi/SKILL.md`: the skill rendered from it.
> **＋** `estimate-hi-writes-frontier`: its Criterion is replaced whole.
> **＋** `vault/wiki/sprint.md`, `vault/wiki/brief.md` and `vault/wiki/backlog.md`: the files the Frontier is assembled from.
> **＋** `raw/<date>/<hi HHMM>/frontier.md` and `raw/<date>/<hi HHMM>/cases/case-<N>.md`: the Frontier file and the case file of an opening Case.
> **＋** `vault/wiki/orchestration.md`: the signs and the closing of the lines.
> **＋** `rule-skill-sprint-close`, `/sprint-close`, `/sprint-open` and `/pre-spec`: the skills that start from or read the Frontier.
> **＋** `entity-sprint-<id>`: the live sprint page, whose milestones hold the close line.

> **when:**
> The person invokes `/hi` of `rule-skill-hi`. The agent assembles the Frontier from `vault/wiki/sprint.md`, `vault/wiki/brief.md`, `vault/wiki/backlog.md`, the output of the skill's commands and, in the session that opens a sprint, the case file `raw/<date>/<hi HHMM>/cases/case-<N>.md` of the opening Case, and closes its lines in Plan Mode.

> **then:**
> The Frontier is written to `raw/<date>/<hi HHMM>/frontier.md` in the lists `## Cases`, with lines `- [ ] C<n> — <title> · <source>`, `## Work`, with lines `- [ ] W<n> — <title> · <source>`, and `## Ask`, with lines `` - [ ] A<n> — `<slug>` — <question> · brief ``. The title of a line of the current milestone or of the backlog opens with the slug of each of its pages in a code span.
> **＋** The kind comes from the source. Cases: first, when the first line of the `Cases` of the brief's Next session opens with `open the next sprint`, that line, closed `[x] … · case N` by the opening Case of `/sprint-open`; then, on a plan branch, the unfinished plan and each conserved Spec of `vault/wiki/backlog.md`, with the source `backlog`; then the items of the current milestone of `vault/wiki/sprint.md`, or, while that opening line stands, the items of the first milestone that the `create` of `entity-sprint-<id>` writes under `## Milestones` in the case file of the opening Case, with the source `sprint`; the `Cases` list of the brief's Next session; a hand edit shown by `Render:`; a `failed` reading or a lesson of the ledger's Tail; an item the person adds. Work: the `Work` list of the brief's Next session; a dirty tree by `git status`. Ask: the `Ask the person` list of the brief's Next session.
> **＋** A line of the `Cases` of the brief's Next session that names the same item as a line of the current milestone makes no line of its own. The milestone line stands as the sprint page, or the opening Case, gives it, with the source `sprint` alone. A line of that list, or an item the person adds, that names an item of a later milestone of `vault/wiki/sprint.md` is a line of its own with the source `sprint`, its title as its source gives it, and put off it closes `[-] … · sprint · defer`. The agent judges the sameness and the milestone by meaning, with no page opened.
> **＋** The other items of the backlog are not lines. `## Cases` ends with the line `Backlog: N items`, where N is the count in `vault/wiki/backlog.md`. Under a Cases line, an indented line `- near` names by slug each backlog item whose `purpose` is near that line in meaning. The agent judges this from the loaded file, with no `ask-guppi`. An item the person brings onto the Frontier becomes a Cases line with the source `backlog`.
> **＋** A line closes by appending the closer and keeping the source. An item ended closes `[x] … · case N` when a decision line of Case N ends it, as `vault/wiki/orchestration.md` sets it, or `[x] … · work` when done with no decision. A line of the sprint page left for a later session closes `[-] … · sprint · defer`. An item of the backlog left as it stands closes `[-] … · backlog · kept`. A decision of any other source put off closes `[-] … · defer case N`. An item closed `defer` or `kept` gets no short Case and no ledger line of its own, but for the short Case of a take-back of a ratified Case, as `vault/wiki/orchestration.md` sets it. A Case built on that item and ratified keeps its decision lines, and a sprint item never closes `· defer case N`.
> **＋** Only the current milestone gives items. A later milestone and Closed give none; a line of the brief or an item the person adds that names an item of a later milestone stands as above. The sprint page's Backlog reaches the Frontier only through the backlog. A decision line of the Tail is not an item.
> **＋** When the first reply of `/hi` shows the Frontier, the Cases are shown as a checklist. Each line stands in the form `raw/<date>/<hi HHMM>/frontier.md` holds it, with its detail on an indented line under it and the `- near` line under that, and the line `Backlog: N items` comes last. Each line of the three lists that the reply shows, a closed line included, stands after its box with the sign that `vault/wiki/orchestration.md` sets for its kind. The Work is shown as one block. Only Cases are cut into sub-cases. A `W` that turns out to need a decision closes `· case N`, and a `C` that needs none closes `· work`.
> **－** The close line of the sprint, the line that names `/sprint-close`, whether the current milestone or a line of the `Cases` of the brief's Next session gives it, is no Cases line while another line enters `## Cases` at the assembly; the line `Backlog: N items` and the lines under `## Work` and `## Ask` do not hold it back.
> **－** `raw/<date>/<hi HHMM>/frontier.md` holds no sign: each sign stands only in the reply.
> **－** While the first line of the `Cases` of the brief's Next session opens with `open the next sprint`, no conserved Spec and no item of `vault/wiki/sprint.md` is a Cases line, and each conserved Spec stays in `vault/wiki/backlog.md`.
> **－** At `/hi` no Case stands in the chat as a bold line, and no Case has its detail as a paragraph.
> **－** `/pre-spec` finds an open line under `## Cases`. A `W` or an `A` line stands open until its work is done and closes `· work` where that work is done: at `/hi`, in Work Mode or at Retro. Claude Code's plan mode does not stop the agent from writing `raw/<date>/<hi HHMM>/frontier.md`.

```then
update:
- slug: rule-skill-hi
  replace:
  - old: and none of a later milestone, of the Backlog or of Closed (case 229.3);
    new: 'and none of a later milestone, of the Backlog or of Closed (case 229.3), but for the close line of the sprint, the line that names `/sprint-close`, whether the milestone or a line of the brief gives it: it enters only when no other line enters `## Cases` at this assembly, the line `Backlog: N items` and the lines under `## Work` and `## Ask` aside, so that the close comes only after every other line of `## Cases` is closed, while the person may still type `/sprint-close` (as set in case 1124.1);'
  change: the close line of the sprint enters the Frontier only when no other Cases line does
- slug: estimate-hi-writes-frontier
  set:
    status: pending
  change: the Criterion replaced whole — the close line of the sprint comes onto the Frontier last
```

```tasks
- [ ] update `rule-skill-hi`
- [ ] update `estimate-hi-writes-frontier`
- [ ] `uv run --project .guppi guppi render`: `.claude/skills/hi/SKILL.md`
- [ ] read `estimate-hi-writes-frontier`
```

### Case 1124.2 — /sprint-close starts the merge of main when the branch lacks it

> **given:**
> `rule-skill-sprint-close`: the rule of `/sprint-close`, whose step 1 and opening paragraph change.
> **＋** `.claude/skills/sprint-close/SKILL.md`: the skill rendered from it.
> **＋** `estimate-skill-sprint-close-leads-the-closing-session`: its Criterion, `purpose` and `method` are set anew.
> **＋** `.claude/skills/merge-main/SKILL.md`: the skill that step 1 starts.
> **＋** `.claude/skills/sprint-open/SKILL.md`: the skill whose opening Case merges the closed branch.
> **＋** `guppi.toml` and `gh api repos/{owner}/{repo}/commits/<main> --jq .sha`: the name of the main branch and its commit on GitHub.
> **＋** `vault/wiki/orchestration.md`: the paragraph on the two sprint skills and the moments of a short-form defer.
> **＋** `.claude/agents/librarian-guppi.md`: the run of the close line.

> **when:**
> The person takes up on the Frontier the line of the sprint that names `/sprint-close`, and the main agent starts the skill `/sprint-close` of `.claude/skills/sprint-close/SKILL.md`, rendered from `rule-skill-sprint-close`, on `PreToolUse Skill`, or the person types `/sprint-close` on `UserPromptSubmit`.

> **then:**
> Writing nothing into `.git`, the main agent first runs, in the Bash tool as each command of the skill, `gh api repos/{owner}/{repo}/commits/<main> --jq .sha`, `<main>` the main branch, the name that the key `main_branch` of `guppi.toml` sets, which prints `<hash>`, and `git merge-base --is-ancestor <hash> HEAD`. When `gh api` fails, it shows the output, closes the close line `[-] … · sprint · defer`, and the skill stops.
> **＋** When the second exits other than 0, the main agent closes the close line `[-] … · sprint · defer` and the skill stops; the close line stays on the sprint page for a later session.
> **＋** In that case, where `.claude/skills/merge-main/SKILL.md` stands and the session's ledger holds no decision line other than a `defer`, the main agent starts `/merge-main` of that file in the same session, and its merge Case is the one Case of the session; otherwise it tells the person to bring the branch up to `<main>` first, in a session of its own.
> **＋** When the branch holds `<main>` and the session's ledger holds a decision line other than a `defer`, the main agent closes the close line `[-] … · sprint · defer`, tells the person that the close needs a session of its own, and the skill stops.
> **＋** Otherwise the main agent closes each other open line under `## Cases` of `frontier.md` by the closer of its source put off, the person's pick of the close line standing as the words that ratify each short-form defer, leaves the lines under `## Work` and `## Ask` open, and shows the Frontier.
> **＋** It sorts the Estimates that stand `pending` or `failed` into groups by the kind of moment their `method` names and dispatches `case-guppi` for the closing Case with the groups in the prompt, and the closing Case names the groups in its `context`, holds one `by hand` task per moment that Work Mode sets up and one `read` line per Estimate, and holds the task line `uv run --project .guppi guppi sprint-close --sprint <id> --apply` with the person's choice for each Estimate still unread.
> **＋** Work Mode takes each reading whose moment came and neither runs nor ticks the close line; the librarian runs it, as `.claude/agents/librarian-guppi.md` sets it.
> **＋** `vault/wiki/orchestration.md` holds no paragraph on the closing session, names the two skills in one sentence, and counts the start of `/sprint-close` among the moments of a short-form defer.
> **－** In a session where the close goes on, besides the closing Case the session ratifies only the Cases that prepare its readings.
> **－** The closing Case holds no task line for the merge of the sprint's branch into `<main>`: the opening Case of the next sprint holds the merge, as `.claude/skills/sprint-open/SKILL.md` sets it.

```then
update:
- slug: rule-skill-sprint-close
  replace:
  - old: Its Plan Mode holds only the closing Case and the Cases that prepare its readings, so that all of its decisions belong to the sprint it closes.
    new: Its Plan Mode holds only the closing Case and the Cases that prepare its readings, so that all of its decisions belong to the sprint it closes; where the branch does not hold `{{main_branch}}`, step 1 starts `/merge-main` instead, and the close waits for a later session (as set in case 1124.2).
  - old: 'When `git merge-base --is-ancestor <hash> HEAD` exits other than 0, the branch does not hold `{{main_branch}}`, and this session cannot close the sprint: close the line of the close in `frontier.md` as `[-] … · sprint · defer`, tell the person to bring the branch up to `{{main_branch}}` first, in a session of its own, by `/merge-main` where `.claude/skills/merge-main/SKILL.md` stands, and stop the skill here (as set in case 791).'
    new: 'When `git merge-base --is-ancestor <hash> HEAD` exits other than 0, the branch does not hold `{{main_branch}}`, and the merge of `{{main_branch}}` comes first, after the last work of the sprint: close the line of the close in `frontier.md` as `[-] … · sprint · defer`; where `.claude/skills/merge-main/SKILL.md` stands and the session''s `raw/<date>/<hi HHMM>/ledger.md` holds no decision line other than a `defer`, start `/merge-main` in this session, whose merge Case is the one Case of the session; otherwise tell the person to bring the branch up to `{{main_branch}}` first, in a session of its own, by `/merge-main` where that file stands. Stop the skill here: the close line stays on the sprint page, and a later session closes the sprint from it (as set in cases 791 and 1124.2).'
  - old: '1. Write nothing into `.git`, so run no `git fetch`:'
    new: '1. Run each command of this skill in the Bash tool: `gh api` fills `{owner}` and `{repo}` from the repository, while PowerShell reads the braces as a script block (as set in case 1124.2). Write nothing into `.git`, so run no `git fetch`:'
  - old: When `gh api` fails, show its output, close the line the same way and stop the skill here.
    new: When `gh api` fails, show its output, close the line of the close in `frontier.md` as `[-] … · sprint · defer`, start no other skill, and stop the skill here (as set in case 1124.2).
  change: step 1 runs its commands in Bash and starts /merge-main in its session when the branch does not hold the main branch, and the close goes on in a later session
- slug: estimate-skill-sprint-close-leads-the-closing-session
  set:
    status: pending
    purpose: Whether /sprint-close runs its commands in Bash, stops when gh api fails, on a branch that does not hold the main branch on GitHub starts /merge-main in its session where the project holds that skill and leaves the close for a later session, stops in a session that ratified another Case, and otherwise puts off the other Cases lines, sorts the readings and has the closing Case built with the close line, while orchestration.md no longer holds the steps of the closing session
    method: 'by hand: the Render of rule-skill-sprint-close, in .claude/skills/sprint-close/SKILL.md or, before the render writes that file, in the Spec that changes it, and vault/wiki/orchestration.md read against the Criterion'
  change: the Criterion replaced whole — on a branch that does not hold the main branch, /sprint-close starts /merge-main and the close waits for a later session
```

```tasks
- [ ] update `rule-skill-sprint-close`
- [ ] update `estimate-skill-sprint-close-leads-the-closing-session`
- [ ] `uv run --project .guppi guppi render`: `.claude/skills/sprint-close/SKILL.md`
- [ ] read `estimate-skill-sprint-close-leads-the-closing-session`
```

### Case 1124.3 — The opening Case of a sprint writes no merge line

> **given:**
> `rule-skill-sprint-open`: the rule of `/sprint-open`, whose step 3 changes.
> **＋** `.claude/skills/sprint-open/SKILL.md`: the skill rendered from it.
> **＋** `estimate-skill-sprint-open-merges-the-closed-sprint-branch`: its Criterion and `purpose` are set anew.
> **＋** `.claude/skills/merge-main/SKILL.md` and `.claude/skills/sprint-close/SKILL.md`: the merge and the close that start it.
> **＋** `.claude/skills/hi/SKILL.md`: the `Branch:` line the prompt names.
> **＋** `.claude/skills/pr-review/SKILL.md`: the review of another author's pull request.
> **＋** `vault/wiki/where-to-stop.md` and `raw/<date>/<hi HHMM>/spec.md`: the stops of Work Mode and the Spec it runs.
> **＋** `guppi.toml`, `entity-sprint-<id>` and `git merge --ff-only origin/<main>`: the name of the main branch, the new sprint page and the move of the local main branch.

> **when:**
> The main agent starts `/sprint-open` of `.claude/skills/sprint-open/SKILL.md`, rendered from `rule-skill-sprint-open`, and dispatches `case-guppi` for the opening Case of the next sprint; Work Mode then runs the tasks of `raw/<date>/<hi HHMM>/spec.md`.

> **then:**
> The prompt of the call names the branch that `/hi` printed under `Branch:` from `.claude/skills/hi/SKILL.md`, and whether the person is the owner of the repository: the login that `gh api user --jq .login` prints is the one that `gh repo view --json owner --jq .owner.login` prints.
> **＋** In these lines `<main>` is the main branch, the name that the key `main_branch` of `guppi.toml` sets.
> **＋** The opening Case writes the line ``- the close of `<id>` — `/sprint-close`, a session of its own`` as the last item of the last milestone of `entity-sprint-<id>`.
> **＋** When that branch is not `<main>` and the person is the owner, the opening Case holds as its first tasks, in this order, one task that opens with `stop:` and runs `git push -u origin <branch>`, `gh pr create --base <main> --fill`, `gh pr checks <branch> --watch` and `gh pr merge <branch> --merge`; then `git fetch origin`, `git switch <main>`, `git merge --ff-only origin/<main>`, `git switch -c <id>` and `git branch -d <branch>`, `<id>` the id of the new sprint.
> **＋** When that branch is not `<main>` and the person is not the owner, the opening Case holds as its first tasks one task that opens with `stop:` and runs `git push -u origin <branch>` and, when `gh pr view <branch>` shows no open pull request, `gh pr create --base <main> --fill`; then `git switch -c <id>` and `git branch -d <branch>`, so that the branch `<id>` starts from the closed branch and keeps its work until the owner merges it, by `/pr-review` where the project holds `.claude/skills/pr-review/SKILL.md`.
> **＋** When that branch is `<main>`, the opening Case holds as its first task line one line that runs `git switch -c <id>`, which opens with no `stop:`.
> **＋** Work Mode runs these tasks before any other task of the Spec, stops before the task that opens with `stop:`, on the fourth condition of `vault/wiki/where-to-stop.md`, runs it after the person's word, and runs the rest of the Spec on the branch `<id>`.
> **－** The opening Case writes no line that names `/merge-main`: `/sprint-close` of `.claude/skills/sprint-close/SKILL.md` starts the merge of `<main>` into the branch when the branch does not hold it.
> **－** The owner's pull request is merged only after its checks pass, with a merge commit and never with `--admin`, and no Case reviews it: each of its changes was ratified in its own session.
> **－** The opening Case does not merge `<main>` into the closed branch.
> **－** When a `git` or `gh` command of these tasks refuses, among them `gh pr checks --watch` on a red check and `gh pr merge` on a pull request that cannot be merged, the agent stops on the sixth condition of `vault/wiki/where-to-stop.md`, shows what stopped it, and goes on from where it stopped after the person's answer.
> **－** When that branch is `<main>`, the opening Case holds no merge or deletion task.
> **－** The opening Case puts no question on the merge or the branch to the person.

```then
update:
- slug: rule-skill-sprint-open
  replace:
  - old: Where `.claude/skills/merge-main/SKILL.md` stands in the project, write that the opening Case puts the line ``- the merge of `{{main_branch}}` into `<id>` — `/merge-main`, a session of its own`` just before the close line, so that `/merge-main` runs before the close (as set in case 789.1).
    new: 'The opening Case writes no line for the merge of `{{main_branch}}` into the branch of the sprint: `/sprint-close` starts `/merge-main`, where the project holds `.claude/skills/merge-main/SKILL.md`, when the branch does not hold `{{main_branch}}` after the last work of the sprint (as set in case 1124.3).'
  change: the opening Case writes no merge line; /sprint-close starts the merge of the main branch
- slug: estimate-skill-sprint-open-merges-the-closed-sprint-branch
  set:
    status: pending
    purpose: Whether /sprint-open has the opening Case write the close line last, with no /merge-main line, push the closed sprint's branch and open its pull request into the main branch after the person's word, merge it with a merge commit after its checks pass when the person is the owner, and move the work to a branch named by the new sprint, as the first tasks of Work Mode, with a stop on a refusal, and on the main branch make that branch by one first task with no stop
  change: the Criterion replaced whole — the opening Case writes no /merge-main line
```

```tasks
- [ ] update `rule-skill-sprint-open`
- [ ] update `estimate-skill-sprint-open-merges-the-closed-sprint-branch`
- [ ] `uv run --project .guppi guppi render`: `.claude/skills/sprint-open/SKILL.md`
- [ ] read `estimate-skill-sprint-open-merges-the-closed-sprint-branch`
```

### Case 1124.4 — /merge-main runs at any time and from the close

> **given:**
> `rule-skill-merge-main`: the rule of `/merge-main`, whose timing words and merge Case change.
> **＋** `.claude/skills/merge-main/SKILL.md`: the skill rendered from it.
> **＋** `estimate-skill-merge-main-joins-a-conflicted-page`: its Criterion is replaced whole.
> **＋** `.claude/skills/sprint-close/SKILL.md` and `entity-sprint-<id>`: the skill that starts `/merge-main` and the sprint page the merge Case updates.
> **＋** `raw/<date>/<hi HHMM>/merge.md` and `raw/<date>/<hi HHMM>/spec.md`: the files of the merge session.
> **＋** `vault/wiki/sprint.md`, `vault/wiki/brief.md`, `vault/wiki/glossary.md`, `vault/wiki/log.md`, `vault/wiki/tags.md` and `.gitattributes`: the files a merge writes again or git joins.
> **＋** `rule-page-generation`, `rule-vault-layout`, `rule-documentation`, `entity-glossary` and `.claude/agents/librarian-guppi.md`: the texts that name what a merge writes.
> **＋** `.claude/skills/pr-review/SKILL.md`: the review of another author's pull request.

> **when:**
> The person types `/merge-main` on `UserPromptSubmit` in Plan Mode, at any time during the sprint, or the main agent calls it on `PreToolUse Skill`, as `/sprint-close` of `.claude/skills/sprint-close/SKILL.md` does when the branch does not hold `main`, in a session on the branch of an open sprint, `.claude/skills/merge-main/SKILL.md` rendered from `rule-skill-merge-main`; Work Mode then runs the tasks of `raw/<date>/<hi HHMM>/spec.md`.

> **then:**
> Writing nothing into the tree or into `.git` and running no `git fetch`, the main agent reads by `gh api` the commit of `main` on GitHub and the files that `main` changed since the last commit of `main` that the branch holds, and by `git` the files that the branch changed. It writes that output and the text on both sides of each file that both sides changed into `raw/<date>/<hi HHMM>/merge.md`, and dispatches `case-guppi` for the merge Case with that path.
> **＋** The merge Case is the one Case of the session; its tasks run `git fetch origin`, merge the commit of `main` that the session read into the branch, and commit the merge with a message that names the Case.
> **＋** Each conflicted file that a command writes takes the text of `main` and is written again by `uv run --project .guppi guppi render`, `uv run --project .guppi guppi glossary`, `uv run --project .guppi guppi sprint` or `uv run --project .guppi guppi backlog`, and `vault/wiki/brief.md` by the librarian; git keeps the lines of both sides of `vault/wiki/log.md` and `vault/wiki/tags.md` by their `merge=union` lines in `.gitattributes`.
> **＋** For each other file that both sides changed, the merge Case shows its text on the branch and on `main` and holds the joined text that the person signs or corrects; Work Mode writes that text into the file, and runs `git add` on each such path before the commit.
> **＋** Its decision lines update the live sprint page `entity-sprint-<id>`, which takes a merge line out of its milestone where one stands and adds a line for the merge to `## Closed`, its `change` naming the merge; they create two one-off Estimates of that page, each with `once: true`, one read at the end of Work Mode of the session on the merge commit and one read at its Retro on the `update` of the page in the Spec; they update each joined page under `vault/wiki/` with only a `change`; and each Estimate whose Criterion speaks of a joined text, but for a one-off Estimate, one with `once: true`, that has passed, is set `pending` by a sub-case of its own, whose `when` and `then` are that Criterion; the librarian writes no other text of a joined page.
> **＋** `rule-page-generation`, `rule-vault-layout`, `rule-documentation`, `entity-glossary`, `.claude/agents/librarian-guppi.md` and `vault/wiki/glossary.md` name that joined text, and the lines of `log.md` and `tags.md` that git joins, as what a merge of `main` writes into `vault/wiki/` besides the script.
> **＋** `.claude/skills/merge-main/SKILL.md` says that the pull request into `main` follows `/sprint-close` of `.claude/skills/sprint-close/SKILL.md`, and that another person runs `git push` and `gh pr create --base main` after the close, for the owner to review by `/pr-review` of `.claude/skills/pr-review/SKILL.md`.
> **－** With no file that both sides changed, the update of the sprint page and the two one-off Estimates are the decision lines of the merge Case.
> **－** When the branch is `main`, when the first heading of `vault/wiki/sprint.md` marks the last sprint closed, or when the branch already holds the commit of `main` on GitHub, no Case is built and nothing is merged; the main agent tells the person why.
> **－** The merge Case archives nothing: what goes to the archive is what `/sprint-close` of `.claude/skills/sprint-close/SKILL.md` moves.

```then
update:
- slug: rule-skill-merge-main
  replace:
  - old: The author runs `/merge-main` in a session of its own, after the work of the sprint and before `/sprint-close`, while the sprint page is live.
    new: 'The author runs `/merge-main` in a session of its own while the sprint page is live: by hand at any time during the sprint, or from `/sprint-close`, which starts it after the last work of the sprint when the branch does not hold `main` (case 1124.4).'
  - old: 'description: "Merge main into the branch of the open sprint as one merge Case, before the close of the sprint. Run it when the person types /merge-main."'
    new: 'description: "Merge main into the branch of the open sprint as one merge Case. Run it when the person types /merge-main at any time during the sprint, or when /sprint-close starts it because the branch does not hold main."'
  - old: This session merges `origin/main` into the branch of the open sprint, after the work of the sprint and before `/sprint-close`, so that the pull request of the closed sprint reaches `main` with no conflict.
    new: This session merges the commit of `main` on GitHub into the branch of the open sprint, so that the pull request of the closed sprint reaches `main` with no conflict. The person may run it at any time during the sprint, and `/sprint-close` starts it after the last work of the sprint when the branch does not hold `main`, so the close always finds `main` merged (case 1124.4).
  - old: its decision lines are an `update` of the live sprint page `entity-sprint-<id>` that takes the merge line out of its milestone, adds a line for the merge to `## Closed`
    new: its decision lines are an `update` of the live sprint page `entity-sprint-<id>` that takes a merge line out of its milestone where one stands, adds a line for the merge to `## Closed`
  change: /merge-main runs at any time during the sprint and from /sprint-close; the merge Case takes a merge line out of the milestone only where one stands
- slug: estimate-skill-merge-main-joins-a-conflicted-page
  set:
    status: pending
  change: the Criterion replaced whole — /merge-main runs at any time and from /sprint-close, and the merge Case takes a merge line out only where one stands
```

```tasks
- [ ] update `rule-skill-merge-main`
- [ ] update `estimate-skill-merge-main-joins-a-conflicted-page`
- [ ] `uv run --project .guppi guppi render`: `.claude/skills/merge-main/SKILL.md`
- [ ] read `estimate-skill-merge-main-joins-a-conflicted-page`
```

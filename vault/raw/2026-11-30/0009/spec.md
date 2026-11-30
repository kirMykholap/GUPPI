<!-- approved 01:27:02 · session a5306b3e -->

# Session 0009 — Plan Mode of 2026-11-30

**Map of the Cases** — cut from the Cases below, which follow whole; each box copies the box of its task line below and is no task of its own.

| Case | Name | ⛔ open stops | 🔍 open checks |
|---|---|---|---|
| 1109 | The opening Case gives an unborn main branch its first commit | 0 | 1 |
| 1111 | The batch check waits for a batch with an Other Case line | 0 | 0 |
| 1112 | The clean version passes its own lint after its first render | 0 | 1 |

```mermaid
flowchart TD
    c1109["🧩 1109 — The opening Case gives an unborn main branch its first commit"]
    c1111["🧩 1111 — The batch check waits for a batch with an Other Case line"]
    c1112["🧩 1112 — The clean version passes its own lint after its first render"]
    c1109 --> c1111
    c1111 --> c1112
```

- 🧩 **1109 — The opening Case gives an unborn main branch its first commit** · `vault/raw/2026-11-30/0009/cases/case-1109.md`
  - [ ] update `rule-skill-sprint-open` — on an unborn main branch the first task line of the opening Case makes the first commit before git switch -c
  - [ ] create `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit` — Whether /sprint-open, on a main branch that holds no commit, has the first task line of the opening Case commit the working tree as it stands onto that branch before git switch -c, and makes no commit and no push otherwise
  - [ ] `uv run --project .guppi guppi render`: `.claude/skills/sprint-open/SKILL.md`
  - [ ] 🔍 read `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit` — Whether /sprint-open, on a main branch that holds no commit, has the first task line of the opening Case commit the working tree as it stands onto that branch before git switch -c, and makes no commit and no push otherwise
- 🧩 **1111 — The batch check waits for a batch with an Other Case line** · `vault/raw/2026-11-30/0009/cases/case-1111.md`
  - [ ] update `estimate-orchestration-signs-items-taken-together` — carried: the method still waits for a batch with a line Other Case
- 🧩 **1112 — The clean version passes its own lint after its first render** · `vault/raw/2026-11-30/0009/cases/case-1112.md`
  - [ ] update `estimate-plan-mode-verified` — the method runs pytest with its two test files in place of make test-plan-mode, so the clean version writes it, and its reading reads the Spec of a session at Retro in place of a live reading
  - [ ] update `rule-clean-branch` — a test runs guppi render --sync and then guppi lint over the clean version of this repository, and the build keeps an emptied children list as an empty list
  - [ ] create `estimate-clean-branch-copy-passes-its-lint` — Whether guppi lint over the clean version of this repository, after its own guppi render --sync, run as a project that installs GUPPI runs both, prints no line, the emptied children of a MOC and the reading by hand on rule-plan-mode included once its sibling Estimate names pytest
  - [x] `.guppi/guppi/ship.py`: `shipped_page` keeps `children` as an empty list where it keeps none of its pages, as it keeps `estimates`, and the module docstring says so beside the sentence on the link fields.
  - [x] `.guppi/tests/test_ship.py`: `test_own_lint_passes_over_the_copy` runs `guppi.cli render --sync` in the copy by this interpreter with `-P`, the same working folder and environment as its lint, before the lint, and fails on any text that the render prints on stderr; the exception of `WAITING_LINT_LINE` and its comment stay; `test_it_writes_the_shipped_values` gives `rule-b` a `children` list that names only a page without `core: true` and asserts that the copy holds `children` as an empty list; the module docstring names the render step and `estimate-clean-branch-copy-passes-its-lint` (case 1112).
  - [ ] 🔍 read `estimate-clean-branch-copy-passes-its-lint` — Whether guppi lint over the clean version of this repository, after its own guppi render --sync, run as a project that installs GUPPI runs both, prints no line, the emptied children of a MOC and the reading by hand on rule-plan-mode included once its sibling Estimate names pytest

## Case 1109 — The opening Case gives an unborn main branch its first commit

> **context:**
> A new project made by `git init -b master`, or by `git init -b main`, starts on an unborn main branch: git's glossary calls a branch that HEAD points at but that holds no commit yet unborn, and says that it does not exist yet. On the main branch, the opening Case of the first sprint holds as its first task line one line that runs `git switch -c <id>`, and Work Mode runs it before any other task, so HEAD moves to the branch `<id>` and every commit of the session lands there. The main branch never comes into being. In the trial project `C:\PROJECTS\guppi-master-1943`, `.git/HEAD` reads `ref: refs/heads/kirmykholap-hello-world`, `.git/refs/heads/` holds only that branch, no `packed-refs` file stands, and `.git/config` names no remote. Later steps need the main branch: `/sprint-close` asks GitHub for its commit before the close, and the next `/sprint-open` runs `git switch` to it and opens a pull request into it. `/guppi:install` of `plugin/skills/install/SKILL.md` runs no `git` command by its own text, and `gitstate.py` prints the name of the unborn branch under `Branch:` all the same, since `git branch --show-current` names it; so the setup Case took `master` in the trial, as the Result of `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` records.
> The person chose that the opening Case makes the commit, not the setup Case: Work Mode runs the branch line of the opening Case before any task of the setup Case, so a commit task of the setup Case would land on the branch `<id>` unless `rule-work-mode` and `where-to-stop.md` changed too. The first commit holds the working tree as it stands, by `git add -A` and a plain `git commit`. The person did not choose an empty commit: the git-commit docs (https://git-scm.com/docs/git-commit) describe `--allow-empty` only against a commit that has a parent, and the basic commit tests of git (`t/t7501-commit-basic-functionality.sh`) hold no such first commit, so its behaviour on an unborn branch is not checked. The glossary (https://git-scm.com/docs/gitglossary) says of an orphan that the commit first created becomes a commit without a parent, starting a new history. That commit also holds what the tree holds at that moment: the session folder written so far and `guppi-set-aside/` where the install made it; the project's `vault/.gitignore` leaves out only the event logs. Pushing the main branch to GitHub stays out of this Case, so a project with no GitHub repository still cannot pass the check of `/sprint-close`. The main branch of the trial project stays unborn, since no task here touches that folder.
> `/sprint-open` finds whether the main branch holds a commit by `git rev-parse --verify --quiet HEAD`: the git-rev-parse docs (https://git-scm.com/docs/git-rev-parse) say that `--quiet` exits non-zero silently when the argument is not a valid object name, and prints the SHA-1 of a valid one. Where the main branch holds a commit, the line stays `git switch -c <id>` as today. The commit opens no `stop:`, since git can undo a local commit, and the third condition of `where-to-stop.md` stops only on an action git cannot undo.
> Choices of form: one Case with no sub-cases, since it carries one promise. A new Estimate, `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit`, checks it, rather than a replaced Criterion of `estimate-skill-sprint-open-merges-the-closed-sprint-branch`, whose Criterion already holds seven ＋ lines. That Estimate stands unchanged: its line that the opening Case on the main branch holds a first task line that runs `git switch -c <id>` and opens with no `stop:` stays true, since the line still runs it. The other Estimates of `rule-skill-sprint-open` speak of the goal, the opening questions, a taken sprint id and the hook on `/hi`, not of the branch. A Grep of `{vault/wiki,.claude,.guppi/guppi}/**` for `first task line|branch task` printed 11 files: `.claude/skills/work/SKILL.md`, `vault/wiki/where-to-stop.md`, `.claude/skills/sprint-open/SKILL.md`, `vault/wiki/log.md`, `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main.md`, `estimate-skill-sprint-open-merges-the-closed-sprint-branch.md`, `estimate-work-mode-runs-the-spec-on-a-branch-from-a-baseline.md`, `estimate-where-to-stop-stops-only-on-its-conditions.md`, `rule-work-mode.md`, `rule-where-to-stop.md` and `rule-skill-sprint-open.md`. Each says that Work Mode runs the line that runs `git switch -c <id>` first, which stays true; `log.md` is not read, and the setup Estimate has passed and is one-off, so it takes no `update`. The test `fixed_main_places` of `.guppi/tests/test_ship.py` refuses a fixed `main` in a page; the new text names the branch by `{{main_branch}}` and by `<main>`, and no part of it matches its pattern `FIXED_MAIN`. Of the files the check listed as naming `rule-skill-sprint-open` or its files, three speak of the branch or of `git init`, and each stands: `estimate-sprint-plugin-skills-name-the-main-branch-by-its-setting` asks that the Renders name the main branch by `{{main_branch}}`, which the new text keeps, and it has passed and is one-off; `estimate-git-context-offers-git-init` and `estimate-sprint-plugin-git-init-step-read-from-the-earlier-trial` speak of `/hi` in a folder that is no git repository, which this Case does not change. A Grep of `vault/wiki/orchestration.md` for `switch|commit|main branch` printed nothing. `.claude/skills/hi/SKILL.md` names `/sprint-open` only as the step it starts. The other files on that list speak of the sprint, the settings or other skills, not of the branch. The two other Cases of this batch, built at the same time, were read whole once they were done. Case 1110 adds a test that runs `guppi lint` over the clean version. The new Estimate of this Case stands on a Leaf rule, `rule-skill-sprint-open`, whose `method` is a reading by hand and names no `make` target, so the lint of a MOC's `method` does not judge it and `guppi ship` writes it. The pointer of the new Render text stands in a bracket of its own, which `guppi ship` removes whole. Case 1111 changes only a History line of `estimate-orchestration-signs-items-taken-together`. Neither changes a page or a moment that this Case changes, and neither contradicts it.

> **problem:**
> In a project made by `git init`, the main branch holds no commit when the first sprint branch is made, so the main branch never exists, and the steps that later need it fail.

> **recommend:**
> - **Which Case makes the first commit on the main branch**
>   - Recommended: (a) the opening Case, in its first task line, before `git switch -c <id>`.
>   - Answer: (a), the opening Case.
> - **What the first commit holds**
>   - Recommended: (b) the working tree as it stands, by `git add -A` and a plain `git commit`.
>   - Answer: (b), the working tree as it stands.
> - **Whether this Case also pushes the main branch to GitHub**
>   - Recommended: (a) left out of this Case.
>   - Answer: (a), left out of this Case.

> **given:**
> `rule-skill-sprint-open`: the steps of `/sprint-open`, whose step 4 sets the branch tasks of the opening Case.
> **＋** `.claude/skills/sprint-open/SKILL.md`: the skill rendered from `rule-skill-sprint-open`.
> **＋** `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit`: the new check of the first commit.
> **＋** `guppi.toml`: its key `main_branch` names the main branch.
> **＋** `rule-work-mode`: Work Mode runs the branch line of the opening Case before any other task.
> **＋** `raw/<date>/<hi HHMM>/spec.md`: the approved Spec whose tasks Work Mode runs.

> **when:**
> The main agent starts `/sprint-open` of `.claude/skills/sprint-open/SKILL.md`, rendered from `rule-skill-sprint-open`, on the branch `<main>`, the name that the key `main_branch` of `guppi.toml` sets, and dispatches `case-guppi` for the opening Case; Work Mode then runs the tasks of `raw/<date>/<hi HHMM>/spec.md`.

> **then:**
> The prompt of the call says whether `<main>` holds a commit, which it does when `git rev-parse --verify --quiet HEAD` prints a hash.
> **＋** Where `<main>` holds no commit, the first task line of the opening Case runs `git add -A` and `git commit -m "chore: first commit"`, then `git switch -c <id>`, `<id>` the id of the new sprint, and opens with no `stop:`.
> **＋** Work Mode runs that line before any other task, so the working tree as it stands becomes the first commit of `<main>`, `<main>` exists as a branch, and the branch `<id>` starts from that commit.
> **－** Where `<main>` holds a commit, that line runs only `git switch -c <id>` and makes no commit.
> **－** No task of the opening Case pushes `<main>` to a remote.

```then
create:
- slug: estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit
  ref: rule-skill-sprint-open
  kind: QA
  purpose: Whether /sprint-open, on a main branch that holds no commit, has the first task line of the opening Case commit the working tree as it stands onto that branch before git switch -c, and makes no commit and no push otherwise
  method: 'by hand: the Render of rule-skill-sprint-open, in .claude/skills/sprint-open/SKILL.md or, before the render writes that file, in the Spec that changes it, read against the Criterion'
  tags:
  - sprint
  - git
  - workflow
update:
- slug: rule-skill-sprint-open
  replace:
  - old: 'Write into the same prompt that name, the branch that `/hi` printed under `Branch:`, and whether the person is the owner of the repository:'
    new: 'Write into the same prompt that name, the branch that `/hi` printed under `Branch:`, where that branch is `{{main_branch}}` whether it holds a commit, which it does when `git rev-parse --verify --quiet HEAD` prints a hash, and whether the person is the owner of the repository:'
  - old: 'When the branch is `{{main_branch}}`, the opening Case holds as its first task line one line that runs `git switch -c <id>`, and no merge or deletion task: Work Mode runs that line before any other task and the rest of the Spec on the branch `<id>`, and a refusal of it is a stop on the sixth condition of `vault/wiki/where-to-stop.md`; the line opens with no `stop:`, since git can undo a local branch (as set in case 1034.1).'
    new: 'When the branch is `{{main_branch}}`, the opening Case holds as its first task line one line that runs `git switch -c <id>`, and no merge or deletion task: Work Mode runs that line before any other task and the rest of the Spec on the branch `<id>`, and a refusal of it is a stop on the sixth condition of `vault/wiki/where-to-stop.md`; the line opens with no `stop:`, since git can undo a local branch (as set in case 1034.1). Where `{{main_branch}}` holds no commit yet, as in a project made by `git init`, that line first runs `git add -A` and `git commit -m "chore: first commit"` and then `git switch -c <id>`, so that the working tree as it stands becomes the first commit of `{{main_branch}}`, `{{main_branch}}` exists as a branch and the branch `<id>` starts from that commit; the line still opens with no `stop:`, since git can undo a local commit too, and no task of the opening Case pushes `{{main_branch}}` to a remote (as set in case 1109).'
  change: on an unborn main branch the first task line of the opening Case makes the first commit before git switch -c
```

```tasks
- [ ] update `rule-skill-sprint-open`
- [ ] create `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit`
- [ ] `uv run --project .guppi guppi render`: `.claude/skills/sprint-open/SKILL.md`
- [ ] read `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit`
```

## Case 1111 — The batch check waits for a batch with an Other Case line

> **context:**
> `estimate-orchestration-signs-items-taken-together` checks that when the person takes up two or more Frontier items in one answer, the main agent handles them as one batch: one list of rounds, one showing, one ratification. It passed once, in session 2249. Case 916.1 then made its `method` wait for a batch in Plan Mode in which a summary carries a line `**Other Case:**` that names a Case of the session, and the brief reports that no batch has qualified since. This session is a batch of three items, Cases 1109, 1110 and 1111, built at the same time, and whether a summary of it carries such a line is not known yet. The person chose to leave the Estimate as it stands. The Case changes nothing on the page but one History line, so its Criterion, `method` and `pending` status stand. The Estimate itself checks the promise, and its Criterion stands, since the behaviour it promises does not change. Its `method` reads a transcript and its target is no sprint page; case 1071.1 binds only an Estimate that gets a new `method` or Criterion, so the method stands. What the close of the sprint `plugin` does with it is left to that close: this Case does not read `rule-sprint-close` for it and claims nothing about it. The Criterion of `estimate-sprint-plugin-readings-due-taken-before-the-close` asks for an `estimate` line for this check, or a handoff that says which batch was read and why none counts; that Estimate is one-off, with `once: true`, and its `origin` is Case 1107 of session 1943, so it reads the ledger and the handoff of session 1943, not of this session; this Case changes nothing it reads, and it stands. `rule-orchestration` names the check only in its `estimates`, and the Case changes nothing of that rule. Cases 1109 and 1110, built at the same time, were read whole once they were done: 1109 changes `rule-skill-sprint-open` and 1110 changes `estimate-plan-mode-verified`, `rule-clean-branch` and `.guppi/tests/test_ship.py`; neither changes this Estimate or the moment of its reading, and neither contradicts this Case. The session holds no ledger yet, so no `error` lesson waits for a mark.

> **problem:**
> The check of batch handling waits for an event that has not come. The Case says whether to change it before the sprint closes or to let it wait.

> **recommend:**
> - **What this Case does with the waiting check**
>   - Recommended: (a) leave it waiting.
>   - Answer: agreed, (a).

> **given:**
> `estimate-orchestration-signs-items-taken-together`: the check of batch handling, left as it stands.

> **when:**
> The Retro of a session reads `estimate-orchestration-signs-items-taken-together`.

> **then:**
> The Retro reads the check only after a batch in Plan Mode in which a summary carries a line `**Other Case:**` that names a Case of the session.
> **－** The Criterion, the `method` and the status of `estimate-orchestration-signs-items-taken-together` do not change.

```then
update:
- slug: estimate-orchestration-signs-items-taken-together
  change: 'carried: the method still waits for a batch with a line Other Case'
```

```tasks
- [ ] update `estimate-orchestration-signs-items-taken-together`
```

## Case 1112 — The clean version passes its own lint after its first render

> **context:**
> This Case replaces Case 1110 whole, in Work Mode, by a fork that its first run found. The code task of Case 1110 stands in `.guppi/tests/test_ship.py`: `test_own_lint_passes_over_the_copy` builds the clean version by `ship.ship(REPO, out, date(2001, 1, 1), "0.0.0")`, runs `python -P -m guppi.cli lint` there with the working folder `out`, `PYTHONPATH` set to `out / ".guppi"` and `CLAUDE_PROJECT_DIR` and `PYTEST_ADDOPTS` removed, and lets the line `WAITING_LINT_LINE` pass while the live `method` of `estimate-plan-mode-verified` names `make test-plan-mode`. Run in Work Mode, as the main agent reported it, lint printed two lines beside that one and exited 1: `entities/entity-sprint: schema: missing field children (given {'kind': 'MOC'})` and `rules/rule-guppi-config: path: governs names guppi.toml, which does not exist`. So the Criterion that Case 1110 wrote, that lint over the clean version prints no line, is false. This build ran no command, so that output is the main agent's report, not a run of mine.
>
> The first line comes from `shipped_page` of `.guppi/guppi/ship.py`: it keeps in a link list only the pages the build writes, keeps an emptied `estimates`, and deletes any other list it empties. `entity-sprint` is a MOC whose one child, `entity-sprint-plugin`, stays in this repository, so its copy holds no `children`, and `unmet_conditions` of `.guppi/guppi/lint.py` reports the field that the condition `when: {kind: MOC}` of `vault/wiki/entities/schema.yaml` requires. `required not in props` is its test, so a field that holds an empty list passes it. `guppi generate` writes `children: []` on each new MOC it creates (`setdefault` in its create path), so an empty list is a state the scripts already write. The person chose (a): the build keeps `children` as an empty list where it keeps none of its pages, as it keeps `estimates`. The test `test_it_writes_the_shipped_values` asserts today that an emptied `estimates` stays `[]` and that `deferred_by` goes; both stay true, and it gains the same assertion for `children`. The code judges nothing new: it adds `children` beside `estimates` in the condition that keeps a list, so no second copy of a judgment arises, as `rule-one-judgment-one-implementation` sets it.
>
> The second line comes from `LEFT_OUT` of `.guppi/guppi/ship.py`, which leaves out `guppi.toml` as a file of this project (cases 820.5, 822), while `rule-guppi-config` names it in `governs`; `check_paths` of `.guppi/guppi/lint.py` reports it. The file of this repository holds `setup_done = true`, and the build writes `setup_done = false` into the Render of `rule-guppi-config` of the clean version by `setup_not_done`. In a project that installs GUPPI, the `SessionStart` hook of `.claude/settings.json` runs `guppi render --sync`; `run` of `.guppi/guppi/render.py` takes the project from `project_root` of `.guppi/guppi/event.py`, which reads `CLAUDE_PROJECT_DIR` or the working folder, and `sync` writes each rendered file that differs, a missing file included, and `--sync` exits 0 always, printing an error on stderr. So `guppi.toml` stands from the first start of Claude Code; the trial project `C:\PROJECTS\guppi-master-1943` holds one, with `setup_done = true` after its setup, and its `entity-sprint` lists its sprint page in `children`. The person chose (a): the test runs the copy's own `guppi render --sync` in it before lint, as that hook does, and asserts that the render prints nothing on stderr; the build and `estimate-clean-branch-ships-the-setup-not-done` are not changed. Whether that render passes over the copy is not read: the first run of the changed test shows it.
>
> The rest stands as Case 1110 set it, with the choices the person made there. `estimate-plan-mode-verified` names `uv run --project .guppi pytest` with the two files of the target `test-plan-mode`, so `ships` takes it and `sibling_names_a_target` in the clean version finds `pytest` with test files that exist; its new reading by hand reads the `spec.md` of a session at Retro, as the field `method` of `rule-estimates-schema` requires (cases 960.1 and 1071.1), and its status and Criterion stand. The new Estimate `estimate-clean-branch-copy-passes-its-lint` on `rule-clean-branch` checks the whole Case: its Criterion is this `when` and `then`, the `children` line and the render line included, so no Estimate of its own checks the change of `shipped_page`. `estimate-clean-branch-writes-a-clean-copy` stands: its Criterion says the link fields keep only the pages the build writes and the copy holds no `guppi.toml`, both still true. The lint of a MOC's `method`, `estimate-lint-checks-the-method` and `prod.yml` with its two selectors are not changed, for the reasons Case 1110 gives. One choice of form: one Case with no sub-cases, since the three changes serve one promise that one test reads.
>
> Searches. A Grep `^method:.*make [\w-]+` over `vault/wiki/estimates/` printed 11 files, `estimate-plan-mode-verified` among them; the clean version leaves out the other ten too, but lint over it reports none of them, so only that one moves. A Grep `ship\.ship\(REPO|ship\.plan\(REPO` over `.guppi/tests/` printed 6 lines, in `.guppi/tests/test_ship.py` and `.guppi/tests/test_guppi_package.py`: the tests that build this repository; the build test of `test_guppi_package.py` asserts on files, and the tests of `test_ship.py` on lines of the build, on style, on tests and on page texts, none on `children`, so the kept empty list fails none of them. A Grep `own_style` over `{vault/wiki,.claude,.guppi/guppi}/**` printed 4 files: `rule-clean-branch`, `estimate-clean-branch-prod-commits-only-a-tested-copy`, `estimate-clean-branch-copy-passes-its-style-and-tests` and `lesson-case-build-context-claims-a-run-it-did-not-make`; the new test holds neither `own_style` nor `own_tests`, so the selectors they list stay true, and the lesson is a record. A Grep `link fields|its link fields|keeps in its link|children: \[\]` over `{vault/wiki,.claude,.guppi/guppi}/**` printed 8 files: `.guppi/guppi/generate.py`, `.guppi/guppi/ship.py`, `estimate-clean-branch-writes-a-clean-copy`, `estimate-generate-rewords`, `vault/wiki/log.md`, `rule-case-protocol`, `rule-clean-branch` and `rule-page-generation`. The docstring of `ship.py` and the Purpose of `rule-clean-branch` gain the empty list; `estimate-clean-branch-writes-a-clean-copy` stands, as said; the hits of `generate.py`, `estimate-generate-rewords` and `rule-page-generation` speak of a `reword` of paths; `rule-case-protocol` is a Leaf whose own `children` is an empty list; `log.md` is not read. The new Estimate has a `ref`, so no vault query of `ask-guppi` ran; a Glob `vault/**/estimate-clean-branch-copy-passes-its-lint*` printed nothing, so the slug is free. The brief reports "Lint (`guppi check`): no line, exit 0" under `## Flags`, so the live vault gives no line that the copy would carry. Case 1109 changes `rule-skill-sprint-open`, a page this Case does not touch; its first commit holds `guppi.toml` as the first render wrote it, which agrees with this Case. Case 1111 touches no page of this Case. The ledger of the session holds no `error` lesson, so no lesson is closed.

> **problem:**
> The lint test of the clean version fails on two more findings than the Case foresaw: the build drops the empty `children` of a MOC whose children stay here, and the bare copy holds no `guppi.toml`, which a project gets at its first session start. The promise that lint over the copy prints no line needs both fixed before it can pass.

> **recommend:**
> - **What the test lints for the missing guppi.toml**
>   - Recommended: (a) the test runs the copy's own `guppi render --sync` in it before lint, as the `SessionStart` hook of an installed project does; the build stays as it is.
>   - Answer: (a), the recommended option.
> - **How the sprint page kind keeps its children list**
>   - Recommended: (a) the build keeps an empty `children` list where it keeps none of its pages, as `guppi generate` writes on a new MOC.
>   - Answer: (a), the recommended option.

> **given:**
> `estimate-plan-mode-verified`: the Estimate of the tests of `rule-plan-mode`, whose `method` moves to `pytest`.
> **＋** `estimate-plan-mode-names-its-estimates`: the reading by hand on `rule-plan-mode` that lint reports in the clean version.
> **＋** `estimate-clean-branch-copy-passes-its-lint`: the new Estimate of lint over the clean version.
> **＋** `rule-clean-branch`: the rule of the clean version, which names the new test and the kept empty list.
> **＋** `.guppi/tests/test_ship.py`: the tests of `guppi ship`, which hold the lint test and the test of the shipped values.
> **＋** `.guppi/guppi/ship.py`: `guppi ship`, whose `shipped_page` keeps the link lists of a page.
> **＋** `rule-guppi-config`: the rule whose Render is `guppi.toml`, which the render writes in the clean version.
> **＋** `rule-estimates-schema`: the rule of the `method` of a MOC's Estimate.

> **when:**
> The test `test_own_lint_passes_over_the_copy` of `.guppi/tests/test_ship.py` builds the clean version of this repository from its working tree by `guppi ship` of `.guppi/guppi/ship.py` into an empty temporary folder, runs in it the `guppi render --sync` of that clean version, as the `SessionStart` hook of a project that installs GUPPI runs it, and then the `guppi lint` of that clean version, with no module of the command `ship`, as such a project runs it.

> **then:**
> The test fails on each line that `guppi lint` prints over the clean version, and on each line that the render prints on stderr.
> **＋** The render writes `guppi.toml` from the Render of `rule-guppi-config` of the clean version, so lint finds the file that page governs.
> **＋** On a page whose `children` names only pages that stay in this repository, such as a MOC, `guppi ship` writes `children` as an empty list, so lint finds the field that the schema of its category requires on a MOC.
> **＋** The `method` of `estimate-plan-mode-verified` names `pytest` with the test files of its pipeline and no `make` target, so the clean version writes it beside `estimate-plan-mode-names-its-estimates`.
> **＋** The reading by hand of `estimate-plan-mode-verified` reads the Spec of a session at its Retro and no transcript of a session.
> **＋** `guppi lint` over the clean version gives no `method` finding on `estimate-plan-mode-names-its-estimates`.
> **－** While the `method` of `estimate-plan-mode-verified` in the working tree still names `make test-plan-mode`, the test passes over the lint line on `estimate-plan-mode-names-its-estimates`, and over no other line.
> **－** `estimate-plan-mode-verified` keeps its status `passed` and its Criterion.

```then
create:
- slug: estimate-clean-branch-copy-passes-its-lint
  ref: rule-clean-branch
  kind: QA
  purpose: Whether guppi lint over the clean version of this repository, after its own guppi render --sync, run as a project that installs GUPPI runs both, prints no line, the emptied children of a MOC and the reading by hand on rule-plan-mode included once its sibling Estimate names pytest
  method: 'uv run --project .guppi pytest .guppi/tests/test_ship.py -k own_lint; by hand, after the librarian''s run of this session: the same command, its output recorded in the estimate line'
  tags:
  - ci
  - plugin
update:
- slug: estimate-plan-mode-verified
  set:
    method: 'uv run --project .guppi pytest .guppi/tests/test_spec.py .guppi/tests/test_prespec.py, the pipeline over the children; by hand, at the Retro of a session whose Spec holds a create without a ref: the context of that Case in the spec.md of the session folder read against the index lines of the category of its slug and the Criterion, that spec.md named in the estimate line'
  change: the method runs pytest with its two test files in place of make test-plan-mode, so the clean version writes it, and its reading reads the Spec of a session at Retro in place of a live reading
- slug: rule-clean-branch
  replace:
  - old: and a test there marked `live` runs the commands of the key `test` over it (as set in case 1030).
    new: and a test there marked `live` runs the commands of the key `test` over it (as set in case 1030). A test of `.guppi/tests/test_ship.py` that `uv run --project .guppi guppi test` runs also builds the clean version of this repository, runs in it its own `guppi render --sync`, as the `SessionStart` hook of a project that installs GUPPI does, which writes `guppi.toml` there from the Render of `rule-guppi-config`, then runs `guppi lint` of that clean version over it, with no module of the command `ship`, as such a project runs it, and fails on each line that lint prints and on each line that the render prints on stderr, so a page that fails lint in a new project, such as a reading by hand on a MOC whose Estimate of the tests the build left out, goes red here first (as set in case 1112).
  - old: and keeps in its link fields only the pages it writes.
    new: and keeps in its link fields only the pages it writes; a `children` list that keeps none of them stays as an empty list, as `guppi generate` writes it on a new MOC, so a MOC whose children all stay in this repository, such as `entity-sprint`, keeps the field that the schema of its category requires on a MOC (as set in case 1112).
  change: a test runs guppi render --sync and then guppi lint over the clean version of this repository, and the build keeps an emptied children list as an empty list
```

```tasks
- [ ] update `estimate-plan-mode-verified`
- [ ] update `rule-clean-branch`
- [ ] create `estimate-clean-branch-copy-passes-its-lint`
- [x] `.guppi/guppi/ship.py`: `shipped_page` keeps `children` as an empty list where it keeps none of its pages, as it keeps `estimates`, and the module docstring says so beside the sentence on the link fields.
- [x] `.guppi/tests/test_ship.py`: `test_own_lint_passes_over_the_copy` runs `guppi.cli render --sync` in the copy by this interpreter with `-P`, the same working folder and environment as its lint, before the lint, and fails on any text that the render prints on stderr; the exception of `WAITING_LINT_LINE` and its comment stay; `test_it_writes_the_shipped_values` gives `rule-b` a `children` list that names only a page without `core: true` and asserts that the copy holds `children` as an empty list; the module docstring names the render step and `estimate-clean-branch-copy-passes-its-lint` (case 1112).
- [ ] read `estimate-clean-branch-copy-passes-its-lint`
```

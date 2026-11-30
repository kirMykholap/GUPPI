<!-- approved 13:29:38 · session 0bdc0334 -->

# Session 1154 — Plan Mode of 2026-11-30

**Map of the Cases** — cut from the Cases below, which follow whole; each box copies the box of its task line below and is no task of its own.

| Case | Name | ⛔ open stops | 🔍 open checks |
|---|---|---|---|
| 1113 | The first commit leaves out the personal settings of Claude Code | 0 | 1 |
| 1114 | The lint test of the clean version keeps no exception | 0 | 1 |
| 1115 | A Case names the run behind an output or marks it as not run | 0 | 1 |
| 1116 | The Frontier Insight is closed as the guard leaves it | 0 | 0 |
| 1117 | The check refuses a fence that holds a line of another Case | 0 | 1 |

```mermaid
flowchart TD
    c1113["🧩 1113 — The first commit leaves out the personal settings of Claude Code"]
    c1114["🧩 1114 — The lint test of the clean version keeps no exception"]
    c1115["🧩 1115 — A Case names the run behind an output or marks it as not run"]
    c1116["🧩 1116 — The Frontier Insight is closed as the guard leaves it"]
    c1117["🧩 1117 — The check refuses a fence that holds a line of another Case"]
    c1113 --> c1114
    c1114 --> c1115
    c1115 --> c1116
    c1116 --> c1117
```

- 🧩 **1113 — The first commit leaves out the personal settings of Claude Code** · `vault/raw/2026-11-30/1154/cases/case-1113.md`
  - [ ] update `rule-skill-sprint-open` — the first commit on an unborn main branch adds .claude/settings.local.json to .git/info/exclude before git add -A
  - [ ] update `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit` — the Criterion replaced whole — the first commit adds .claude/settings.local.json to .git/info/exclude before git add -A
  - [ ] `uv run --project .guppi guppi render`: `.claude/skills/sprint-open/SKILL.md`
  - [ ] 🔍 read `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit`
- 🧩 **1114 — The lint test of the clean version keeps no exception** · `vault/raw/2026-11-30/1154/cases/case-1114.md`
  - [x] `.guppi/tests/test_ship.py`: remove the constant `WAITING_LINT_LINE` and the comment above it, and from `test_own_lint_passes_over_the_copy` the read of the live page of `estimate-plan-mode-verified` and the filter of that line, so the test asserts that lint prints no line; the import of `read_page` stays.
  - [ ] update `estimate-clean-branch-copy-passes-its-lint` — the Criterion replaced whole — the test passes over no lint line, the exception for the old method of estimate-plan-mode-verified removed; purpose and method set anew
  - [ ] 🔍 read `estimate-clean-branch-copy-passes-its-lint`
- 🧩 **1115 — A Case names the run behind an output or marks it as not run** · `vault/raw/2026-11-30/1154/cases/case-1115.md`
  - [ ] update `rule-case-build` — a claim of what a run gives names the run behind it or says that it was not run, a count read from a list names the search that printed it, and a task runs that command first in Work Mode
  - [ ] `uv run --project .guppi guppi render`: `.claude/agents/case-guppi.md`
  - [ ] create `estimate-case-build-marks-an-output-it-did-not-run` — Whether case-guppi states what a command or a test prints or how many items a selection takes only with the run behind it or a plain mark that it was not run, takes a count of a list only from the Glob or the Grep that printed it, and gives a task that runs such a command first in Work Mode where the Case rests on it
  - [ ] 🔍 read `estimate-case-build-marks-an-output-it-did-not-run` — Whether case-guppi states what a command or a test prints or how many items a selection takes only with the run behind it or a plain mark that it was not run, takes a count of a list only from the Glob or the Grep that printed it, and gives a task that runs such a command first in Work Mode where the Case rests on it
  - [ ] update `insight-case-build-claims-the-output-of-a-run-it-did-not-make` — actioned: rule-case-build has a claim of what a run gives name the run behind it or say that it was not run, and a task run that command first in Work Mode (case 1115)
- 🧩 **1116 — The Frontier Insight is closed as the guard leaves it** · `vault/raw/2026-11-30/1154/cases/case-1116.md`
  - [ ] update `insight-orchestration-frontier-closer-leaves-the-box-open` — actioned: the hook of rule-frontier-hook already refuses an edit that leaves the box and the closer apart, and the lesson that reopened the Insight shows a refused call, not a line left half closed (case 1116)
- 🧩 **1117 — The check refuses a fence that holds a line of another Case** · `vault/raw/2026-11-30/1154/cases/case-1117.md`
  - [ ] update `rule-case-check` — the Stop check reads a fence under a Case heading as a list showing only when each line names that Case or one of its sub-cases; a line of another Case is a difference of the Case of the heading
  - [x] `.guppi/guppi/casecheck.py`: `list_showing` reads a fence as a list showing only when each id its lines name is the heading's Case or one of its sub-cases, by `in_family` of `.guppi/guppi/materialize.py`, and otherwise returns nothing, so that `showings` compares the Case whole; the docstring of `list_showing` and the module docstring on the list of a showing say so.
  - [x] `.guppi/tests/test_casecheck.py`: a test `test_stop_list_a_line_of_another_case_under_a_heading_is_refused` shows a batch where the fence under the heading of one stored Case holds a line of another stored Case, and asserts exit 2 and a reason that names the Case of the heading; the list tests of sub-cases still pass.
  - [ ] create `estimate-case-check-refuses-a-fence-with-another-cases-line` — Whether the Stop check refuses a shown Case whose ratification fence holds a ledger line of a Case that is neither that Case nor one of its sub-cases, and still reads a fence of its sub-cases as their showing
  - [ ] 🔍 read `estimate-case-check-refuses-a-fence-with-another-cases-line` — Whether the Stop check refuses a shown Case whose ratification fence holds a ledger line of a Case that is neither that Case nor one of its sub-cases, and still reads a fence of its sub-cases as their showing
  - [ ] update `insight-orchestration-writes-from-its-own-reading` — actioned: the Stop check of rule-case-check refuses a shown fence that holds a line of another Case; the rules already say the fence is copied from the summary and a fact of a subagent is read in its transcript (case 1117)

## Case 1113 — The first commit leaves out the personal settings of Claude Code

> **context:**
> In a project made by `git init`, the main branch holds no commit when the first sprint opens. Since case 1109, the first task line of the opening Case then runs `git add -A` and `git commit -m "chore: first commit"` before `git switch -c <id>`, so the whole working tree becomes the first commit. Claude Code writes `.claude/settings.local.json` into the project when the person gives a standing approval on a permission prompt; it is the person's own file. The settings page of Claude Code (https://code.claude.com/docs/en/settings) says that "the first time Claude Code writes the file in a git repository that doesn't already ignore it", it adds `**/.claude/settings.local.json` to the global git excludes file, and that a file made by hand must be added to `.gitignore` by the person. On this machine `C:\Users\kir\.config\git\ignore` holds that line. The page does not say what Claude Code does when it writes the file in a folder that is no git repository yet, which is the usual path of GUPPI: the install runs in such a folder and `/hi` offers `git init` later. Where no exclude line stands then, `git add -A` takes the file into the first commit, and the gitignore page of git (https://git-scm.com/docs/gitignore) says that files already tracked by git are not affected by ignore patterns, so no later line takes it out again.
> The person chose that the same first task line first adds the line `.claude/settings.local.json` to `.git/info/exclude`. The gitignore page of git says that patterns specific to one repository that need not be shared, "e.g., auxiliary files that live inside the repository but are specific to one user's workflow", go into that file, and that git reads it beside `.gitignore` and `core.excludesFile`; it is not committed. The line holds for the first commit and for each later `git add -A` in that copy of the repository, whether or not the file stands. The person did not choose an exclude in the `git add` command, since the glossary of git (https://git-scm.com/docs/gitglossary) gives the `!` exclude form but does not say what happens when the excluded path does not exist; nor a `.claude/.gitignore` shipped with GUPPI, which needs a new harness file; nor no change. A clone made later is a git repository when Claude Code first writes the file there, so the global exclude line of Claude Code covers it as the settings page says. The line still opens with no `stop:`, as in case 1109: a line in `.git/info/exclude` and a local commit can both be undone. Other files Claude Code keeps in a project stay out of this Case: the directory page of Claude Code (https://code.claude.com/docs/en/claude-directory) says that `CLAUDE.local.md` is made by hand and added to `.gitignore` by the person, and that `.claude/agent-memory/` is committed.
> A Grep of `.claude/` for `git add` printed `git add -A` only in `.claude/skills/sprint-open/SKILL.md`; the commit commands of the librarian, `/box` and `/handoff` add named paths, and `/merge-main` runs `git add` on the paths of the files it settles. That Grep does not cover each commit: the Retro step of `.claude/skills/retro/SKILL.md` says to commit the work and, after the reply, the session folder, and names no command and no path, while `rule-retro-commit` keeps `/handoff` from starting on an uncommitted tree; so the Retro commit may take an untracked file that git does not ignore. The line in `.git/info/exclude` covers that commit too, since git reads that file for each command in that copy of the repository, so this Case changes no step of Retro. A Grep of `{vault/wiki,.claude,.guppi/guppi}/**` for `first commit|working tree as it stands` printed 6 files: `vault/wiki/brief.md` and `vault/wiki/log.md`, not read; `.claude/skills/sprint-open/SKILL.md`, which the render writes again; `rule-skill-sprint-open.md` and `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit.md`, which this Case changes; and `estimate-sprint-plugin-ci-writes-a-clean-branch.md`, whose line speaks of the first commit of the branch `prod`, not of this one, and stands. A Grep of the same paths for `info/exclude|settings\.local` printed 3 files: `vault/wiki/brief.md`, not read; `.guppi/guppi/ship.py`, whose `SKIPPED_NAMES` keeps `settings.local.json` out of the clean version, which this Case does not change and which agrees with it; and `lesson-plugin-install-leaves-pycache-untracked.md`, whose trigger records that an agent once added `__pycache__/` to `.git/info/exclude` by hand, and which stands.
> Choices of form: one Case with no sub-cases, since it carries one promise. Its `then` replaces the Criterion of `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit`, which speaks of this very line and has no `once: true`, and sets its `purpose` anew, since that purpose says that the working tree as it stands is committed; its `method` reads the Render and stands. The check of this file noted that three lines of the old Criterion are not carried: the line that the first task runs `git add -A`, the line that the working tree as it stands becomes the first commit, and the line that a main branch with a commit gets only `git switch -c <id>`; each comes back changed on purpose, with the exclude line, the file left out, and no write into `.git/info/exclude`. Of the files the check listed as naming what this Case changes, these speak of the same line or of the same path, and each stands. `rule-work-mode` runs the first task line that runs `git switch -c <id>` before any other task, which the new line still does. The third condition of `vault/wiki/where-to-stop.md` stops only on an action that git in the repository cannot undo, and a line in `.git/info/exclude` and a local commit are not such actions. `estimate-git-context-offers-git-init` has the person type `git init` at `/hi` in a folder that is no git repository, after the install, which is the path where the gap opens. `lesson-plugin-install-writes-a-project-settings-file` speaks of `.claude/settings.json` that a plugin install writes, not of the local settings file. `estimate-sprint-plugin-skills-name-the-main-branch-by-its-setting` asks for `{{main_branch}}` in the Renders, which the new text keeps. The other files on that list speak of the sprint page, the sprint id, the opening questions, the settings file of hooks or other skills, not of the first commit. Of the other Estimates of `rule-skill-sprint-open`, only `estimate-skill-sprint-open-merges-the-closed-sprint-branch` speaks of the branch, and its purpose says that on the main branch one first task with no stop makes the branch, which stays true. The test `fixed_main_places` of `.guppi/tests/test_ship.py` reads the pages live by the pattern `FIXED_MAIN`, and no part of the new text matches it. Of the Case files of this session that the check listed, `vault/raw/2026-11-30/1154/cases/case-1114.md` and `vault/raw/2026-11-30/1154/cases/case-1117.md`, read whole, name `rule-skill-sprint-open` only where they say that this Case changes it: Case 1114 changes the lint test of the clean version and Case 1117 the check of a shown fence, so neither changes a page, a file or a moment of this Case, and neither contradicts it. Case 1115 is built at the same time as this one, so its file is not read in this build; this Case does not rest on it. No `error` lesson stands in the session's ledger.

> **problem:**
> On a folder that became a git repository after Claude Code wrote `.claude/settings.local.json`, the first commit of `/sprint-open` may take that personal file into the main branch, and no ignore line takes it out later.

> **recommend:**
> - **How the first commit keeps `.claude/settings.local.json` out**
>   - Recommended: (c) the first-commit line first adds `.claude/settings.local.json` to `.git/info/exclude`.
>   - Answer: agreed, (c).

> **given:**
> `rule-skill-sprint-open`: the steps of `/sprint-open`, whose step 4 sets the branch tasks of the opening Case.
> **＋** `.claude/skills/sprint-open/SKILL.md`: the skill rendered from `rule-skill-sprint-open`.
> **＋** `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit`: its Criterion is replaced whole.
> **＋** `guppi.toml`: its key `main_branch` names the main branch.
> **＋** `rule-work-mode`: Work Mode runs the branch line of the opening Case before any other task.
> **＋** `raw/<date>/<hi HHMM>/spec.md`: the approved Spec whose tasks Work Mode runs.
> **＋** `.git/info/exclude`: the local list of ignored files of the project's repository, never committed.
> **＋** `.claude/settings.local.json`: the personal settings file that Claude Code writes in the project.

> **when:**
> The main agent starts `/sprint-open` of `.claude/skills/sprint-open/SKILL.md`, rendered from `rule-skill-sprint-open`, on the branch `<main>`, the name that the key `main_branch` of `guppi.toml` sets, and dispatches `case-guppi` for the opening Case; Work Mode then runs the tasks of `raw/<date>/<hi HHMM>/spec.md`.

> **then:**
> The prompt of the call says whether `<main>` holds a commit, which it does when `git rev-parse --verify --quiet HEAD` prints a hash.
> **＋** Where `<main>` holds no commit, the first task line of the opening Case adds the line `.claude/settings.local.json` to `.git/info/exclude`, then runs `git add -A` and `git commit -m "chore: first commit"`, then `git switch -c <id>`, `<id>` the id of the new sprint, and opens with no `stop:`.
> **＋** Work Mode runs that line before any other task, so the working tree as it stands, but `.claude/settings.local.json`, becomes the first commit of `<main>`, `<main>` exists as a branch, and the branch `<id>` starts from that commit.
> **－** Where `<main>` holds a commit, that line runs only `git switch -c <id>`, makes no commit and writes nothing into `.git/info/exclude`.
> **－** No task of the opening Case pushes `<main>` to a remote.

```then
update:
- slug: rule-skill-sprint-open
  replace:
  - old: 'that line first runs `git add -A` and `git commit -m "chore: first commit"` and then `git switch -c <id>`, so that the working tree as it stands becomes the first commit of `{{main_branch}}`, `{{main_branch}}` exists as a branch and the branch `<id>` starts from that commit; the line still opens with no `stop:`, since git can undo a local commit too, and no task of the opening Case pushes `{{main_branch}}` to a remote (as set in case 1109).'
    new: 'that line first adds the line `.claude/settings.local.json` to `.git/info/exclude`, the local list of ignored files of the repository, which is never committed, then runs `git add -A` and `git commit -m "chore: first commit"` and then `git switch -c <id>`, so that the working tree as it stands, but the personal settings file of Claude Code, becomes the first commit of `{{main_branch}}`, `{{main_branch}}` exists as a branch and the branch `<id>` starts from that commit; the line still opens with no `stop:`, since git can undo a local commit too, and no task of the opening Case pushes `{{main_branch}}` to a remote (as set in cases 1109 and 1113).'
  change: the first commit on an unborn main branch adds .claude/settings.local.json to .git/info/exclude before git add -A
- slug: estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit
  set:
    status: pending
    purpose: Whether /sprint-open, on a main branch that holds no commit, has the first task line of the opening Case add .claude/settings.local.json to .git/info/exclude and commit the working tree as it stands onto that branch before git switch -c, and makes no commit and no push otherwise
  change: the Criterion replaced whole — the first commit adds .claude/settings.local.json to .git/info/exclude before git add -A
```

```tasks
- [ ] update `rule-skill-sprint-open`
- [ ] update `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit`
- [ ] `uv run --project .guppi guppi render`: `.claude/skills/sprint-open/SKILL.md`
- [ ] read `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit`
```

## Case 1114 — The lint test of the clean version keeps no exception

> **context:**
> `test_own_lint_passes_over_the_copy` of `.guppi/tests/test_ship.py` builds the clean version of this repository, runs its own `guppi render --sync` and then its `guppi lint`, and fails on each line lint prints. Case 1112 gave it one exception: while the `method` of `estimate-plan-mode-verified` in the working tree named `make test-plan-mode`, the test read that page live and passed over one lint line on `estimate-plan-mode-names-its-estimates`, the constant `WAITING_LINT_LINE` with its comment, which says a Case of a later session removes it. The librarian's run of session 0009 wrote the new `method` of `estimate-plan-mode-verified`: the live page names `uv run --project .guppi pytest .guppi/tests/test_spec.py .guppi/tests/test_prespec.py` and no `make` target, and its History line of 2026-11-30 records that change. The reading taken at the `/hi` of this session, in its ledger, says `uv run --project .guppi pytest .guppi/tests/test_ship.py -k own_lint` gave 1 passed, the exception did not apply and lint over the clean version printed no line. So the exception now passes over nothing, and the test can drop it: the constant, its comment, the read of the live page and the filter go, and the test asserts that lint prints no line at all. The import of `read_page` stays, since other tests of the file call it (Grep `read_page` over `.guppi/tests/test_ship.py` printed lines 62, 333, 561, 837, 845, 861, 1154, 1158, 1190, 1347, 1393 and 1523). The Criterion of `estimate-clean-branch-copy-passes-its-lint` holds a `－` line that states the exception as behaviour of the test; once the test drops it, that line is false, so this Case replaces the Criterion whole with the same text less that line, a choice of form. Its `purpose` ends with "once its sibling Estimate names pytest" and its `method` waits for the librarian's run of session 0009, which has passed; both state the old promise, so the same `update` sets them anew. Its other lines stand: the `method` of `estimate-plan-mode-verified` names pytest, its reading by hand reads the Spec at Retro, and it is still `passed` with its Criterion, as the live page shows. The Render of `rule-clean-branch`, read whole, describes the lint test as failing on each line lint prints and names no exception, so it stands. A Grep of `WAITING_LINT_LINE` over `{vault/wiki,.claude,.guppi/guppi,.guppi/tests}/**` printed `.guppi/tests/test_ship.py` and `vault/wiki/brief.md`; the brief is not read for this, and no other text names the exception. The ledger of this session holds no `error` lesson. The rule that governs is `rule-retro`, whose Render says a red test is never an expected red and is fixed or reverted: at `/hi` the test ran over the live tree and lint printed no line, which is what the test asserts once the exception is gone; this build ran no test, and the reading of the Estimate in this session is the run that shows it.
> The check of this file noted that the `－` line of the old Criterion on the exception is not carried: it is left out on purpose, and the new `－` line says the test passes over no line. Of the files the check listed as naming `.guppi/tests/test_ship.py`, none speaks of the lint test or its exception, and each stands: the other Estimates of `rule-clean-branch`, `estimate-plugin-install-writes-guppi-into-an-empty-project` and `estimate-sprint-plugin-ci-writes-a-clean-branch` speak, by their purpose lines, of other parts of the build, its style and tests (`estimate-clean-branch-copy-passes-its-style-and-tests`, whose purpose names the style commands and the tests, not lint), the install or CI; `estimate-case-build-reads-the-test-code-over-a-changed-text`, `insight-case-build-claims-the-output-of-a-run-it-did-not-make` and `lesson-case-build-context-claims-a-run-it-did-not-make` speak of how `case-guppi` builds a Case, and the claim above on the test rests on the reading of the ledger, not on a run of this build; `.guppi/guppi/ship.py` and `.guppi/guppi/codewrite.py` name the test file in their text and this Case changes neither. `vault/raw/2026-11-30/1154/cases/case-1113.md`, read whole, changes `rule-skill-sprint-open` and its Estimate of the first commit, no page or file of this Case, and stands.

> **problem:**
> The lint test of the clean version still carries an exception for a line that the librarian's run has removed, and the Criterion of its Estimate still states that exception.

> **recommend:**
> - Recommended: remove `WAITING_LINT_LINE`, its comment, the read of the live page and the filter from the test, and replace the Criterion of `estimate-clean-branch-copy-passes-its-lint` without its exception line, its `purpose` and `method` set anew.
> - Answer: ratified as built

> **given:**
> `.guppi/tests/test_ship.py`: the test `test_own_lint_passes_over_the_copy`, which loses its exception.
> **＋** `estimate-clean-branch-copy-passes-its-lint`: its Criterion is replaced whole, its `purpose` and `method` set anew.
> **＋** `.guppi/guppi/ship.py`: `guppi ship`, which builds the clean version.
> **＋** `rule-guppi-config`: its Render gives `guppi.toml` of the clean version.
> **＋** `estimate-plan-mode-verified`: the Estimate whose `method` the clean version writes.
> **＋** `estimate-plan-mode-names-its-estimates`: the Estimate whose lint line the exception passed over.
> **＋** `rule-clean-branch`: the rule that sets the lint test of the clean version.

> **when:**
> The test `test_own_lint_passes_over_the_copy` of `.guppi/tests/test_ship.py` builds the clean version of this repository from its working tree by `guppi ship` of `.guppi/guppi/ship.py` into an empty temporary folder, runs in it the `guppi render --sync` of that clean version, as the `SessionStart` hook of a project that installs GUPPI runs it, and then the `guppi lint` of that clean version, with no module of the command `ship`, as such a project runs it.

> **then:**
> The test fails on each line that `guppi lint` prints over the clean version, and on each line that the render prints on stderr.
> **＋** The render writes `guppi.toml` from the Render of `rule-guppi-config` of the clean version, so lint finds the file that page governs.
> **＋** On a page whose `children` names only pages that stay in this repository, such as a MOC, `guppi ship` writes `children` as an empty list, so lint finds the field that the schema of its category requires on a MOC.
> **＋** The `method` of `estimate-plan-mode-verified` names `pytest` with the test files of its pipeline and no `make` target, so the clean version writes it beside `estimate-plan-mode-names-its-estimates`.
> **＋** The reading by hand of `estimate-plan-mode-verified` reads the Spec of a session at its Retro and no transcript of a session.
> **＋** `guppi lint` over the clean version gives no `method` finding on `estimate-plan-mode-names-its-estimates`.
> **－** The test passes over no line that `guppi lint` prints, whatever the `method` of `estimate-plan-mode-verified` in the working tree names.
> **－** `estimate-plan-mode-verified` keeps its status `passed` and its Criterion.

```then
update:
- slug: estimate-clean-branch-copy-passes-its-lint
  set:
    status: pending
    purpose: Whether guppi lint over the clean version of this repository, after its own guppi render --sync, run as a project that installs GUPPI runs both, prints no line, the emptied children of a MOC and the reading by hand on rule-plan-mode included, with no line passed over
    method: uv run --project .guppi pytest .guppi/tests/test_ship.py -k own_lint
  change: the Criterion replaced whole — the test passes over no lint line, the exception for the old method of estimate-plan-mode-verified removed; purpose and method set anew
```

```tasks
- [x] `.guppi/tests/test_ship.py`: remove the constant `WAITING_LINT_LINE` and the comment above it, and from `test_own_lint_passes_over_the_copy` the read of the live page of `estimate-plan-mode-verified` and the filter of that line, so the test asserts that lint prints no line; the import of `read_page` stays.
- [ ] update `estimate-clean-branch-copy-passes-its-lint`
- [ ] read `estimate-clean-branch-copy-passes-its-lint`
```

## Case 1115 — A Case names the run behind an output or marks it as not run

> **context:**
> `case-guppi` has no tool that runs a command, yet a Case it builds can state what a run gives: what a command or a test prints over a state, how many tests a selection takes, how many lessons an Insight still holds. It takes such a claim from names, from lists or from the output of another state, and nothing in the Case says that the output was not run. In session 1353 the `context` of Case 1042 said how many tests `-k own_style` selects and the `context` of Case 1039 counted four live lessons where two were archived, and `/pre-spec` found both false; in session 0009 Case 1110 foresaw one line of `guppi lint` over the clean copy, the first run in Work Mode printed three, and Case 1112 replaced Case 1110 after the person had ratified it. These are the two lessons of `insight-case-build-claims-the-output-of-a-run-it-did-not-make`.
>
> The rule these claims break is `rule-agent-writing`: a claim is no wider than the output it rests on, and a count comes from the run that printed it. The Render of `rule-case-build` applies that rule to a claim about code (cases 869, 926), to a fact of the prompt (case 690.1), to the last output of a check an option rests on (case 798.2) and to a count of a search (cases 557.1, 636), but not to the forecast of a run or to a count read from a list on a page. The person chose that such a claim names the run whose output was read over the same state, or says plainly that it was not run and what it rests on, and that a task runs the command in Work Mode before the work that rests on it. A count read from a list on a page comes under the new sentences too; at `/pre-spec` the person chose that such a count always names the Glob or the Grep that printed it, with no form for a count not checked, since `case-guppi` can run that search itself and `rule-agent-writing` takes a count only from the run that printed it. A wrong forecast then stops Work Mode on the first condition of `vault/wiki/where-to-stop.md`, a ratified Case that turns out wrong, which holds today and does not change. Giving `case-guppi` a tool that runs a command was turned down: a run in Plan Mode reads the code before Work Mode changes it, as `rule-case-build` sets it (case 797.1), and the copy of Case 1110 stood only after the change.
>
> The new sentences go after the sentence of cases 869 and 926, which they extend; each sentence that `rule-case-build` holds on the four cases above stays true beside them. A Grep `^purpose:` over `vault/wiki/estimates/` with the glob `estimate-case-build-*.md` printed the 30 Estimates of `rule-case-build`; none checks the forecast of a run or the count of a list. `estimate-case-build-checks-the-finished-case` checks a claim of `context` about a search, its files and counts taken from the search run again before the answer, and its Criterion stands, since the new sentences leave that claim as it is and add the output of a run and the count of a list beside it. `estimate-case-build-reads-the-last-output-of-a-check` checks the sentence of case 798.2: before `case-guppi` recommends an option that rests on whether a check passes, it reads the last output of that check in the brief, or the `**After:**` line and `context` say that the output was not read, and the option may still be recommended; its Criterion stands, since the new sentences keep that mark as one form of an output not run and add the Work Mode task only where a task or the `then` of the Case rests on the output, which that Criterion does not speak of. `estimate-case-build-reads-a-prompt-fact-at-its-source` checks the sentence of case 690.1 on a fact, a count included, that the prompt or a message states; its Criterion stands, since the new sentences bind a claim that `case-guppi` makes itself, and a count or an output that the prompt states still enters only after it is read at its source. So the promise is a new Estimate, `estimate-case-build-marks-an-output-it-did-not-run`, read at Retro from the new Render in the Spec, as `estimate-case-build-names-a-stop-for-the-person` is; a Glob `vault/**/*output-it-did-not-run*` printed nothing, so the slug is free. The Insight is set `actioned` by this Case, in the form that Case 1088 used. Bound: `/pre-spec` stays as it is, since `ask-guppi` there already runs the search behind a count a `context` states (case 633.2). A Grep `\.claude/agents|"agents"\)|/ "agents"|agents/` over `.guppi/tests/` printed `test_agents.py`, `test_casecheck.py` and `test_guppi_package.py`, none of which reads the text of `.claude/agents/case-guppi.md`; `test_ship.py` ships the live repository, and `rule-case-build` has `core: true`, so each new sentence keeps its pointer in a bracket at its end, as `case-schema.md` sets it. The session's ledger holds no `error` lesson, so no line carries an `addresses` mark. Case 1116 is built at the same time and was not read; this Case does not rest on it.
>
> Of the files the check listed as naming what this Case changes, these speak of a claim or of the text of `rule-case-build`, were read, and stand. `estimate-clean-branch-ships-neutral-texts` asks that the rules of the clean version hold in any project: the new sentences name a run, a search, the brief, a ledger and `vault/wiki/where-to-stop.md`, which `rule-where-to-stop`, a page with `core: true`, renders, and name no past session. `insight-case-build-claims-what-code-does-without-reading-it` is the Insight of the sentence of cases 869 and 926, which stays as it is. `lesson-harness-empty-grep-taken-as-absence` is a lesson of the main agent on a claim of absence from one search, outside `case-guppi`, and stands. `vault/raw/2026-11-30/1154/cases/case-1113.md` and `vault/raw/2026-11-30/1154/cases/case-1114.md`, read whole, change `rule-skill-sprint-open`, `.guppi/tests/test_ship.py` and two Estimates, no page of this Case; Case 1114 already names the run behind its claim about the lint test, the reading of its `/hi` in the ledger, and stands. Case 1116, which the check listed as naming `rule-case-build`, is built at the same time as this Case, so its file was not read; this Case was bounded by the sentence of the prompt on it, a Frontier line closed by an edit of its end alone, and does not rest on it. `vault/raw/2026-11-30/1154/cases/case-1117.md`, read whole, changes `rule-case-check`, `.guppi/guppi/casecheck.py`, `.guppi/tests/test_casecheck.py` and another Insight, and sets that Insight `actioned` in the form this Case uses; it names `case-guppi` only as the agent whose stored lines the check compares, touches no page of this Case, and stands. The other listed files speak, by their purpose lines or paths, of other steps of `case-guppi`, of the main agent, of the checks of a Case file, of `/pre-spec` or of other skills, not of a claim of what a run gives, and stand.

> **problem:**
> A Case can state what a run prints, or how many items a list still holds, with no run behind it and no mark, so the person ratifies a guess as a fact and the guess fails at `/pre-spec` or in Work Mode.

> **recommend:**
> - **What a Case does with an output it did not run**
>   - Recommended: (a) name the run, or mark it as not run, and run it first in Work Mode.
>   - Answer: agreed, (a).
> - **Counts read from a list**
>   - Recommended: (b) also a count read from a list.
>   - Answer: agreed, (b).
> - **Change**
>   - Asked: at `/pre-spec`, drop the form of a count not checked: a count read from a list always names the Glob or the Grep that printed it, and the form of an output not run stays only for a command or a test that `case-guppi` cannot run.
>   - Taken: the new sentences, the `then` and the `purpose` of the new Estimate say so; the Estimates of the sentences of cases 798.2 and 690.1 are named in `context` and stand.

> **given:**
> `rule-case-build`: the rule of how `case-guppi` builds a Case; its Render gains the sentences on an output not run.
> **＋** `.claude/agents/case-guppi.md`: the prompt rendered from it.
> **＋** `estimate-case-build-marks-an-output-it-did-not-run`: the new check of the sentences.
> **＋** `insight-case-build-claims-the-output-of-a-run-it-did-not-make`: the Insight this Case actions.
> **＋** `rule-agent-writing`: the writing rule the claims break, which does not change.
> **＋** `vault/wiki/where-to-stop.md`: the stop of Work Mode on a ratified Case that turns out wrong, which does not change.

> **when:**
> `case-guppi`, with `.claude/agents/case-guppi.md` rendered from `rule-case-build`, builds a Case and states in a round, in `context` or in a text a task writes what a command or a test prints over a state, how many items a selection takes, or how many of the pages or items that a list on a page names are live.

> **then:**
> A claim of what a command or a test prints over a state, or of how many items a selection takes, names the run whose output `case-guppi` read over the same state, such as a reading in the brief or a line of a ledger.
> **＋** Otherwise that claim says in plain words that the output was not run, and names what it rests on.
> **＋** A count of the pages or items that a list on a page names, such as how many of them are live, names the Glob or the Grep of its own build that printed it.
> **＋** Where a task of the Case or its `then` rests on an output that was not run, a task line of the Case runs that command in Work Mode before the first task that rests on it.
> **＋** An output of that run that differs from the Case stops Work Mode on the first condition of `vault/wiki/where-to-stop.md` before work is built on it.
> **－** The promise of a `then`, which a reading of its Estimate checks, is no such claim.
> **－** `case-guppi` gets no tool that runs a command.

```then
create:
- slug: estimate-case-build-marks-an-output-it-did-not-run
  ref: rule-case-build
  kind: QA
  purpose: Whether case-guppi states what a command or a test prints or how many items a selection takes only with the run behind it or a plain mark that it was not run, takes a count of a list only from the Glob or the Grep that printed it, and gives a task that runs such a command first in Work Mode where the Case rests on it
  method: 'by hand at Retro of the session that changes it: the new Render of rule-case-build in the Spec, read against the Criterion, recorded in the estimate line'
  tags:
  - session
  - workflow
  - harness
  - case-build
update:
- slug: rule-case-build
  replace:
  - old: a claim about code you did not read stays out of the Case (as set in cases 869 and 926).
    new: 'a claim about code you did not read stays out of the Case (as set in cases 869 and 926). A claim of what a run gives — what a command or a test prints over a state, or how many items a selection takes — stands in a round, in `context` or in a text a task writes only in one of two forms: it names the run whose output you read over the same state, such as a reading in the brief or a line of a ledger, or it says in plain words that the output was not run and names what it rests on (as set in case 1115). A count of the pages or items that a list on a page names, such as how many of them are live, always names the Glob or the Grep of this build that printed it, since you can run that search yourself (as set in case 1115). Where a task of the Case or its `then` rests on an output that was not run, a task line of the Case runs that command in Work Mode before the first task that rests on it, so that an output that differs from the Case stops Work Mode on the first condition of `vault/wiki/where-to-stop.md` before work is built on it (as set in case 1115). The promise of a `then`, which a reading of its Estimate checks, is no such claim (as set in case 1115).'
  change: a claim of what a run gives names the run behind it or says that it was not run, a count read from a list names the search that printed it, and a task runs that command first in Work Mode
- slug: insight-case-build-claims-the-output-of-a-run-it-did-not-make
  set:
    status: actioned
    addressed_by: decision-case-1115
  change: 'actioned: rule-case-build has a claim of what a run gives name the run behind it or say that it was not run, and a task run that command first in Work Mode (case 1115)'
```

```tasks
- [ ] update `rule-case-build`
- [ ] `uv run --project .guppi guppi render`: `.claude/agents/case-guppi.md`
- [ ] create `estimate-case-build-marks-an-output-it-did-not-run`
- [ ] read `estimate-case-build-marks-an-output-it-did-not-run`
- [ ] update `insight-case-build-claims-the-output-of-a-run-it-did-not-make`
```

## Case 1116 — The Frontier Insight is closed as the guard leaves it

> **context:**
> A closed line of a session's `frontier.md` carries two marks: the box at its start, `[x]` or `[-]`, and the closer at its end. The main agent used to edit only the end of the line, so the box stayed `[ ]` and `/pre-spec` printed the line as open. Two fixes stand. The `PreToolUse` hook of `rule-frontier-hook`, `.guppi/guppi/frontierguard.py`, refuses any `Edit`, `Write` or `MultiEdit` that would leave an open box beside a closer, or a closed box with no closer, judged by `open_box_closers` and `closed_boxes_without_closer` of `.guppi/guppi/prespec.py` (cases 1012, 1069.2). The Frontier paragraph of `orchestration.md` tells the agent to change the box and the closer in one `Edit` of the whole line (case 1088). Case 1088 set `insight-orchestration-frontier-closer-leaves-the-box-open` to `actioned`, and the librarian reopened it on 2026-11-29 with the child `lesson-orchestration-frontier-closer-edited-at-the-tail-alone`. That lesson's trigger says the guard refused the edit of the tail and the next `Edit` of the whole line passed: the line was never left half closed, so the harm the Insight names did not recur, only one refused call did. The person chose to close the Insight as it stands, with no change of code or text. The rule that governs this is `rule-insights-schema`: an `update` actions an Insight, `actioned` requires `addressed_by`, and a decision of this session is written as the bare slug `decision-case-1116`, since its page is written only at the librarian's run (case 712); the same rule says a new lesson of the same root cause reopens it, which the person accepted. The Case creates no Estimate and replaces no Criterion, since it changes no behaviour: its `when` and `then` state the behaviour it relies on, and the change of the Insight's status is bookkeeping, held by its `update` task, not by `then`. `estimate-frontier-hook-refuses-an-open-box-with-a-closer` of `rule-frontier-hook`, `passed` on 2026-11-26, checks only that behaviour: its Criterion promises that the hook refuses an edit that leaves the box and the closer apart, and its `method`, `uv run --project .guppi guppi test` over `.guppi/tests/test_frontierguard.py`, reads the hook, not the Insight. That is enough, since closing the Insight rests only on the guard still holding, and the Case changes neither the hook nor that promise, so its Criterion stands. The `update` itself lands at the librarian's run, a moment after Work Mode, so no box of Work Mode reads it; as `case-schema.md` sets for a check of that moment, it is left to the `uv run --project .guppi guppi check` of the librarian's run, which the brief reports (case 606.1), and `rule-insights-schema` sets that `guppi lint` reads its schema for every Insight page, a schema that requires `addressed_by` on an `actioned` one; the other Estimate of that page, `estimate-frontier-hook-refuses-a-shell-command-on-the-frontier`, speaks of shell commands and is left alone. A Grep for the slug of the Insight over `{vault/wiki,.claude,.guppi}/**` printed `vault/wiki/backlog.md`, `vault/wiki/log.md` and `vault/wiki/lessons/lesson-orchestration-frontier-closer-edited-at-the-tail-alone.md`: `backlog.md` is written by the librarian's run and drops the line once the Insight is no longer `open`, `log.md` is history, and the lesson's `insight` field stays true. No test of `.guppi/tests/` reads the page of the Insight live: a Grep for `(REPO|ROOT|repo_root|parents\[\d\]).{0,60}(vault|wiki)` over `.guppi/tests/` printed `test_ship.py`, `test_generate.py`, `test_materialize.py`, `test_schemas.py`, `test_case_schema.py` and `test_orchestration.py`, and the lines it matched there read the `schema.yaml` of a category, `case-example.md`, `orchestration.md` or `estimate-plan-mode-verified.md`, no Insight page. The session's ledger holds no `lesson[error]` line, so this Case carries no `{addresses:}` mark. `vault/raw/2026-11-30/1154/cases/case-1115.md`, read whole once its build ended, changes `rule-case-build`, its new Estimate and another Insight, no page of this Case, and sets nothing at the moment a Frontier line closes. Its new sentence asks that a claim of what a run gives name the run behind it, and each claim of this `context` about a search names the search that printed it, so nothing of it is changed here.

> **problem:**
> The Insight stands `open` in the backlog though the guard already keeps the box and the closer of a Frontier line together, and its latest lesson shows only a refused call, not a line left half closed.

> **recommend:**
> - **What the Case does about the Insight**
>   - Recommended: (a) mark it handled as it stands, with no change of code or text.
>   - Answer: agreed, (a).

> **given:**
> `insight-orchestration-frontier-closer-leaves-the-box-open`: the Insight this Case actions.
> **＋** `rule-frontier-hook`: the guard that refuses an edit leaving the box and the closer apart.
> **＋** `raw/<date>/<hi HHMM>/frontier.md`: the Frontier of a session, whose lines the main agent closes.
> **＋** `rule-insights-schema`: the rule that sets how an Insight is actioned and reopened.

> **when:**
> The main agent closes a line of `raw/<date>/<hi HHMM>/frontier.md` by an edit.

> **then:**
> The hook of `rule-frontier-hook` refuses an edit that leaves the box and the closer of the line apart, and an edit of the whole line passes.
> **－** The hook of `rule-frontier-hook` and the text of `rule-insights-schema` do not change.

```then
update:
- slug: insight-orchestration-frontier-closer-leaves-the-box-open
  set:
    status: actioned
    addressed_by: decision-case-1116
  change: 'actioned: the hook of rule-frontier-hook already refuses an edit that leaves the box and the closer apart, and the lesson that reopened the Insight shows a refused call, not a line left half closed (case 1116)'
```

```tasks
- [ ] update `insight-orchestration-frontier-closer-leaves-the-box-open`
```

## Case 1117 — The check refuses a fence that holds a line of another Case

> **context:**
> When the main agent shows a Case, the fence of its `ratification` must hold the ledger lines as the summary of its `case-guppi` holds them; `rule-orchestration` says so, and the `Stop` check of `rule-case-check` compares each shown fence with the lines that `case-guppi` stored. In session 2135 the agent showed Cases 1102 and 1103 again in one reply and wrote under Case 1103 a fence that held the line of Case 1102, by copying the first fence of the reply; this is `lesson-orchestration-batch-showing-copies-the-fence-of-the-wrong-case`, the child that set `insight-orchestration-writes-from-its-own-reading` from `actioned` back to `open` on 2026-11-29. Its two older lessons were closed by case 923, which added the sentence of `rule-orchestration` on a fact of a subagent read in its transcript.
>
> The check let the wrong fence through. I read `showings`, `list_showing`, `without_ratification`, `fence_ledger_lines`, `shows_sections`, `is_short_form`, `against_store` and `stop` of `.guppi/guppi/casecheck.py`, and `split_cases`, `quoted_sections` and `in_family` of `.guppi/guppi/materialize.py`. `list_showing` takes a fence under a top-level heading as a list showing whenever a line names an id other than the heading's own, whatever that id is. So under the heading of Case 1103 the line of Case 1102 became the showing of a "sub-case" 1102; `showings` keeps the showing of Case 1102 under its own heading by `setdefault`, so the stray line was compared with nothing, and Case 1103, with no other section shown, was not compared at all. The Spec hook reads a showing by the same `showings`, through `find_showing` of `.guppi/guppi/ratified.py`, which I read.
>
> The person chose to fix the check only and to close the Insight. `list_showing` will read a fence as a list showing only where each id its lines name is the heading's Case or one of its sub-cases, by `in_family` of `.guppi/guppi/materialize.py`, the reading that `{supersedes:case N}` uses and that `casecheck.py` already imports; so the task adds no second copy of that judgment. Otherwise the Case is compared whole, and its `ratification` differs from the stored one, the refusal that a differing fence gets today. `in_family` takes sprint ids too, since `kir-plugin-12.1` starts with `kir-plugin-12.`. No sentence of `rule-orchestration` changes: its sentence that the fence holds the lines as the summary holds them stays true. A general sentence about copying from a source was turned down, since it would repeat that sentence, the sentence of case 923 and `rule-agent-writing`.
>
> The promise is a new Estimate, `estimate-case-check-refuses-a-fence-with-another-cases-line`, checked by a test; a Glob `vault/**/*another-cases-line*` printed nothing, so the slug is free. A Grep `^purpose:` over `vault/wiki/estimates/` with the glob `estimate-case-check-*.md` printed 29 Estimates of `rule-case-check`. Only `estimate-case-check-shows-only-the-checked-case` speaks of the comparison of a shown fence. Its Criterion stands: its line on a list showing speaks of a fence that holds the lines of the heading's sub-cases, which is still read the same way. It says nothing of a line of another Case, so a choice of form put the new behaviour in an Estimate of its own. `rule-case-check` gets an `update` with only a `change`: its Purpose already says that a Case is not shown with another `ratification` than the one that passed the checks, and the stray line is such a `ratification`. The Insight is set `actioned` in the form of Case 1115, and the cascade of `generate` then archives its lesson, as it does for any Insight set `actioned`.
>
> A Grep `list showing|list_showing|whose id a line names|each sub-case it names` over the glob `{vault/wiki,.claude,.guppi/guppi}/**` printed `.guppi/guppi/casecheck.py`, `.guppi/guppi/ratified.py`, `estimate-case-check-shows-only-the-checked-case`, `estimate-orchestration-showing-example-passes-the-check`, `log.md` and the History of `rule-case-check`. The docstrings in `casecheck.py` change with the code. The docstring of `find_showing` in `ratified.py` speaks of a sub-case named in a list showing and stays true. `estimate-orchestration-showing-example-passes-the-check` reads the example of `orchestration.md` as the showing of each sub-case it names, and stands. A Grep `showings|find_showing|list_showing` over `.guppi/tests/` printed 11 hits in `test_casecheck.py` and 1 in `test_orchestration.py`. `test_orchestration.py` reads the live `orchestration.md` and runs `showings` over its example, whose fence under Case 7 names only 7.1 and 7.2, so it passes after the change. The list tests of `test_casecheck.py` show fences of sub-cases 9.1 and 9.2 under Case 9, which also stay in the family. The other `Stop` hooks in `.claude/settings.json` are `guppi ledger`, `guppi ratified`, `guppi context`, `guppi onward` and `guppi onward --plan`; only `guppi ratified` reads a showing, by the same `showings`. The session's ledger holds no `error` lesson, so no line carries an `addresses` mark.
>
> Of the files that the check listed as naming what this Case changes, these speak of the showing of a Case, of its comparison or of a Case id. I read them, and they stand. `estimate-spec-write-copies-the-ratified-case` refuses a last showing that differs from the stored text by the one comparison imported from `casecheck.py`, and a fence with a line of another Case now differs. `estimate-orchestration-shows-the-clean-cases-of-a-batch-first` says that a refusal for a showing that differs from the stored text sends no Case back, and the new refusal is of that kind. `estimate-orchestration-shows-the-built-case` has the main agent show the `ratification` as the summary holds it, which this Case leaves as it is. `estimate-ratification-case-id-carries-the-sprint` asks every reader of a Case id to take both forms, and `in_family` does. `estimate-clean-branch-code-holds-pointers-only-in-brackets` asks each pointer in code and tests to stand in a bracket of its own, which the new docstrings keep. `vault/raw/2026-11-30/1154/cases/case-1113.md`, read whole, changes `rule-skill-sprint-open` and names `.claude/settings.json` only through its personal sibling file, so it does not touch this Case. `vault/wiki/orchestration.md` is the Render of `rule-orchestration`, which I read, and `vault/wiki/backlog.md` lists the Insight, which leaves the list once it is `actioned`. The other listed files speak of other checks of a Case file, of `case-guppi`, of `/pre-spec`, of the ledger, of the settings file or of other hooks, not of the comparison of a shown fence, and stand.

> **problem:**
> A shown Case whose fence holds a ledger line of another Case passes the check, so the person can ratify a Case while looking at lines that are not its own.

> **recommend:**
> - **What this Case changes**
>   - Recommended: (a) fix the check only, and close the Insight.
>   - Answer: agreed, (a).

> **given:**
> `rule-case-check`: the rule of the check of a shown Case.
> **＋** `.guppi/guppi/casecheck.py`: the `Stop` check, whose `list_showing` changes.
> **＋** `.guppi/guppi/ratified.py`: the Spec hook, which reads a showing by the same `showings`.
> **＋** `.guppi/tests/test_casecheck.py`: the tests of the check, which gain one test.
> **＋** `estimate-case-check-refuses-a-fence-with-another-cases-line`: the new check of the behaviour.
> **＋** `insight-orchestration-writes-from-its-own-reading`: the Insight this Case actions.
> **＋** `rule-orchestration`: the rule that the fence holds the lines as the summary holds them, which does not change.

> **when:**
> `Stop` fires after a reply of the main agent that shows a Case under `## Case N —` with at least one of its sections, and the fence of its `ratification` holds a ledger line that names a Case that is neither N nor one of its sub-cases, as `.guppi/guppi/casecheck.py` reads it.

> **then:**
> The check compares Case N whole with the Case N that `case-guppi` stored, its `ratification` included, so the line of the other Case is a difference and the reply exits 2 with a reason that names Case N.
> **＋** A fence under the heading of Case N whose lines name only N and its sub-cases is read as before, as the showing of each sub-case it names.
> **＋** The Spec hook `.guppi/guppi/ratified.py` reads a showing by the same `showings` of `.guppi/guppi/casecheck.py`, so at ratification such a fence is no list showing either.
> **－** The other Case that the stray line names is still compared under its own heading, as before.

```then
create:
- slug: estimate-case-check-refuses-a-fence-with-another-cases-line
  ref: rule-case-check
  kind: QA
  purpose: Whether the Stop check refuses a shown Case whose ratification fence holds a ledger line of a Case that is neither that Case nor one of its sub-cases, and still reads a fence of its sub-cases as their showing
  method: uv run --project .guppi pytest .guppi/tests/test_casecheck.py -k "line_of_another_case or stop_list"
  tags:
  - hooks
  - harness
  - workflow
update:
- slug: rule-case-check
  change: the Stop check reads a fence under a Case heading as a list showing only when each line names that Case or one of its sub-cases; a line of another Case is a difference of the Case of the heading
- slug: insight-orchestration-writes-from-its-own-reading
  set:
    status: actioned
    addressed_by: decision-case-1117
  change: 'actioned: the Stop check of rule-case-check refuses a shown fence that holds a line of another Case; the rules already say the fence is copied from the summary and a fact of a subagent is read in its transcript (case 1117)'
```

```tasks
- [ ] update `rule-case-check`
- [x] `.guppi/guppi/casecheck.py`: `list_showing` reads a fence as a list showing only when each id its lines name is the heading's Case or one of its sub-cases, by `in_family` of `.guppi/guppi/materialize.py`, and otherwise returns nothing, so that `showings` compares the Case whole; the docstring of `list_showing` and the module docstring on the list of a showing say so.
- [x] `.guppi/tests/test_casecheck.py`: a test `test_stop_list_a_line_of_another_case_under_a_heading_is_refused` shows a batch where the fence under the heading of one stored Case holds a line of another stored Case, and asserts exit 2 and a reason that names the Case of the heading; the list tests of sub-cases still pass.
- [ ] create `estimate-case-check-refuses-a-fence-with-another-cases-line`
- [ ] read `estimate-case-check-refuses-a-fence-with-another-cases-line`
- [ ] update `insight-orchestration-writes-from-its-own-reading`
```

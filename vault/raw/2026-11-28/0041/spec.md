<!-- approved 01:14:12 · session 1118623f -->

# Session 0041 — the live check of Case 1087 on the first Plan Mode of the new code

<!-- map: written by guppi ratified from the Cases below -->

**Map of the Cases** — cut from the Cases below, which follow whole; each box copies the box of its task line below and is no task of its own.

| Case | Name | ⛔ open stops | 🔍 open checks |
|---|---|---|---|
| 1090 | The tag prod-0.4.0 is pushed and its run of prod.yml is read | 0 | 0 |
| 1091 | The tests of plan_path build their paths for the machine they run on | 0 | 0 |

```mermaid
flowchart TD
    c1090["🧩 1090 — The tag prod-0.4.0 is pushed and its run of prod.yml is read"]
    c1091["🧩 1091 — The tests of plan_path build their paths for the machine they run on"]
    c1090 --> c1091
```

- 🧩 **1090 — The tag prod-0.4.0 is pushed and its run of prod.yml is read** · `vault/raw/2026-11-28/0041/cases/case-1090.md`
  - [ ] update `rule-clean-branch` — the tag prod-0.4.0 pushed by the owner on the last commit of plugin, so that a run of prod.yml tests the clean copy before it commits
  - [x] `uv run --project .guppi pytest .guppi/tests/test_ship.py -k own_style` and `uv run --project .guppi pytest .guppi/tests/test_ship.py -m live -k own_tests`, on this machine, before the stop
  - [x] stop: `! git push origin plugin`, `! git tag prod-0.4.0 plugin` and `! git push origin prod-0.4.0`, run by the owner by hand; the agent gives the three commands whole and goes on after the owner says they ran
  - [x] `gh run watch` on the run of `prod.yml` that the tag starts, then `gh run view --log` of that run, kept for the reading of `estimate-clean-branch-prod-commits-only-a-tested-copy`
- 🧩 **1091 — The tests of plan_path build their paths for the machine they run on** · `vault/raw/2026-11-28/0041/cases/case-1091.md`
  - [ ] update `rule-event-log` — the tests of plan_path in test_event.py and test_gate.py build their paths by Path, with the separator of the machine where they run, so that they pass on the Linux runner of prod.yml
  - [x] `.guppi/tests/test_event.py`: `test_a_long_file_path_stays_whole_and_plan_path_finds_it` builds its plan path as `str()` of a `Path` made from parts written with `/`, still longer than 80 characters, and keeps its assertions.
  - [x] `.guppi/tests/test_gate.py`: `test_plan_path_takes_the_last_line_under_claude_plans` builds each path of its event log as `str()` of a `Path` made from parts written with `/`, and keeps its assertions.
  - [x] `uv run --project .guppi pytest .guppi/tests/test_event.py .guppi/tests/test_gate.py`, `uv run --project .guppi pytest .guppi/tests/test_ship.py -k own_style` and `uv run --project .guppi pytest .guppi/tests/test_ship.py -m live -k own_tests`, on this machine, before the commit
  - [x] `git commit` of the two test files on `plugin`, after the three runs pass
  - [x] stop: `! git push origin plugin`, `! git tag prod-0.4.1 plugin` and `! git push origin prod-0.4.1`, run by the owner by hand; the agent gives the three commands whole and goes on after the owner says they ran
  - [x] `gh run watch` on the run of `prod.yml` that the tag starts, then `gh run view --log` of that run, kept for the reading of `estimate-clean-branch-prod-commits-only-a-tested-copy`

<!-- /map -->

## Case 1090 — The tag prod-0.4.0 is pushed and its run of prod.yml is read

> **context:**
> The workflow `.github/workflows/prod.yml` builds the clean version of GUPPI with `guppi ship` and commits it to the branch `prod`. It runs on a push to `main` or on a push of a tag `prod-*`. The last run was on the tag `prod-0.3.0`: `estimate-sprint-plugin-ci-writes-a-clean-branch` passed on it on 2026-11-03 (its `## Result`), and the brief gives the last commit of `origin/prod` as of 2026-11-03. Case 1042.1 later added a step that runs `uv run --project .guppi pytest .guppi/tests/test_ship.py -k own_style` and `-m live -k own_tests` before the commit, and `estimate-clean-branch-prod-commits-only-a-tested-copy` waits for a run whose step `guppi ship` exits 0. No tag came after that change: `.git/refs/tags/` holds `prod-1`, `prod-2`, `prod-0.2.0` and `prod-0.3.0`, and `origin/plugin` (`6c948272`) is behind the head of `plugin` (`73d47b11`). So `rule-clean-branch` stays `draft` and the milestone The clean branch stays open. The person asked for what can be done now, and chose the tag `prod-0.4.0`. The person first chose a push by the agent after the person's word, and then, at `/pre-spec`, a push by the owner by hand.
> `rule-github-repository` says that only the owner pushes, by hand, by `! git push`, the one other push being that of the workflow to `prod`, and that a session pushes nothing during a sprint; the milestone item of `entity-sprint-plugin` also says that the owner pushes. `/pre-spec` found that the first build, where the agent ran the push, broke that rule. So the agent pushes nothing: the task that opens with `stop:` (condition 4 of `where-to-stop.md`) waits for the owner's action, and the agent gives the commands whole, to type after `!`, as that file sets for commands the person runs by hand. Neither page changes, since the Case now keeps both. Before the stop, Work Mode runs the two test commands of the workflow on this machine. The brief's last reading of `uv run --project .guppi guppi test` was "exit 0, 2074 passed, 6 skipped, 2 deselected", which does not show whether the `live` test ran. This machine runs Windows and the runner `ubuntu-latest` runs Linux, so a local pass does not prove the run passes. A run that fails writes nothing to `prod`, as `prod.yml` sets it. The `When` and the `method` of the Estimate take only a run whose step `guppi ship` exits 0. So the reading is `failed` only when one of the two test steps fails on such a run. A run that stops earlier, at `guppi ship` or at `claude plugin validate`, gives no reading, and the Estimate waits for a later run.
> Choice of form: the Case changes no text of a page. It anchors the push on an `update` of `rule-clean-branch` whose one key is `change`, which `case-schema.md` lists as one line for History. `update` of `.guppi/guppi/generate.py` applies such an entry: the key `change` counts as content, so the entry passes the test for an update with no content; then it writes the History line `updated: <change>` and saves the page. The lift of an `update` in `.guppi/guppi/materialize.py` marks it incomplete when it lacks `change`, which this one holds. The Case gives no `update` to an Estimate. The Criterion of `estimate-clean-branch-prod-commits-only-a-tested-copy` already reads such a run: its `When` is a push of a tag `prod-*` whose `guppi ship` exits 0, and its `Then` covers the two test steps and the refusal to write `prod`. So it stands and checks this Case. This session neither creates nor updates that Estimate. So the Retro of this session takes its reading by the first sentence of the paragraph on readings of `.claude/skills/retro/SKILL.md`, which takes the readings of the Estimates whose work is finished and that the session neither creates nor updates. The sprint page needs no change either: `plain_or_item`, `item_statuses` and `is_done` of `.guppi/guppi/sprint.py`, and the milestone loop after them, tick an item when each page it names before the dash is `built`, `passed` or `archived`, and show a milestone whose items are all ticked as `### [x]`. So the milestone closes on its own when `rule-clean-branch` turns `built`. `estimate-sprint-plugin-ci-writes-a-clean-branch` has passed and is not `once: true`, and this Case does not touch it.
> The six Estimates of `entity-sprint-plugin` that the main agent found readable are no part of this Case. A reading needs no Case. By `.claude/skills/retro/SKILL.md`, an Estimate of the live sprint page whose work is done is read by the Retro of the session that finishes its work, and once its event has come a later session reads it. So the main agent can take them as Work readings, or Retro takes them, each after its event is read at its source. This Case does not judge whether each event has come.
> A Grep `git push|git tag` over `{vault/wiki/rules,.claude,.guppi/guppi}/**` printed `.claude/skills/sprint-open/SKILL.md`, `.claude/skills/merge-main/SKILL.md`, `rule-skill-sprint-open`, `rule-skill-merge-main` and `rule-github-repository`. The skills and their rules set the pushes of their own steps, not this one. `rule-github-repository` binds this one, and the Case keeps it as the paragraph above says: the owner pushes `plugin` and the tag by hand, and only the workflow writes `prod`. The Case creates no page, so no vault query runs. The ledger of the session holds no `error` lesson.
> The version `0.4.0` rests on `.guppi/guppi/ship.py`: `version` lists the tags `prod-*` merged into `HEAD` by `git tag --list prod-* --merged HEAD`, keeps those that `VERSION_TAG` takes as `prod-x.y.z`, and returns the highest number. `manifest` writes that number as the `version` of `.claude-plugin/plugin.json`, and `main` exits 1 with no such tag, after it returns 1 on a page that `drafts` reports. The check of the file listed the pages and files that name `rule-clean-branch`, `guppi ship`, `ship.py`, `test_ship.py` and `settings.json`. By its purpose, `estimate-clean-branch-copy-passes-its-style-and-tests` speaks of the two test commands this Case runs, and `estimate-clean-branch-installs-as-a-plugin` speaks of the step `claude plugin validate` of the run, so both were read. Both are `passed`, their Criteria speak of the build and of those steps as they stand, and this Case changes neither, so both stand. The other files of that list speak of other parts of the build, of the install or of other hooks, which this Case does not change.

> **problem:**
> The step of `prod.yml` that tests the clean copy before the commit has never run on GitHub, so its Estimate stays `pending`, `rule-clean-branch` stays `draft` and the milestone The clean branch stays open.

> **recommend:**
> - **The version of the new tag**
>   - Recommended: (a) `prod-0.4.0`.
>   - Answer: agreed, (a).
> - **Who pushes, and when the run is read**
>   - Recommended: (a) the agent runs the two test commands on this machine, then pushes `plugin` and the tag after the person's word, waits for the run and keeps its log for the reading in this session.
>   - Answer: agreed, (a).
> - **Change**
>   - Asked: at `/pre-spec`, the owner pushes by hand, by `!`, as `rule-github-repository` sets it, in place of a push by the agent; neither that rule nor the sprint page changes.
>   - Taken: the task that opens with `stop:` waits for the owner's action. Work Mode runs the two local tests, then stops and gives the commands whole. The owner runs them, and the agent then watches the run and keeps its log. A `failed` reading now comes only from a failed test step on a run whose `guppi ship` exited 0.

> **given:**
> `rule-clean-branch`: the rule of the clean version, which gains a History line.
> **＋** `.github/workflows/prod.yml`: the workflow that a push of a tag `prod-*` starts.
> **＋** `.claude-plugin/plugin.json`: the manifest of the clean version, which takes the version of the tag.
> **＋** `.guppi/tests/test_ship.py`: the tests that the workflow selects by `-k own_style` and by `-m live -k own_tests`.
> **＋** `estimate-clean-branch-prod-commits-only-a-tested-copy`: the Estimate that reads the run.
> **＋** `rule-where-to-stop`: a task that opens with `stop:` waits for the person, and commands the person runs by hand are given whole.
> **＋** `rule-github-repository`: only the owner pushes, by hand.

> **when:**
> In Work Mode, the owner pushes `plugin` by hand, puts the tag `prod-0.4.0` on the last commit of `plugin` and pushes the tag to GitHub, and the push of the tag starts a run of `.github/workflows/prod.yml`.

> **then:**
> The run builds the clean version, whose `.claude-plugin/plugin.json` holds the version `0.4.0`, runs the tests of `.guppi/tests/test_ship.py` selected by `-k own_style` and by `-m live -k own_tests` on its Linux runner, and commits to `prod` only when each step passes.
> **＋** Before it stops for the owner, the agent runs the same two test selections on this machine, then gives the owner each command whole, to type after `!`.
> **＋** After the owner's push, the agent waits for the end of the run and keeps the output of `gh run view --log` of that run for the reading of `estimate-clean-branch-prod-commits-only-a-tested-copy`.
> **－** The agent runs no `git push` and no `git tag` itself.
> **－** A run where `guppi ship` exits 0 and one of the two test steps fails writes nothing to `prod`, and the reading of the Estimate is `failed`.
> **－** A run that stops before the two test steps, at `guppi ship` or at `claude plugin validate`, gives no reading, and the Estimate stays `pending` for a later run.

```then
update:
- slug: rule-clean-branch
  change: the tag prod-0.4.0 pushed by the owner on the last commit of plugin, so that a run of prod.yml tests the clean copy before it commits
```

```tasks
- [ ] update `rule-clean-branch`
- [x] `uv run --project .guppi pytest .guppi/tests/test_ship.py -k own_style` and `uv run --project .guppi pytest .guppi/tests/test_ship.py -m live -k own_tests`, on this machine, before the stop
- [x] stop: `! git push origin plugin`, `! git tag prod-0.4.0 plugin` and `! git push origin prod-0.4.0`, run by the owner by hand; the agent gives the three commands whole and goes on after the owner says they ran
- [x] `gh run watch` on the run of `prod.yml` that the tag starts, then `gh run view --log` of that run, kept for the reading of `estimate-clean-branch-prod-commits-only-a-tested-copy`
```

## Case 1091 — The tests of plan_path build their paths for the machine they run on

> **context:**
> The tag `prod-0.4.0` of Case 1090 started run 46128328265 of `.github/workflows/prod.yml` on its runner `ubuntu-latest`. In the saved log of that run, `guppi ship` passed, `claude plugin validate` passed with warnings, `-k own_style` printed 4 passed, and the test `test_own_tests_pass_over_the_copy` failed: the own tests of the clean copy printed 2 failed, 1981 passed, 16 skipped. So the run wrote nothing to `prod`. The two failed tests are `test_a_long_file_path_stays_whole_and_plan_path_finds_it` of `.guppi/tests/test_event.py`, where `plan_path` returned None, and `test_plan_path_takes_the_last_line_under_claude_plans` of `.guppi/tests/test_gate.py`, where the result of `plan_path` had no `name`. `is_plan_file` of `.guppi/guppi/ledger.py` takes a `.md` file whose folder is `plans` inside `.claude`, judged by the parts of a `Path`, and `plan_path` builds that `Path` from the text after `tool Write:`, `tool Edit:` or `tool MultiEdit:` of a line of the event log. On Linux a `Path` splits only on `/`, and both tests write their paths by hand with backslashes, so on Linux each path is one name and no plan file is found. On Windows both tests pass. The step that runs these tests on Linux came with Case 1042.1, and no tag came after it before `prod-0.4.0`, so they never ran on Linux before.
> The code is right for real input. The hooks reference of Claude Code, https://code.claude.com/docs/en/hooks, gives `file_path` of Write and Edit as an absolute path such as `/path/to/file.txt`, and says that on Windows it comes with backslashes. So the event log of a Linux or macOS machine holds `/` paths, which `Path` splits there. The person chose to fix the tests and not the code. Each test builds its paths by `Path` from parts written with `/`, and gives the event log `str()` of that `Path`: on Windows that text has backslashes, as Claude Code writes it there, and on Linux it has `/`. The long plan path of `test_event.py` stays longer than 80 characters, so the test still checks the whole path. Its last assertion compares `str(found)` with `str()` of the same text built again as a `Path`, which holds on both systems. The person also chose to leave `.github/workflows/checks.yml` as it is, on `windows-latest`. So the run of a tag of `prod.yml` stays the one place where the tests run on Linux, and the line of `estimate-clean-branch-prod-commits-only-a-tested-copy` that says `checks.yml` does not change still holds.
> For the push, the Case keeps the steps of Case 1090 and of `rule-github-repository`: only the owner pushes, by hand, by `! git push`, so the task that opens with `stop:` waits for the owner, and the agent gives each command whole, as `rule-where-to-stop` sets it for commands the person runs. The person chose a new tag `prod-0.4.1` on the new commit, and `prod-0.4.0` stays on the commit where it failed. `version` of `.guppi/guppi/ship.py` lists the tags `prod-*` merged into `HEAD`, keeps those that `VERSION_TAG` takes, and returns the highest number, so the new commit gets the version `0.4.1` though `prod-0.4.0` is in its history too.
> Choice of form: the Case changes no text of a page. Both test files are listed in `implementation_ref` of `rule-event-log`, whose Purpose names the job of naming the plan file of the session from the `tool Write:` and `tool Edit:` lines of the event log. So the Case anchors on an `update` of `rule-event-log` whose one key is `change`, a History line, as Case 1090 did with `rule-clean-branch`. `.guppi/tests/test_gate.py` is also listed by `rule-ledger-write` and `rule-retro-commit`, and the change to it is a fix of the test data and no behaviour of those rules, so neither gets a line.
> The Estimate that checks this Case is `estimate-clean-branch-prod-commits-only-a-tested-copy`, which is `pending`. Its `When` is a push of a tag `prod-*` whose step `guppi ship` exits 0, and its `Then` says that each of the two test selections exits 0 on the runner `ubuntu-latest` on a commit whose clean version passes the commands of the keys `style` and `test` of `guppi.toml`. The run of `prod-0.4.1` is such a reading, so its Criterion stands and this Case gives it no `update`. Its `method` reads the output of `gh run view --log` of that run. The two Estimates of `rule-event-log` run these test files by their `method`. `estimate-event-log-keeps-the-whole-path` promises that the event log keeps a path longer than 80 characters whole and that `plan_path` finds such a plan file, and `estimate-event-log-records` promises the lines of the event log and the marks of the gate. Neither behaviour changes, and both stay `passed` with their Criteria. `estimate-clean-branch-copy-passes-its-style-and-tests` is `passed` and speaks of the same two test selections, and this Case does not change what they check. The ledger of the session holds no `error` lesson.

> **problem:**
> Two tests of `plan_path` write their paths with Windows backslashes, so they fail on the Linux runner of `prod.yml`, and the run of `prod-0.4.0` wrote nothing to `prod`.

> **recommend:**
> - **Where the fix goes**
>   - Recommended: (a) fix the tests, so that each one builds its paths with the separator of the machine where it runs.
>   - Answer: agreed, (a).
> - **A Linux runner in checks.yml**
>   - Recommended: (a) leave `checks.yml` as it is.
>   - Answer: agreed, (a).

> **given:**
> `.guppi/tests/test_event.py`: the test of a long plan path that the event log keeps whole and `plan_path` finds.
> **＋** `.guppi/tests/test_gate.py`: the test of `plan_path` that takes the last plan file of the session.
> **＋** `.guppi/guppi/ledger.py`: `is_plan_file` and `plan_path`, which the two tests call.
> **＋** `rule-event-log`: the rule whose `implementation_ref` lists both tests, which gains a History line.
> **＋** `.github/workflows/prod.yml`: the workflow that a push of a tag `prod-*` starts on Linux.
> **＋** `estimate-clean-branch-prod-commits-only-a-tested-copy`: the Estimate that reads the run.
> **＋** `rule-where-to-stop`: a task that opens with `stop:` waits for the person, and commands the person runs by hand are given whole.
> **＋** `rule-github-repository`: only the owner pushes, by hand.

> **when:**
> In Work Mode, after the fix of `.guppi/tests/test_event.py` and `.guppi/tests/test_gate.py` is committed on `plugin`, the owner pushes `plugin` by hand, puts the tag `prod-0.4.1` on its last commit and pushes the tag, and the push of the tag starts a run of `.github/workflows/prod.yml`.

> **then:**
> The test of a long plan path in `.guppi/tests/test_event.py` and the test of `plan_path` in `.guppi/tests/test_gate.py` build each path they write into the event log by `Path`, so the path holds the separator of the machine where the test runs.
> **＋** Both tests pass on Windows and on the Linux runner of `.github/workflows/prod.yml`, and the run commits the clean version to `prod` only when each step passes.
> **＋** Before it stops for the owner, the agent runs both test files and the two test selections of `.github/workflows/prod.yml` on this machine, commits the fix, then gives the owner each command whole, to type after `!`.
> **＋** After the owner's push, the agent waits for the end of the run and keeps the output of `gh run view --log` of that run for the reading of `estimate-clean-branch-prod-commits-only-a-tested-copy`.
> **－** `is_plan_file` and `plan_path` of `.guppi/guppi/ledger.py` do not change.
> **－** The tag `prod-0.4.0` stays on its commit.
> **－** The agent runs no `git push` and no `git tag` itself.

```then
update:
- slug: rule-event-log
  change: the tests of plan_path in test_event.py and test_gate.py build their paths by Path, with the separator of the machine where they run, so that they pass on the Linux runner of prod.yml
```

```tasks
- [ ] update `rule-event-log`
- [x] `.guppi/tests/test_event.py`: `test_a_long_file_path_stays_whole_and_plan_path_finds_it` builds its plan path as `str()` of a `Path` made from parts written with `/`, still longer than 80 characters, and keeps its assertions.
- [x] `.guppi/tests/test_gate.py`: `test_plan_path_takes_the_last_line_under_claude_plans` builds each path of its event log as `str()` of a `Path` made from parts written with `/`, and keeps its assertions.
- [x] `uv run --project .guppi pytest .guppi/tests/test_event.py .guppi/tests/test_gate.py`, `uv run --project .guppi pytest .guppi/tests/test_ship.py -k own_style` and `uv run --project .guppi pytest .guppi/tests/test_ship.py -m live -k own_tests`, on this machine, before the commit
- [x] `git commit` of the two test files on `plugin`, after the three runs pass
- [x] stop: `! git push origin plugin`, `! git tag prod-0.4.1 plugin` and `! git push origin prod-0.4.1`, run by the owner by hand; the agent gives the three commands whole and goes on after the owner says they ran
- [x] `gh run watch` on the run of `prod.yml` that the tag starts, then `gh run view --log` of that run, kept for the reading of `estimate-clean-branch-prod-commits-only-a-tested-copy`
```

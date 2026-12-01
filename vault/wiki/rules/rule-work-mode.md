---
type: rule
kind: Leaf
purpose: Prevents implementation starting before the plan, branch and baseline exist
status: built
enforcement: render
governs: .claude/skills/work/SKILL.md
render_mode: full
parent: "[[rule-session]]"
estimates: ["[[estimate-work-mode-runs-the-spec-on-a-branch-from-a-baseline]]", "[[estimate-work-mode-takes-the-work-readings]]", "[[estimate-work-mode-runs-the-style-check-before-a-stop]]", "[[estimate-work-mode-skill-approves-its-commands]]"]
deferred_by: ["[[decision-case-1080]]"]
origin: raw/2026-09-10/ledger.md#case-29
sprint: migration
created: 2026-09-10
tags: [session, workflow, harness, render]
core: true
---

## Purpose

Prevents implementation starting before the plan, branch and baseline exist. Work Mode runs the approved Spec of the session, or the conserved Spec whose folder `/box` gives it (case 591). Its skill `/work` starts after the approval of the Spec, by `ExitPlanMode` or by `/approve-spec`: the agent calls it when the person picks `/work` at the fork, and the person types it to resume a session that stopped in the middle. It stops on the main branch that `guppi.toml` names, or, where the Spec holds the setup Case, on the name that Case sets, but for the branch task of the opening Case of a sprint, which it runs first (as set in case 1034.2). Before the first change it writes the baseline, the result of `uv run --project .guppi guppi test` and `uv run --project .guppi guppi check`, into `raw/<date>/<hi HHMM>/work.md`, so that Retro charges to the session only a red the baseline does not hold. Its preamble runs `uv run --project .guppi guppi test --exit-zero` and `uv run --project .guppi guppi check --exit-zero`, which print the exit code of their run on a last line and exit 0, since Claude Code refuses to load a skill whose `!` command exits non-zero (as set in case 1003.3). The skill names these two commands in `allowed-tools`, since a `!` command that no permission rule allows did not run as the skill loaded: in the Claude Code CLI 2.1.332 in auto mode, the skill loaded with an instruction to run each such command in place of its output, and the skills page of the Claude Code docs says that outside auto mode such a command stops the skill from loading and that `allowed-tools` approves a command in advance (as set in case 1099.2). It runs the tasks in the order of the Spec and ticks each box. Before a task that opens with stop:, it runs uv run --project .guppi guppi style, fixes each finding in a file the session changed and puts each finding in another file into handoff.md, so that no work of the session handed to the person at a stop carries a style finding (as set in case 1061). After the last task it runs `uv run --project .guppi guppi test` in full against the baseline, and a new failing test whose fix needs a choice that no ratified Case makes stops the run for the person (case 736.2). A task that changes a check that reads a page or a governed file the same Spec updates writes a mark of an expected red into the same file, naming the check and the page or file, and Retro reads it. Subagents in Work Mode, the test of each Estimate written first and the rest of the model are not decided yet (case 479.2).

## Render

<!-- rule-work-mode -->
---
name: work
description: Work Mode on the approved Spec — check the branch, write the baseline, run the tasks in order and tick each box. The agent calls it when the person picks /work at the fork printed after the approval of the Spec, by ExitPlanMode or by /approve-spec; the person types it to resume; /box calls it with the folder of a conserved Spec.
allowed-tools: Bash(uv run --project .guppi guppi test --exit-zero), Bash(uv run --project .guppi guppi check --exit-zero)
---


@vault/wiki/where-to-stop.md

Branch: !`git branch --show-current`

Tests: !`uv run --project .guppi guppi test --exit-zero`

Lint: !`uv run --project .guppi guppi check --exit-zero`

Tests and Lint run with `--exit-zero`, so each exits 0 whatever it finds, and its last line names the exit code of its run, since Claude Code refuses to load a skill whose `!` command exits non-zero (as set in case 1003.3). The skill names both commands in `allowed-tools`, since in the Claude Code CLI 2.1.332 in auto mode a command that no rule allowed came to you as an instruction to run it, in place of its output (as set in case 1099.2).

Work Mode runs the approved Spec, `vault/raw/<date>/<hi HHMM>/spec.md`, the session's folder. When `/box` calls it with the folder of a conserved Spec, `vault/raw/<date>/<HHMM>/`, the Spec below is that folder's `spec.md`, and `work.md` still stands in the session's folder (case 591). The main branch is `{{main_branch}}`, but where the Spec holds the setup Case of `rule-morph`, it is the name that the `update` of `rule-guppi-config` of that Case sets, since this skill takes that name only at the librarian's run of the session; where this paragraph names `{{main_branch}}`, it means the main branch so found. If the branch is `{{main_branch}}` and the Spec holds the opening Case of a sprint, Case `<id>-1`, whose first task line runs `git switch -c <id>`, run that line before any other task and before `work.md`, tick its box, and run the rest of the Spec on the branch `<id>`; a refusal of it is a stop on the sixth condition of `vault/wiki/where-to-stop.md` (as set in case 1034.2). With any other Spec on `{{main_branch}}`, stop and say so: Work Mode does not start on `{{main_branch}}`. Write and change nothing until the person moves to another branch and `/work` runs again.

Otherwise, before the first change, write `vault/raw/<date>/<hi HHMM>/work.md` with two sections, or three with a folder from `/box`. `## Baseline`: the exit code of `uv run --project .guppi guppi test` and of `uv run --project .guppi guppi check`, as the last line of Tests and of Lint above names it, then each failing test and each lint finding line as printed. `## Expected red`: empty for now. With a folder from `/box`, the third, `## Conserved Spec`: the folder, on one line. When `work.md` already stands, because the person typed `/work` to resume, keep its Baseline as it is: the baseline is taken once, before the first change.

Run the tasks of the Spec in the order the Spec holds them. Before each task whose text opens with stop:, run uv run --project .guppi guppi style, every time, also when an earlier run of it was clean and no file has changed since then; fix each finding in a file that the session changed and run it again, write each finding in a file that the session did not change as a line of handoff.md, and then stop as vault/wiki/where-to-stop.md sets it (as set in case 1061). Tick each box of code, a test, a migration or a `by hand` check in `spec.md` in the reply that finishes the task. The lines of a page, a render, the sprint, the glossary and a reading are ticked by the librarian's scripts, not here. A task line that opens with a code span holding `guppi sprint-close` is neither run nor ticked here: the librarian runs it, and the command ticks it, as `rule-sprint-close` sets it (case 628.4). When a Case is ratified in this Work Mode — a new Case that replaces a sub-case of a ratified Case, as `vault/wiki/orchestration.md` sets it — run `uv run --project .guppi guppi prespec --check <the plan file> --session <id>`, the session id of the `hi:` line as `/pre-spec` takes it, after the reply that acknowledges that Case and before its first task. Each line it prints that does not open with `note:` is a finding: stop as the first condition of `vault/wiki/where-to-stop.md` sets it, and send the finding to the `case-guppi` of that Case, which fixes it under its own number while none of its tasks has run; the person ratifies it again, and the run goes on once the check prints no finding. Tick a task of the new Case whose work already stands, done under the sub-case it replaces, and do not run it again. The reply that acknowledges such a Case ends the turn, since no hook sends the agent on once `spec.md` stands: the run goes on at the person's next message, the check first. In a `/work` that `/box` calls no Case is built: a fork stops the run, as `rule-spec-box` sets it, and the choice goes to `handoff.md` as a line (case 806.3).

When a task changes a check — `uv run --project .guppi guppi check` or one of its steps, or a hook of the working tree — that reads a page or a governed file this Spec updates, add one line under `## Expected red` in the same reply: the check, and the page or file it waits for. That check is red or refuses on that page or file until the librarian's run, and `/retro` ends that red as a note for the handoff.

When the last task is done, run `uv run --project .guppi guppi test` in full and hold each failing test against `## Baseline` of `work.md`. A failing test that the Baseline holds was red before the work and goes on. Fix a new one when the fix finishes ratified work; when its fix needs a choice that no ratified Case makes, stop as the seventh condition of `vault/wiki/where-to-stop.md` sets; any other new failing test goes on to `/retro`, which fixes it or reverts it (case 736.2). Then delete the `carry.md` of a folder from `/box`, and take the Work readings before `/retro`: in the order of `frontier.md`, each reading of an open `W` line whose work is built and whose moment, as its `method` names it, has come; a moment of an earlier session, such as the librarian's run, has come. Leave a reading of an Estimate this session creates or updates — with a folder from `/box`, one that a decision line of that folder's `ledger.md` creates or updates too — and one whose moment has not come: its line stays open; Retro reads an Estimate this session or that folder creates or updates, or sets it `failed`, and closes its line (case 670.7). Close the line of each reading taken `[x] … · work` in `frontier.md` first; tick no `read` box. Write no `LEDGER` block here: the line of each reading stands in the one reply that ends Retro (case 531.8). Run the tasks, the readings and `/retro` in one turn, with tool calls and no reply that ends, except at a stop that `vault/wiki/where-to-stop.md` names. Work Mode ends by calling `/retro`.
<!-- /rule-work-mode -->

## History

- 2026-09-10 deferred, placeholder · raw/2026-09-10/ledger.md#case-29
- 2026-09-11 deferred_by decision-case-29 set · [[decision-case-52.3]]
- 2026-09-12 defer by decision-case-29 superseded · [[decision-case-64]]
- 2026-09-12 deferred · [[decision-case-64]]
- 2026-09-12 defer by decision-case-64 superseded · [[decision-case-78]]
- 2026-09-12 deferred · [[decision-case-78]]
- 2026-09-12 defer by decision-case-78 superseded · [[decision-case-93]]
- 2026-09-12 deferred · [[decision-case-93]]
- 2026-09-13 defer by decision-case-93 superseded · [[decision-case-107]]
- 2026-09-13 deferred · [[decision-case-107]]
- 2026-09-14 defer by decision-case-107 superseded · [[decision-case-116]]
- 2026-09-14 deferred · [[decision-case-116]]
- 2026-09-14 defer by decision-case-116 superseded · [[decision-case-129]]
- 2026-09-14 deferred · [[decision-case-129]]
- 2026-09-14 defer by decision-case-129 superseded · [[decision-case-141]]
- 2026-09-14 deferred · [[decision-case-141]]
- 2026-09-14 defer by decision-case-141 superseded · [[decision-case-152]]
- 2026-09-14 deferred · [[decision-case-152]]
- 2026-09-15 defer by decision-case-152 superseded · [[decision-case-162]]
- 2026-09-15 deferred · [[decision-case-162]]
- 2026-09-15 defer by decision-case-162 superseded · [[decision-case-170]]
- 2026-09-15 deferred · [[decision-case-170]]
- 2026-09-15 defer by decision-case-170 superseded · [[decision-case-176]]
- 2026-09-15 deferred · [[decision-case-176]]
- 2026-09-16 defer by decision-case-176 superseded · [[decision-case-183]]
- 2026-09-16 deferred · [[decision-case-183]]
- 2026-09-16 deferred · [[decision-case-206]]
- 2026-09-17 deferred · [[decision-case-218]]
- 2026-09-18 deferred · [[decision-case-231]]
- 2026-09-18 deferred · [[decision-case-242]]
- 2026-09-18 deferred · [[decision-case-248]]
- 2026-09-18 deferred · [[decision-case-252]]
- 2026-09-18 deferred · [[decision-case-254]]
- 2026-09-20 deferred · [[decision-case-260]]
- 2026-09-20 deferred · [[decision-case-263]]
- 2026-09-20 deferred · [[decision-case-269]]
- 2026-09-20 deferred · [[decision-case-276]]
- 2026-09-20 deferred · [[decision-case-281]]
- 2026-09-21 deferred · [[decision-case-285]]
- 2026-09-21 deferred · [[decision-case-289]]
- 2026-09-21 deferred · [[decision-case-293]]
- 2026-09-22 deferred · [[decision-case-303]]
- 2026-09-22 deferred · [[decision-case-307]]
- 2026-09-22 updated: the parent is rule-session, the MOC of the five phases (case 316) · [[decision-case-316]]
- 2026-09-22 deferred · [[decision-case-322]]
- 2026-09-27 deferred · [[decision-case-447]]
- 2026-09-28 defer by decision-case-183 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-206 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-218 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-231 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-242 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-248 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-252 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-254 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-260 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-263 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-269 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-276 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-281 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-285 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-289 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-293 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-303 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-307 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-322 superseded · [[decision-case-479.2]]
- 2026-09-28 defer by decision-case-447 superseded · [[decision-case-479.2]]
- 2026-09-28 updated: taken up: the skill /work — the branch, the baseline in work.md with the agent's own run when a substitution is empty, the tasks in order with their ticks, the mark of an expected red; every defer retired (case 479.2) · [[decision-case-479.2]]
- 2026-09-28 estimate estimate-work-mode-runs-the-spec-on-a-branch-from-a-baseline added · [[decision-case-479.2]]
- 2026-09-29 updated: /work takes the open W readings after the last task, before /retro (case 508.3) · [[decision-case-508.3]]
- 2026-09-29 estimate estimate-work-mode-takes-the-work-readings added · [[decision-case-508.3]]
- 2026-09-30 updated: /work loads the stops of rule-where-to-stop by an import of vault/wiki/where-to-stop.md (case 531.7) · [[decision-case-531.7]]
- 2026-09-30 updated: the tasks, the Work readings and /retro run in one turn; the reading lines go to the reply that ends Retro (case 531.8) · [[decision-case-531.8]]
- 2026-09-30 deferred · [[decision-case-540]]
- 2026-10-02 defer by decision-case-540 superseded · [[decision-case-591.7]]
- 2026-10-02 updated: /work runs the Spec of the folder /box gives it, names that folder under Conserved Spec of work.md and deletes its carry.md after the last task (case 591.7) · [[decision-case-591.7]]
- 2026-10-02 updated: the Work readings of /box leave the Estimates that the conserved Spec creates or updates (case 591.12) · [[decision-case-591.12]]
- 2026-10-04 status: draft → built · cascade
- 2026-10-04 updated: Work Mode leaves the close line of a sprint to the librarian (case 628.4) · [[decision-case-628.4]]
- 2026-10-04 status: built → draft · cascade
- 2026-10-05 updated: the Work line of an Estimate the session changes stays open until Retro reads it and closes it (case 670.7) · [[decision-case-670.7]]
- 2026-10-08 updated: /work runs make test in full after its last task and holds each failing test against the baseline (case 736.2) · [[decision-case-736.2]]
- 2026-10-08 status: draft → built · cascade
- 2026-10-13 updated: ships in the clean version (case 804) · [[decision-case-804.5]]
- 2026-10-14 updated: after a Case ratified in Work Mode, /work runs the check of the plan before its first task, stops on a finding, and ticks a task whose work already stands (case 806.3) · [[decision-case-806.3]]
- 2026-10-14 status: built → draft · cascade
- 2026-10-14 updated: the slug of rule-sprint-close stands outside the bracket of its pointer · [[decision-case-809]]
- 2026-10-15 reworded: `uv run guppi` → `uv run --project .guppi guppi` · [[decision-case-819.1]]
- 2026-10-15 reworded: `make lint` → `uv run --project .guppi guppi check` · [[decision-case-820.7]]
- 2026-10-15 reworded: `make test` → `uv run --project .guppi guppi test` · [[decision-case-820.7]]
- 2026-10-31 status: draft → built · cascade
- 2026-11-01 updated: /work follows the approval by ExitPlanMode or by /approve-spec · [[decision-case-987.1]]
- 2026-11-02 updated: the preamble of /work runs guppi test and guppi check with --exit-zero, so the skill loads while a check is red · [[decision-case-1003.3]]
- 2026-11-02 status: built → draft · cascade
- 2026-11-20 updated: on main Work Mode runs the branch task of the opening Case of a sprint first, and stops on main for any other Spec · [[decision-case-1034.2]]
- 2026-11-23 status: draft → built · cascade
- 2026-11-26 updated: Work Mode runs guppi style before a stop task, fixes the findings in the files the session changed and puts the others into handoff.md · [[decision-case-1061]]
- 2026-11-26 estimate estimate-work-mode-runs-the-style-check-before-a-stop added · [[decision-case-1061]]
- 2026-11-26 status: built → draft · cascade
- 2026-11-26 updated: Work Mode stops on the main branch that guppi.toml names, by {{main_branch}}, or on the name that the setup Case of the Spec sets · [[decision-case-1070.4]]
- 2026-11-27 deferred · [[decision-case-1080]]
- 2026-11-27 updated: the style check runs before each stop: task, also after a clean run with no file changed · [[decision-case-1084]]
- 2026-11-28 status: draft → built · cascade
- 2026-11-28 updated: the frontmatter of /work approves its two guppi commands by allowed-tools, so that they run as the skill loads in auto mode · [[decision-case-1099.2]]
- 2026-11-28 estimate estimate-work-mode-skill-approves-its-commands added · [[decision-case-1099.2]]

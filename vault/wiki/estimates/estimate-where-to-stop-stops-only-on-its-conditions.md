---
type: estimate
kind: QA
status: passed
target: "[[rule-where-to-stop]]"
purpose: "Whether the run from /work to the librarian stops for the person on each condition of vault/wiki/where-to-stop.md and on no other, with the text loaded by /work and a stop after the call of /retro opening with STOP:"
method: by hand, the text of vault/wiki/where-to-stop.md as rendered and the lines of .claude/skills/work/SKILL.md and .claude/skills/box/SKILL.md that load it, or, at the Retro of the session that changes it, the new Render of rule-where-to-stop in the Spec and those lines, read against each line of the Criterion, recorded in the estimate line; a line of the Criterion that the text does not set is named
checked: 2026-11-28
origin: raw/2026-09-29/2024/ledger.md#case-531.7
sprint: migration
created: 2026-09-29
tags: [session, workflow, harness]
---

## Criterion

When:
The agent calls `/work` on `PreToolUse Skill` after the person picked it at the fork of `ExitPlanMode`, or the person types `/work` on `UserPromptSubmit`, and the run goes from the tasks of `raw/<date>/<hi HHMM>/spec.md` to the librarian's report.
**＋** Or the agent calls `/box` on `PreToolUse Skill`, and the run goes from its first step to the librarian's report.

Then:
The context of `/work` holds the text of `vault/wiki/where-to-stop.md`, rendered from `rule-where-to-stop`.
**＋** The context of `/box`, from `.claude/skills/box/SKILL.md`, holds the same text.
**＋** The agent ends a reply with a question to the person on a fork that changes a contract, on a hook refusal whose text gives no step it can follow or says that it is a stop, and before an action that git in the repository cannot undo.
**＋** A fork that changes a contract is a choice that no ratified Case makes, or a ratified Case that turns out wrong: by a text the agent finds wrong or too narrow, or by a finding of `uv run --project .guppi guppi prespec --check` on the plan after a Case ratified in Work Mode.
**＋** Before a task of `raw/<date>/<hi HHMM>/spec.md` whose text opens with `stop:`, the agent stops and asks; the task runs after the person's word.
**＋** On the main branch, the name that the key `main_branch` of `guppi.toml` sets, the agent stops and says so: Work Mode does not start there.
**＋** A Spec that holds the opening Case of a sprint whose first task line runs `git switch -c <id>` is no stop on the main branch: the agent runs that line first and goes on on the branch `<id>`.
**＋** In a run of `/box`, the agent stops and asks when `uv run --project .guppi guppi box --check` prints a line, or when a `git merge --ff-only` of `/box` refuses.
**＋** In the merge and branch tasks that the opening Case of a sprint holds by `.claude/skills/sprint-open/SKILL.md`, the agent stops, shows what stopped it and asks when a `git` or `gh` command refuses.
**＋** When the full `uv run --project .guppi guppi test` run of `/work` after its last task finds a failing test that `## Baseline` of `raw/<date>/<hi HHMM>/work.md` does not hold, and its fix needs a choice that no ratified Case makes, the agent ends a reply with a question to the person that names the test and its failure.
**＋** When the auto mode classifier of Claude Code refuses a tool call that the run needs, the agent ends a reply with a question to the person that gives the shell command doing what the refused call would do, for the person to type after `!` in the prompt.
**＋** A reply that stops from the call of `/retro` until `raw/<date>/<hi HHMM>/handoff.md` stands opens with `STOP:`.
**＋** After the person's answer the run goes on from where it stopped.
**＋** After the person has run the command that a refusal of the auto mode classifier gave, the run goes on from where it stopped.
**＋** `vault/wiki/case-schema.md` names a task line that opens with `stop:` as a task that waits for the person's word.
**－** No other point stops the run, but a stop that a skill the project holds sets in the tasks of its own Case: any other red test, at `/retro` too, a reading that only the person can take, an observation or a doubt ends as a lesson or a line of `raw/<date>/<hi HHMM>/handoff.md`.

## Result

2026-11-28, Retro, the Render of rule-where-to-stop holds {{main_branch}} in 2 places and vault/wiki/where-to-stop.md, rendered from it, line 9 names the main branch `main`, the value main_branch of guppi.toml sets, with the opening Case line of git switch -c <id> as no stop; .claude/skills/work/SKILL.md loads it by @vault/wiki/where-to-stop.md, as this session's /work showed; the lines of the Criterion other than the main branch were read against the same text as at the last passed reading, which this session did not change

## History

- 2026-09-30 created · [[decision-case-531.7]]
- 2026-10-01 status: pending → passed · raw/2026-10-01/1237/ledger.md#L6
- 2026-10-02 updated: the Criterion replaced whole — /box imports the file, and its stops (case 591.10) · [[decision-case-591.10]]
- 2026-10-03 updated: method names the kind of its moment (case 613.3) · [[decision-case-613.3]]
- 2026-10-04 status: pending → passed · raw/2026-10-04/0004/ledger.md#L4
- 2026-10-08 updated: the Criterion replaced whole — a new red test of the full run of /work whose fix needs a new Case is a stop (case 736.3) · [[decision-case-736.3]]
- 2026-10-08 status: pending → passed · raw/2026-10-08/1547/ledger.md#L12
- 2026-10-08 updated: the Criterion replaced whole — a refusal of the auto mode classifier is a stop, and the person runs the command after ! (case 741) · [[decision-case-741]]
- 2026-10-08 status: pending → passed · raw/2026-10-08/2134/ledger.md#L13
- 2026-10-11 updated: the Criterion replaced whole — a refused merge or branch deletion in the merge tasks of the opening Case of a sprint is a stop · [[decision-case-775.3]]
- 2026-10-11 status: pending → passed · raw/2026-10-10/2350/ledger.md#L12
- 2026-10-13 updated: the Criterion replaced whole — a refused git or gh command in the merge tasks of the opening Case of a sprint, of a review Case or of a merge Case, and a conflict that a merge Case does not settle, is a stop · [[decision-case-789.3]]
- 2026-10-13 status: pending → passed · raw/2026-10-12/2349/ledger.md#L55
- 2026-10-14 updated: the Criterion replaced whole — a fork that changes a contract covers a ratified Case found wrong, by a text the agent finds wrong or by a finding of the check of the plan after a Case ratified in Work Mode (case 806.4) · [[decision-case-806.4]]
- 2026-10-14 status: pending → passed · raw/2026-10-13/2118/ledger.md#L26
- 2026-10-15 reworded: `uv run guppi` → `uv run --project .guppi guppi` · [[decision-case-819.1]]
- 2026-10-15 reworded: `make test` → `uv run --project .guppi guppi test` · [[decision-case-820.7]]
- 2026-10-17 updated: the Criterion replaced whole — the stops in the merge tasks of the skills pr-review and merge-main, which the clean version does not hold, moved to estimate-guppi-repository-stops-in-the-merge-tasks; a stop that a skill of the project sets for its own tasks is left room · [[decision-case-880.19]]
- 2026-10-17 status: pending → passed · raw/2026-10-17/1805/ledger.md#L76
- 2026-11-20 updated: the Criterion replaced whole — the branch task of the opening Case is no stop on main, and its refusal is a stop · [[decision-case-1034.3]]
- 2026-11-20 status: pending → passed · raw/2026-11-04/0807/ledger.md#L56
- 2026-11-28 updated: the Criterion replaced whole — it names the main branch by its setting, not as main · [[decision-case-1098.2]]
- 2026-11-28 status: pending → passed · raw/2026-11-28/1722/ledger.md#L37

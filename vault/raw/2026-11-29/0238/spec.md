<!-- approved 19:19:51 · session 44b8d3fa -->

# Session 0238 — the Cases of session 2026-11-29/0238

**Map of the Cases** — cut from the Cases below, which follow whole; each box copies the box of its task line below and is no task of its own.

| Case | Name | ⛔ open stops | 🔍 open checks |
|---|---|---|---|
| 1104 | The check of /retro in the CLI is read again after its fix | 0 | 1 |
| 1105 | The trial of a setup on master is read again on the fixed texts | 0 | 1 |

```mermaid
flowchart TD
    c1104["🧩 1104 — The check of /retro in the CLI is read again after its fix"]
    c1105["🧩 1105 — The trial of a setup on master is read again on the fixed texts"]
    c1104 --> c1105
```

- 🧩 **1104 — The check of /retro in the CLI is read again after its fix** · `vault/raw/2026-11-29/0238/cases/case-1104.md`
  - [ ] update `estimate-sprint-plugin-retro-loads-in-the-cli` — the Criterion replaced whole — the reading takes a call after the allowed-tools line of /retro, in a project whose skill holds that line; the method set again with the same limits
  - [ ] 🔍 read `estimate-sprint-plugin-retro-loads-in-the-cli`
- 🧩 **1105 — The trial of a setup on master is read again on the fixed texts** · `vault/raw/2026-11-29/0238/cases/case-1105.md`
  - [ ] update `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` — the Criterion replaced whole — the trial takes a copy written after the fix of the shipped Estimates, and the rendered files that take the branch name include the /hi skill and the librarian's instructions; the method set again in its words
  - [ ] 🔍 read `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main`

## Case 1104 — The check of /retro in the CLI is read again after its fix

> **context:**
> When the agent calls `/retro` at the end of `/work`, Claude Code should run the three `!` commands of `.claude/skills/retro/SKILL.md` and put their output into the skill text before the agent reads it. The one-off `estimate-sprint-plugin-retro-loads-in-the-cli` (case 1072.2) checks that in the Claude Code CLI. It stands `failed` by the reading of line 15 of `vault/archive/plugin/2026-11-28/1722/raw/ledger.md`, taken from the transcript `2f750b78-68d2-40eb-b075-2b8e41c04686.jsonl` under `~/.claude/projects/C--PROJECTS-guppi-master-test/`: the lines Tests and Style came back as placeholders under an instruction to run the commands first, and the agent ran them itself. That transcript holds `permissionMode` `plan` up to line 882 and `auto` from line 911, and its line 1020 holds the instruction and the base directory `C:\PROJECTS\guppi-master-test\.claude\skills\retro`. The skills page of the Claude Code docs, https://code.claude.com/docs/en/skills, says in its part on the permission checks of injected commands that in auto mode a command that would otherwise need approval does not abort the load, and the skill loads with an instruction to run the command first. Case 1099.1 fixed the cause the same day: the frontmatter of `/retro` approves its three commands by `allowed-tools`, `estimate-retro-skill-approves-its-commands` stands `passed`, and line 4 of `.claude/skills/retro/SKILL.md` holds that line. Its `context` says that the one-off check is read again in a later session. The copy in the test project, `C:\PROJECTS\guppi-master-test\.claude\skills\retro\SKILL.md`, holds no `allowed-tools` line, and a Grep of `allowed-tools` over `C:\PROJECTS\guppi-copy` printed only files of `/hi`, so neither copy holds the fix. No reading has come since the fix: this session runs in the VS Code extension (`entrypoint` `claude-vscode` in its transcript), a Grep of `"entrypoint":"cli"` over the `*.jsonl` files of `~/.claude/projects/c--PROJECTS-GUPPI/` printed no file, and the other CLI transcript of the test project, `c5ed01d4-1921-456a-9999-6fe42e16a5e7.jsonl`, loads only `/guppi:install`.
> The person chose to read the check again in a session whose `/work` ends with `/retro` in the CLI. At `/pre-spec`, `ask-guppi` found that the old `When` and `method` named no project and no time after the fix, so the call of 2026-11-28 in the test project, or any later call from a copy without the `allowed-tools` line, met the event and failed by construction (finding 1), and that the limit to this repository's skill stood only in `context` (finding 2). By the person's answer, the Criterion is replaced whole: its `When` asks for a call after the librarian's run of the session that last replaced this Criterion, in a project whose `.claude/skills/retro/SKILL.md` holds the `allowed-tools` line, this repository or a project installed from a copy written after that run, and a `－` line of `then` says that a call from a copy without that line is no reading. So the old line of `When`, which names the call in the CLI with no moment and no project, is not carried as it stood: the new `When` holds it with those two limits, and the check of this file notes that on purpose. The two lines of the old `Then` are carried word for word. The `method` is set again with the same limits, in the words that Case 1105 of this session uses for its own one-off check, so its event is the librarian's run of this session and a later call. The `purpose` stays: it speaks of a call of `/retro` by the agent at the end of `/work` in the CLI and of the lines Tests and Style, and the new Criterion still fits it. The Purpose of `entity-sprint-plugin` says that a failed one-off Estimate is worked on until a reading passes and that each Estimate of the page is read before the close of the sprint, so this Case keeps both true and changes no sentence of the page. Its `method` opens with `by hand, after` and names its event before a colon, which `waits_for_an_event` of `.guppi/guppi/lint.py` accepts. So `check_unread` of the same module gives a `pending` page with this `method` no finding, and the `unread: failed` line of `## Flags` of `vault/wiki/brief.md` for this page leaves the `uv run --project .guppi guppi check` of the librarian's run. This session's Retro does not take the reading, since its event comes only after this session's librarian's run, and this session runs in the VS Code extension: the Render of `rule-retro` leaves such an Estimate `pending` and has the handoff name it with its event. The Estimate is one-off, `once: true`, and `failed`, so it takes an `update` as any other Estimate and needs no new one-off check. A Grep of `estimate-sprint-plugin-retro-loads-in-the-cli` over the repository root with the glob `{vault/wiki,.claude,.guppi/guppi,.guppi/tests}/**` printed `vault/wiki/brief.md`, `vault/wiki/log.md` and `vault/wiki/entities/entity-sprint-plugin.md`. The first two are written by a run. In the sprint page the slug stands in `estimates` and in History, and it stays true. No other Estimate speaks of the load of `/retro` in the CLI: `estimate-retro-skill-approves-its-commands` reads the frontmatter, and `estimate-retro-loads-on-a-red-command` reads the lines and their `--exit-zero` flag. A Grep of `lesson\[error\]|\{addresses:` over this session's `ledger.md` printed nothing, so no mark is written. I read the file of Case 1105 whole, since the finding named it. It changes only `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main`, and its `When` and `method` count from the librarian's run of the session that last replaced its Criterion, as this Case does, so the two agree.

> **problem:**
> The check that `/retro` loads in the CLI with the output of its commands failed before its fix, and no reading has come since the fix, so it stands `failed` with no way to pass. Its text also accepts a call from a copy of the skill that does not hold the fix.

> **recommend:**
> - **What becomes of the failed check of /retro in the CLI**
>   - Recommended: (a) read it again in any CLI session: the check goes back to `pending` with its promise and its `method` word for word, and the next session whose `/work` ends with `/retro` in the CLI takes the reading from its transcript.
>   - Answer: agreed, (a).
> - **Narrow the way of reading of the /retro CLI check?**
>   - Recommended: (a) narrow it to a call after this session's librarian's run, in a project whose `.claude/skills/retro/SKILL.md` holds the `allowed-tools` line, this repository or a fresh copy; the `When` and the `method` both say it, and old copies give no reading.
>   - Answer: agreed, (a).

> **given:**
> `estimate-sprint-plugin-retro-loads-in-the-cli`: the one-off check of a load of `/retro` in the CLI, its Criterion replaced whole and its `method` set again.
> **＋** `entity-sprint-plugin`: the live sprint page that the check targets.
> **＋** `.claude/skills/retro/SKILL.md`: the skill whose load is read, and whose `allowed-tools` line approves its three commands.
> **＋** `/work`: the skill of `.claude/skills/work/SKILL.md` that calls `/retro` at its end.
> **＋** `.guppi/guppi/ship.py`: `guppi ship --allow-draft`, which writes a copy that a project installs.

> **when:**
> In the Claude Code CLI, after the librarian's run of the session that last replaced this Criterion, the agent calls `/retro` of `.claude/skills/retro/SKILL.md` on `PreToolUse Skill` at the end of `/work`, in the repository of GUPPI or in a project installed from a copy that `uv run --project .guppi guppi ship --allow-draft` wrote after that run.

> **then:**
> The skill loads, whatever `uv run --project .guppi guppi test` and `uv run --project .guppi guppi style` find.
> **＋** Its lines Tests and Style each come back with the output of its command and a last line `exit code: <n>`, and the agent takes each failing test and each style finding from them.
> **－** A call of a `.claude/skills/retro/SKILL.md` whose frontmatter holds no `allowed-tools` line of its three commands is no reading of this check.

```then
update:
- slug: estimate-sprint-plugin-retro-loads-in-the-cli
  set:
    status: pending
    method: 'by hand, after the librarian''s run of the session that sets this method and a later call of /retro by the agent at the end of /work in the Claude Code CLI, in the repository of GUPPI or in a project installed from a copy that uv run --project .guppi guppi ship --allow-draft wrote after that run, its .claude/skills/retro/SKILL.md holding the allowed-tools line of its three commands: the transcript of that session under ~/.claude/projects/ read against the Criterion, the skill loaded and its lines Tests and Style each ending with the line exit code: <n>, recorded in the estimate line with the transcript named'
  change: the Criterion replaced whole — the reading takes a call after the allowed-tools line of /retro, in a project whose skill holds that line; the method set again with the same limits
```

```tasks
- [ ] update `estimate-sprint-plugin-retro-loads-in-the-cli`
- [ ] read `estimate-sprint-plugin-retro-loads-in-the-cli`
```

## Case 1105 — The trial of a setup on master is read again on the fixed texts

> **context:**
> At the first `/hi` after an install, `/setup` of `rule-skill-setup` builds the setup Case of `rule-morph`. That Case takes the name of the main branch from the `Branch:` line of `/hi` and writes it into the key `main_branch` of the Render of `rule-guppi-config`. The render then puts that name into each file whose `## Render` holds `{{main_branch}}`. The one-off `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` (case 1070.7) checks this by a trial in a project made by `git init -b master`. It stands `failed` by the trial of session 2026-11-28/1755 of `C:\PROJECTS\guppi-master-test`, from a copy in `C:\PROJECTS\guppi-copy`. Its `## Result` says that the setup Case first took `master`, that `ask-guppi` at `/pre-spec` found six passed shipped Estimates that name the branch `main` literally, and that the person renamed the branch to `main`. Line 601 of the transcript `~/.claude/projects/C--PROJECTS-guppi-master-test/2f750b78-68d2-40eb-b075-2b8e41c04686.jsonl` names the six: `estimate-guppi-config-fills-the-main-branch`, `estimate-where-to-stop-stops-only-on-its-conditions`, `estimate-work-mode-runs-the-spec-on-a-branch-from-a-baseline`, `estimate-skill-sprint-open-merges-the-closed-sprint-branch`, `estimate-skill-sprint-close-leads-the-closing-session` and `estimate-git-context-offers-git-init`. In the test project their Criteria still write `main` as a fixed word, for example "On the branch `main` the agent stops". Case 1098 of session 2026-11-28/1722 fixed that cause. In this repository each of the six now names the main branch by the key `main_branch` and stands `passed`, and the History of each of the three whose History I read, `estimate-guppi-config-fills-the-main-branch`, `estimate-where-to-stop-stops-only-on-its-conditions` and `estimate-git-context-offers-git-init`, holds a line of case 1098. Case 1098 also created `estimate-clean-branch-pages-name-no-fixed-main-branch`, a test over the shipped pages, which stands `passed`. The `context` of case 1098, in `vault/archive/plugin/2026-11-28/1722/raw/cases/case-1098.md`, says that it gives this one-off no `update` and that a new trial on `master`, from a copy written after the librarian's run of that session, reads it again. No such trial has run. `rule-skill-setup` already sets what the trial checks: the name taken from `Branch:`, shown for the person to correct with no question, and a render line for each file whose Render names the main branch by the placeholder.
> The Criterion has two gaps. Its `When` accepts a copy written after the librarian's run of the session that ratified the check, so the old copy from before case 1098 would count. Its last `Then` line lists four rendered files. A Grep of `\{\{main_branch\}\}` over `vault/wiki/rules/` printed `rule-clean-branch`, `rule-documentation`, `rule-git-context`, `rule-guppi-config`, `rule-skill-sprint-close`, `rule-skill-sprint-open`, `rule-where-to-stop` and `rule-work-mode`. Of these, `rule-git-context` governs `.claude/skills/hi/SKILL.md` and `rule-documentation` governs `.claude/agents/librarian-guppi.md`, and both are missing from the list. `rule-guppi-config` governs `guppi.toml`, which the Criterion names on its own. `rule-clean-branch` names the placeholder in its Purpose and governs no file. The person chose to replace the Criterion. Its `When` now asks for a copy written after the librarian's run of the session that last replaced this Criterion, and its last line names all six files. The `method` is set again with the same words, so its event, the librarian's run of the session that sets it, is the run of this session. The `purpose` stays: it speaks of the setup Case, the opening Case and Work Mode, `guppi.toml`, and the rendered files that name the main branch, and the new Criterion still fits it. The Estimate is one-off, `once: true`, and `failed`, so it takes an `update` as any other. Its target is the live sprint page, and its `method` reads a transcript, as the rule of case 1071.1 allows for such an Estimate.
> The `method` has one part, and it opens with `by hand, after` and names its event before a colon. I read `EVENT_PART`, `waits_for_an_event`, `waits_for_a_later_moment` and `check_unread` of `.guppi/guppi/lint.py`: a `pending` page with such a `method` gets no `unread` finding. So the `unread: failed` line that `## Flags` of `vault/wiki/brief.md` reports for this page leaves the `uv run --project .guppi guppi check` of this session's librarian's run. This session's Retro does not take the reading, since its event comes only after this session's librarian's run. The person runs the trial in a new project, from a copy that `guppi ship --allow-draft` writes after that run. The Purpose of `entity-sprint-plugin` says that a failed one-off is worked on until a reading passes, and that an Estimate that has not passed by the close goes to the archive with the page. Both stay true, so the sprint page does not change. The close of the sprint is planned for a session of its own. If the trial does not run before it, the close archives this check as not passed.
> A Grep of `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` over the repository root with the glob `{vault/wiki,.claude,.guppi/guppi,.guppi/tests}/**` printed `vault/wiki/brief.md`, `vault/wiki/log.md`, `vault/wiki/entities/entity-sprint-plugin.md` and `vault/wiki/estimates/estimate-morph-sets-up-the-project-at-the-first-hi.md`. A run writes the first two. The sprint page names the slug in `estimates`, which stays true. `estimate-morph-sets-up-the-project-at-the-first-hi` says that this one-off reads a new install, and that stays true. No test of `.guppi/tests/` names the slug. The test of `estimate-clean-branch-pages-name-no-fixed-main-branch` reads the pages that `plan` of `.guppi/guppi/ship.py` takes. I read `plan` and `ships`: an Estimate ships only when it is `passed` and the copy writes its target. This page is `pending` after the change, and its target `entity-sprint-plugin` carries no `core`, so the test does not read the new Criterion, whose last line writes `main` in a code span. Case 1104 of this session changes only `estimate-sprint-plugin-retro-loads-in-the-cli`, so it does not bear on this Case. A Grep of `lesson\[error\]` and a Grep of `\{addresses:` over this session's `ledger.md` printed nothing, so no mark is written. `lesson-setup-main-branch-taken-from-the-current-branch` stands in the vault of the test project, not in this repository.

> **problem:**
> The check that a setup on `master` keeps that name failed for a cause that a later Case fixed, but it stands `failed` with no new trial. Its text also accepts the old copy from before the fix and leaves out two of the files that take the branch name.

> **recommend:**
> - **What becomes of the failed check of a setup on master**
>   - Recommended: (b) back to pending with a sharper text: the trial needs a copy written after this session's librarian's run, the last lines name all six rendered files, and the reading instructions keep their words but count from this session.
>   - Answer: agreed, (b).

> **given:**
> `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main`: the one-off check of a setup on `master`, its Criterion replaced whole.
> **＋** `entity-sprint-plugin`: the live sprint page that the check targets.
> **＋** `rule-skill-setup`: the skill `/setup`, which builds the setup Case of `rule-morph`.
> **＋** `rule-guppi-config`: its Render holds the key `main_branch` and is rendered into `guppi.toml`.
> **＋** `.guppi/guppi/ship.py`: `guppi ship --allow-draft`, which writes the copy that the trial installs.
> **＋** `/guppi:install`: the command of the plugin that copies GUPPI into the project.
> **＋** `/hi`: the skill of `.claude/skills/hi/SKILL.md`, rendered from `rule-git-context`, which opens the session and names the main branch.
> **＋** `.claude/agents/librarian-guppi.md`: the librarian's instructions, rendered from `rule-documentation`, which name the main branch.
> **＋** `.claude/skills/sprint-open/SKILL.md`: the skill of the opening Case of the first sprint, rendered from `rule-skill-sprint-open`.
> **＋** `.claude/skills/sprint-close/SKILL.md`: the skill of the close of a sprint, rendered from `rule-skill-sprint-close`.
> **＋** `.claude/skills/work/SKILL.md`: Work Mode, rendered from `rule-work-mode`, which runs the branch task first.
> **＋** `vault/wiki/where-to-stop.md`: the stops of Work Mode, rendered from `rule-where-to-stop`.

> **when:**
> In a git project made by `git init -b master`, the person installs the plugin `guppi` from a copy that `uv run --project .guppi guppi ship --allow-draft` wrote after the librarian's run of the session that last replaced this Criterion, types `/guppi:install`, reopens Claude Code, types `/hi`, and takes that session to its librarian's run.

> **then:**
> The setup Case of `rule-morph`, which `/setup` of `rule-skill-setup` builds, shows `master` as the name of the main branch for the person to correct, and asks no question on it.
> **＋** Its `update` of `rule-guppi-config` holds `main_branch = "master"`, and it holds a render line for each file that the last line below names.
> **＋** In that session, the opening Case of the first sprint takes `master` as the main branch: its first task line runs `git switch -c <id>`, with no push and no pull request, and Work Mode runs that line first and the rest of the Spec on the branch `<id>`.
> **＋** After that librarian's run, `guppi.toml` holds `main_branch = "master"`, and `.claude/skills/hi/SKILL.md`, `.claude/agents/librarian-guppi.md`, `.claude/skills/sprint-open/SKILL.md`, `.claude/skills/sprint-close/SKILL.md`, `.claude/skills/work/SKILL.md` and `vault/wiki/where-to-stop.md` name `master` in each place where the copy names `main` as the main branch.

```then
update:
- slug: estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main
  set:
    status: pending
    method: 'by hand, after the librarian''s run of the session that sets this method: the plugin guppi installed from a copy that uv run --project .guppi guppi ship --allow-draft wrote into a local folder, in a git project made by git init -b master, /guppi:install typed, Claude Code reopened, /hi typed and that session taken to its librarian''s run, the transcript of that session under ~/.claude/projects, its ledger and the files written in it read against the Criterion, recorded in the estimate line'
  change: the Criterion replaced whole — the trial takes a copy written after the fix of the shipped Estimates, and the rendered files that take the branch name include the /hi skill and the librarian's instructions; the method set again in its words
```

```tasks
- [ ] update `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main`
- [ ] read `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main`
```

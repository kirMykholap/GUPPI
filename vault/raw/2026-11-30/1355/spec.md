<!-- approved 23:26:01 · session bacb41e5 -->

# Session 1355 — Plan Mode of 2026-11-30

**Map of the Cases** — cut from the Cases below, which follow whole; each box copies the box of its task line below and is no task of its own.

| Case | Name | ⛔ open stops | 🔍 open checks |
|---|---|---|---|
| 1118 | A hook keeps the searches of ask-guppi off the archive | 0 | 3 |
| 1119 | The milestone The clean branch moves to Closed | 0 | 1 |
| 1120 | The Backlog line of the Frontier takes a sign | 0 | 1 |

```mermaid
flowchart TD
    c1118["🧩 1118 — A hook keeps the searches of ask-guppi off the archive"]
    c1118_1["🧩 1118.1 — The hook refuses a search of ask-guppi that reaches the archive by less than a slug"]
    c1118_2["🧩 1118.2 — The Decision exclusion stays last in a Grep of ask-guppi"]
    c1118_3["🧩 1118.3 — The Decision refusals of ask-guppi stand beside the archive guard"]
    c1119["🧩 1119 — The milestone The clean branch moves to Closed"]
    c1120["🧩 1120 — The Backlog line of the Frontier takes a sign"]
    c1118 --> c1119
    c1119 --> c1120
    c1118 --> c1118_1
    c1118 --> c1118_2
    c1118 --> c1118_3
```

- 🧩 **1118 — A hook keeps the searches of ask-guppi off the archive** · `vault/raw/2026-11-30/1355/cases/case-1118.md`
- 🧩 **1118.1 — The hook refuses a search of ask-guppi that reaches the archive by less than a slug** · `vault/raw/2026-11-30/1355/cases/case-1118.md`
  - [x] By hand, first in Work Mode, before the hook changes: the main agent runs a Grep with the pattern `^type: lesson` over `vault/` with the glob `!**/archive/** !**/decisions/**`, in the mode that prints paths, and checks that it prints no path under `vault/archive/` or `vault/wiki/decisions/`; a path there stops Work Mode before the task of `grepguard.py`.
  - [ ] update `rule-ask` — a hook refuses a Glob of ask-guppi that reaches vault/archive/ by less than one whole file name and a Grep inside the archive, and leaves the archive out of a Grep over a folder that holds it
  - [ ] update `rule-hook-registry` — guppi grepguard registered on PreToolUse of Glob beside Grep (case 1118.1)
  - [x] `.guppi/guppi/grepguard.py`: `before` reads Glob beside Grep and Read. For a call whose `agent_type` is `ask-guppi`: a Glob reaches the archive when the folder it searches, its `path` read as `searched_folder` reads it, joined with its `pattern` (an absolute pattern taken as it stands, and a pattern with no `/` read as if `**/` stood before it, since such a pattern matches a file name at any depth below its folder), has a literal head, the parts before the first part that holds `*`, `?`, `[` or `{`, that lies in `archive_root` of `.guppi/guppi/cleanup.py`, or that holds that folder while the parts after the head can match the parts of the archive path below it (a part `**` matches any parts, a part with a wildcard matches by `fnmatch` with the case of a Windows path ignored, a part `{a,b}` when one of its alternatives does); such a Glob is refused by `permissionDecision: deny`, with a reason that names the path, the form `vault/archive/**/<slug>.md`, the folders `vault/wiki/` and `vault/raw/` and `rule-ask`, unless the last part of its pattern holds none of `*`, `?`, `[` and `{`. A Grep of `ask-guppi` whose searched folder lies in the archive, by `inside` of `.guppi/guppi/pageread.py`, is refused with the same kind of reason; a Grep of `ask-guppi` over a folder that holds the archive gets `!**/archive/**` before `!**/decisions/**`. `guarded_glob` takes the list of exclusions the call needs, takes off the words at the end of the glob that are exclusions of the list, and puts the list at the end in its order, `!**/decisions/**` last; it returns None when the end of the glob already holds the list. A Glob of any other agent passes unchanged, and a Grep of any other agent is judged as today. The module docstring says so.
  - [x] `.guppi/tests/test_grepguard.py`: the fixture adds `vault/archive/`; tests assert that a Glob of `ask-guppi` with `vault/**/*cart*` or `**/*cart*` from the root, `*cart*` with the `path` `vault/archive`, `*cart*` with the `path` `vault`, `*cart*` with no `path`, or `vault/*/x*.md` is refused with a reason that names `rule-ask`; that `vault/archive/**/rule-x.md`, `vault/**/rule-x.md`, `vault/wiki/**/*cart*`, `*cart*` with the `path` `vault/wiki`, `vault/wiki/decisions/*.md` and `vault/raw/**/*` pass unchanged; that a Grep of `ask-guppi` with the `path` `guppi` or `vault/raw` passes unchanged; that a Read of `case-guppi`, of the librarian and of a payload with no `agent_type` outside `vault/wiki/decisions/` passes unchanged; that a Grep of `ask-guppi` with the `path` `vault/archive` or a file in it is refused; that a Grep of `ask-guppi` over the root ends its glob with `!**/archive/** !**/decisions/**`, and one with the glob `*.md !**/decisions/**` becomes `*.md !**/archive/** !**/decisions/**`; that the same Glob and Grep of `case-guppi`, of the librarian and of a payload with no `agent_type` get no refusal and no archive exclusion; and that a Read of `ask-guppi` of a file under `vault/archive/` passes unchanged. The existing tests still pass, and the module docstring names `estimate-ask-keeps-its-searches-off-the-archive`.
  - [ ] create `estimate-ask-keeps-its-searches-off-the-archive` — Whether the PreToolUse hook grepguard refuses a Glob of ask-guppi that can reach vault/archive/ by less than one whole file name and a Grep of ask-guppi inside vault/archive/, leaves the archive out of a Grep of ask-guppi over a folder that holds it, and leaves the same calls of every other agent without a refusal or an archive exclusion
  - [ ] update `insight-ask-guppi-search-reaches-the-archive` — actioned: the hook grepguard refuses a Glob of ask-guppi that reaches vault/archive/ by less than one whole file name and a Grep inside the archive, and leaves the archive out of a Grep over a folder that holds it (case 1118.1)
  - [ ] `uv run --project .guppi guppi render`: `.claude/agents/ask-guppi.md`
  - [ ] `uv run --project .guppi guppi render`: `.claude/settings.json`
  - [ ] 🔍 read `estimate-ask-keeps-its-searches-off-the-archive` — Whether the PreToolUse hook grepguard refuses a Glob of ask-guppi that can reach vault/archive/ by less than one whole file name and a Grep of ask-guppi inside vault/archive/, leaves the archive out of a Grep of ask-guppi over a folder that holds it, and leaves the same calls of every other agent without a refusal or an archive exclusion
- 🧩 **1118.2 — The Decision exclusion stays last in a Grep of ask-guppi** · `vault/raw/2026-11-30/1355/cases/case-1118.md`
  - [ ] update `estimate-search-leaves-out-decisions-by-the-grep-hook` — the Criterion replaced whole — the hook also refuses a Glob or a Grep of ask-guppi that reaches the archive, and the Decision exclusion stays last; the method drops the Grep by hand in a subagent
  - [ ] 🔍 read `estimate-search-leaves-out-decisions-by-the-grep-hook`
- 🧩 **1118.3 — The Decision refusals of ask-guppi stand beside the archive guard** · `vault/raw/2026-11-30/1355/cases/case-1118.md`
  - [ ] update `estimate-search-leaves-out-decisions-refuses-ask-guppi` — the Criterion replaced whole — no Glob of ask-guppi is refused for printing the path of a Decision page, and the archive guard of ask-guppi is read by estimate-ask-keeps-its-searches-off-the-archive; the method drops the trial by ask-guppi
  - [ ] 🔍 read `estimate-search-leaves-out-decisions-refuses-ask-guppi`
- 🧩 **1119 — The milestone The clean branch moves to Closed** · `vault/raw/2026-11-30/1355/cases/case-1119.md`
  - [ ] update `entity-sprint-plugin` — the milestone The clean branch moves to Closed, its CI run read
  - [ ] create `estimate-sprint-plugin-clean-branch-milestone-is-closed` — Whether the sprint page holds no milestone The clean branch and Closed holds its line; read once
  - [ ] `uv run --project .guppi guppi sprint`
  - [ ] 🔍 read `estimate-sprint-plugin-clean-branch-milestone-is-closed` — Whether the sprint page holds no milestone The clean branch and Closed holds its line; read once
- 🧩 **1120 — The Backlog line of the Frontier takes a sign** · `vault/raw/2026-11-30/1355/cases/case-1120.md`
  - [ ] update `rule-orchestration` — the line Backlog: N items takes the sign 📦 before its first word wherever a reply shows the Frontier
  - [ ] update `rule-skill-hi` — the line Backlog: N items takes the sign orchestration.md sets for it (case 1120)
  - [ ] update `estimate-orchestration-marks-the-frontier-by-signs` — the Criterion replaced whole — the line Backlog: N items takes 📦 before its first word; the method also reads the update of rule-skill-hi in the Spec
  - [ ] `uv run --project .guppi guppi render`: `vault/wiki/orchestration.md`
  - [ ] `uv run --project .guppi guppi render`: `.claude/skills/hi/SKILL.md`
  - [ ] 🔍 read `estimate-orchestration-marks-the-frontier-by-signs`

## Case 1118 — A hook keeps the searches of ask-guppi off the archive

> **context:**
> The frame of `ask-guppi`, the Render of `rule-ask` in `.claude/agents/ask-guppi.md`, says that the archive, `vault/archive/`, is searched by slug alone, but nothing enforces that sentence. Twice at `/pre-spec` a search of the agent took in the archive: in session 2026-11-29 1943 a Grep over `vault/` with the glob `**/2026-11-2*/**/ledger.md` printed lines of an archived ledger (`lesson-prespec-ask-guppi-glob-reached-the-archive`), and in session 2026-11-30 1154 the Globs `vault/**/*output-it-did-not-run*` and `vault/**/*another-cases-line*` covered the archive by a fragment of a slug to judge that two slugs were free (`lesson-ask-searches-the-archive-by-a-fragment-of-a-slug`). The librarian clustered both under `insight-ask-guppi-search-reaches-the-archive`, `open`. The hook `grepguard`, `.guppi/guppi/grepguard.py`, runs on `PreToolUse` of `Read` and of `Grep` and guards only the Decision pages; `.claude/settings.json` registers no hook on `PreToolUse` of `Glob`.
>
> The person chose a hook on Glob and on Grep, for `ask-guppi` alone, since the frame of `case-guppi` asks it to read the case files of earlier sessions, which stand in the archive; a Grep over a folder that holds the archive runs with the archive left out; a Glob passes when the last part of its pattern is one whole file name; `rule-ask` holds the guard; and the unit test checks it. Case 1118.1 adds the guard and actions the Insight, whose two lessons the cascade of `generate` then archives, as `rule-insights-schema` sets it. Case 1118.2 replaces the Criterion of `estimate-search-leaves-out-decisions-by-the-grep-hook`, since 1118.1 makes two of its lines false: its last line says that the hook refuses no call but a Read or a Grep of `ask-guppi` on a Decision page, and its line that a glob already ending with `!**/decisions/**` is not changed fails for a Grep of `ask-guppi` over a folder that holds the archive. Its line that a Grep over a folder that does not hold the Decision pages passes unchanged fails too, for a Grep of `ask-guppi` inside the archive, so it now says that such a Grep gets no Decision exclusion, and 1118.1 says that a Grep of `ask-guppi` over a folder that neither holds nor lies in the archive or the Decision pages, such as a folder of the code that the frame of `ask-guppi` lets it search at `/pre-spec` (case 995.2), passes unchanged. Its last line keeps the promise that the hook refuses no other call, a Read of every agent outside the Decision pages included, since `grepguard` runs on every Read, and adds the archive refusals of `ask-guppi` to the calls it refuses. Its new `method` drops the Grep by hand in a subagent, since `case-schema.md` lets an Estimate whose target is no sprint page read no transcript once a Case gives it a new Criterion (case 1071.1); the Grep by hand in the main agent stays. Case 1118.3 replaces the Criterion of `estimate-search-leaves-out-decisions-refuses-ask-guppi`, on a finding of `/pre-spec`: its line that a Glob of `ask-guppi` that prints the path of a Decision page passes fails for a Glob such as `vault/**/decision-case-*.md`, which 1118.1 refuses since it reaches the archive by a wildcard, and its line that a Grep of `ask-guppi` over a folder that holds the Decision pages gets the exclusion as for any agent fails over `vault/` or the root, where `ask-guppi` alone also gets the exclusion of the archive. Its new Criterion keeps the Decision refusals, says that no Glob is refused for printing the path of a Decision page, and leaves what the hook does with a search of `ask-guppi` that reaches the archive to the new Estimate of 1118.1. It drops three lines that other sub-cases now hold, so that nothing is signed twice: a Read of `ask-guppi` outside the Decision pages passes, which the last line of 1118.2 holds, since the hook refuses no Read but one of `ask-guppi` on a Decision page; a Grep of `ask-guppi` over a folder that holds the Decision pages gets that exclusion as for any agent, which the first line of 1118.2 holds for every Grep; and a payload the hook cannot read lets the call pass, which the last line of 1118.2 holds too. Its new `method` runs the tests alone and drops the trial by `ask-guppi`, whose reading in its transcript `case-schema.md` forbids for a new Criterion of an Estimate whose target is no sprint page (case 1071.1); the trial passed on 2026-10-31, as its Result says. `estimate-ask-tries-a-decision-call-only-for-a-hook-trial` and `estimate-orchestration-starts-ask-guppi-for-a-hook-test` passed and name that trial in their `method`; they are not read again and stand. `estimate-ask-opens-a-decision-only-for-a-finding`, `estimate-page-read-cuts-the-history`, `estimate-search-leaves-out-decisions-in-every-agent` and `estimate-ask-tries-a-decision-call-only-for-a-hook-trial` each name `estimate-search-leaves-out-decisions-refuses-ask-guppi` as the reading of whether the hook refuses a Read or a Grep of `ask-guppi` on a Decision page, which its new Criterion still reads, so those lines stand.
>
> Choices of form. The guard goes into `grepguard.py` and not into a new module: that module already reads the folder of a call by `searched_folder` and the agent by `agent_type`, and two hooks that each return `updatedInput` on one Grep would rest on how Claude Code merges them, which I did not read. `rule-hook-registry` turns the matcher `Grep` into `Grep|Glob`, so the same command runs on Glob; a matcher with `|` already fires in this file, as `Edit|Write|MultiEdit` ran its hooks on the writes of this build. The archive exclusion stands just before `!**/decisions/**`, so the Decision exclusion stays last, as its Estimate and the Render of `rule-search-leaves-out-decisions` say. The path of the archive comes from `archive_root` of `.guppi/guppi/cleanup.py`, the one function of that name (a Grep `archive_root` over `.guppi/guppi/` printed only `cleanup.py`), and the test of a path inside a folder from `inside` of `.guppi/guppi/pageread.py`. By `rule-one-judgment-one-implementation`, a Grep `fnmatch|has_magic|wildcard` over `.guppi/guppi/` printed no file, so no code there judges whether a glob pattern reaches a folder, and the new judgment lives in `grepguard.py` alone. I read `before`, `searched_folder`, `guarded_glob` and `refused` of `grepguard.py`, `inside` of `pageread.py` and `archive_root` of `cleanup.py` for the claims on the hook. `rule-ask` has `core: true` and is `built`; by the docstring of `.guppi/guppi/ship.py`, a page that was `built` and only waits for the reading of a newer Estimate does not stop `guppi ship`, so the new Estimate blocks no clean copy.
>
> The facts of Claude Code rest on its documentation. https://code.claude.com/docs/en/hooks says that `agent_type` is present when the hook fires inside a subagent, that the matcher of `PreToolUse` filters on the tool name, and that `permissionDecision: deny` blocks the call. https://code.claude.com/docs/en/tools-reference says that Glob finds files by name and takes a `pattern` and a `path`; it does not say how deep a pattern with no `/` reaches. In this build a Glob `*grepguard*` with the `path` `c:\PROJECTS\GUPPI\.guppi` printed `.guppi/guppi/grepguard.py`, `.guppi/tests/test_grepguard.py` and two files under `__pycache__/`, two levels below its `path`, so a pattern with no `/` reaches every folder below the folder it searches, and the hook reads it as if `**/` stood before it, on a finding of `/pre-spec`. The docstring of `grepguard.py` says the Grep tool reads its glob in order, so an exclusion written first left nothing out (case 664). Whether a Grep with the glob `!**/archive/** !**/decisions/**` prints no file under either folder was not run; it rests on that order, and the first task of 1118.1 runs it in Work Mode before the hook changes.
>
> The Estimates. Of `rule-ask`, `estimate-ask-searches-at-prespec` says that no search of the agent at `/pre-spec` reaches `vault/archive/`; it reads the searches of the agent, the hook makes that line no less true, and its Criterion stands. `estimate-ask-query-before-a-create` reads the vault query that `case-guppi` runs itself, which the guard does not cover, and it stands, `pending` and put off by `decision-case-1108`. `estimate-ask-finds`, `estimate-ask-opens-a-decision-only-for-a-finding` and `estimate-ask-tries-a-decision-call-only-for-a-hook-trial` speak of the form of the answer and of the Decision pages, and stand. `estimate-search-leaves-out-decisions-refuses-ask-guppi` takes a new Criterion in 1118.3. `estimate-hook-registry-rendered` stands, since an `update` of a Render touches no Estimate of the live reading. `estimate-settings` reads that the settings file is rendered whole and parses, which the new matcher keeps. `estimate-search-leaves-out-decisions-in-every-agent` reads that the agents load `.claude/rules/search-leaves-out-decisions.md` and reach a Decision page only for a reason of their frame, and `estimate-orchestration-starts-ask-guppi-for-a-hook-test` reads that the main agent starts `ask-guppi` outside `/pre-spec` only for a hook test; neither speaks of the archive, and both stand. `lesson-hooks-matching-hooks-of-one-event-run-in-parallel` says that Claude Code runs the matching hooks of one event in parallel, which is one more reason to keep the guard in one hook. The check of this file listed other pages and files that name `rule-ask`, `ask-guppi`, `rule-hook-registry` or `settings.json`; by their purpose lines they speak of other things, such as the build of a Case, the install, the Stop hooks or the readings of other hooks. A Grep `archive|Glob` over `.claude/skills/pre-spec/SKILL.md` printed nothing, so the steps of `/pre-spec` set no search of the archive.
>
> The searches. Glob becomes a new tool of the hook `grepguard`, so I searched for the hook by name: a Grep `grepguard` over the repository root with the glob `{vault/wiki,.claude,.guppi/guppi}/**`, in the mode that prints paths, printed `vault/wiki/sprint.md`, `.claude/settings.json`, `vault/wiki/log.md`, `vault/wiki/rules/rule-hook-registry.md`, `vault/wiki/estimates/estimate-sprint-plugin-code-mode-hooks-answer-its-calls.md`, `.guppi/guppi/cli.py`, `vault/wiki/rules/rule-search-leaves-out-decisions.md`, `vault/wiki/estimates/estimate-search-leaves-out-decisions-refuses-ask-guppi.md`, `vault/wiki/estimates/estimate-search-leaves-out-decisions-by-the-grep-hook.md` and `.guppi/guppi/grepguard.py`. The Purpose and the Render of `rule-search-leaves-out-decisions` speak of what the hook does on Grep and on Read for the Decision pages, which stays true. The docstring of `cli.py` lists `grepguard` among the hook commands, which stays true. The Code Mode Estimate and its line in `sprint.md` speak of the inputs that `grepguard` rewrites in Code Mode, a reading that passed, and stand; `log.md` is not read. A Grep `ask-guppi.*archive|archive.*ask-guppi` over the repository root with the glob `{.claude/**,vault/wiki/rules/**,vault/wiki/estimates/**,vault/wiki/entities/**}` printed `.claude/agents/case-guppi.md`, `vault/wiki/rules/rule-case-build.md`, `vault/wiki/rules/rule-ask.md`, `vault/wiki/estimates/estimate-ask-query-before-a-create.md`, `vault/wiki/entities/entity-glossary.md`, `vault/wiki/rules/rule-orchestration.md` and `vault/wiki/estimates/estimate-ask-searches-at-prespec.md`. The frame of `case-guppi` and its Rule page stand, since the guard does not cover that agent; the glossary row of `ask-guppi` says the archive is answered by slug alone, which stays true; the line of `rule-orchestration` that the main agent dispatches `ask-guppi` in Work Mode only for a test by hand of a hook stands, since this Case asks for no such test. A Grep `settings\.json|ask-guppi\.md|rule-ask|rule-hook-registry` over `.guppi/tests/`, in the mode that prints paths, printed `test_ship.py`, `test_ratified.py`, `test_render.py`, `test_guppi_package.py` and `test_guard.py`. Of these, only `settings_commands` of `test_guppi_package.py` reads the live `.claude/settings.json`, and the two tests that call it judge the commands of the hooks, which the new matcher does not change; that test was not run on the new text. No test reads `.claude/agents/ask-guppi.md` live. A Grep `lesson\[error\]|\{addresses:` over the ledger of this session printed nothing, so this Case closes no lesson of its session.

> **problem:**
> The frame of `ask-guppi` sets that the archive is searched by slug alone, but no hook keeps a Glob or a Grep of the agent off `vault/archive/`, so twice at `/pre-spec` its search took in the archive, once printing the lines of an archived ledger.

> **recommend:**
> - **How the archive is kept out of the searches of ask-guppi**
>   - Recommended: (a) a hook on both Glob and Grep.
>   - Answer: agreed, (a).
> - **Which agents the guard covers**
>   - Recommended: (a) `ask-guppi` only.
>   - Answer: agreed, (a).
> - **What the hook does with a Grep over a folder that holds the archive**
>   - Recommended: (a) add an exclusion of the archive, and let the search run.
>   - Answer: agreed, (a).
> - **Which Glob passes the guard**
>   - Recommended: (a) any Glob whose last part is one whole file name with no wildcard.
>   - Answer: agreed, (a).
> - **Which page holds the guard**
>   - Recommended: (a) `rule-ask`.
>   - Answer: agreed, (a).
> - **How the guard is checked**
>   - Recommended: (a) the unit test alone.
>   - Answer: agreed, (a).

### Case 1118.1 — The hook refuses a search of ask-guppi that reaches the archive by less than a slug

> **given:**
> `rule-ask`: the frame of `ask-guppi`, which holds the rule of the archive by slug alone and now lists the hook.
> **＋** `rule-hook-registry`: the registrations of the hooks, rendered into `.claude/settings.json`.
> **＋** `.guppi/guppi/grepguard.py`: the `PreToolUse` hook that judges the call.
> **＋** `.guppi/tests/test_grepguard.py`: the tests of the hook.
> **＋** `estimate-ask-keeps-its-searches-off-the-archive`: the new check of the guard.
> **＋** `insight-ask-guppi-search-reaches-the-archive`: the Insight this Case actions.
> **＋** `vault/archive/`: the archive, which the frame of `ask-guppi` searches by slug alone.

> **when:**
> An agent calls Glob or Grep, and `uv run --project .guppi guppi grepguard` of `.guppi/guppi/grepguard.py`, registered on `PreToolUse` of `Glob` and of `Grep` in `.claude/settings.json`, reads the call with its `agent_type`.

> **then:**
> A Glob of `ask-guppi` whose folder and pattern can reach `vault/archive/` is refused by `permissionDecision: deny`, with a reason that names `rule-ask` and the form of a check by slug, unless the last part of its pattern is one whole file name with no wildcard.
> **＋** A Glob of `ask-guppi` whose last part is one whole file name passes unchanged, and so does a Glob of `ask-guppi` that cannot reach `vault/archive/`.
> **＋** A Grep of `ask-guppi` whose `path` is `vault/archive/` or lies in it is refused by `permissionDecision: deny`, with a reason that names `rule-ask`.
> **＋** A Grep of `ask-guppi` over a folder that holds `vault/archive/` runs with an exclusion of the archive in its `glob`, just before the Decision exclusion that ends it.
> **＋** A Grep of `ask-guppi` over a folder that neither holds nor lies in `vault/archive/` or the Decision pages, such as a folder of the code, passes unchanged.
> **－** A Glob or a Grep of another agent, `case-guppi` and the librarian included, gets no refusal and no exclusion of the archive.
> **－** A Read of `ask-guppi` of a page under `vault/archive/` is not judged by this guard.

```then
create:
- slug: estimate-ask-keeps-its-searches-off-the-archive
  ref: rule-ask
  kind: QA
  purpose: Whether the PreToolUse hook grepguard refuses a Glob of ask-guppi that can reach vault/archive/ by less than one whole file name and a Grep of ask-guppi inside vault/archive/, leaves the archive out of a Grep of ask-guppi over a folder that holds it, and leaves the same calls of every other agent without a refusal or an archive exclusion
  method: uv run --project .guppi pytest .guppi/tests/test_grepguard.py
  tags:
  - harness
  - hooks
  - prespec
update:
- slug: rule-ask
  replace:
  - old: asks what it said or why it was withdrawn (case 105.1).
    new: asks what it said or why it was withdrawn (case 105.1). When you run as the agent `ask-guppi`, a hook refuses a Glob of yours that can reach `vault/archive/` unless the last part of its pattern is one whole file name with no wildcard, such as `vault/archive/**/<slug>.md` or `vault/**/<slug>.md`; it refuses a Grep inside `vault/archive/` too, and leaves the archive out of a Grep over a folder that holds it (as set in case 1118.1).
  set:
    implementation_ref:
    - .guppi/guppi/grepguard.py
    - .guppi/tests/test_grepguard.py
    - .claude/settings.json
  change: a hook refuses a Glob of ask-guppi that reaches vault/archive/ by less than one whole file name and a Grep inside the archive, and leaves the archive out of a Grep over a folder that holds it
- slug: rule-hook-registry
  replace:
  - old: '{ "matcher": "Grep",'
    new: '{ "matcher": "Grep|Glob",'
  change: guppi grepguard registered on PreToolUse of Glob beside Grep (case 1118.1)
- slug: insight-ask-guppi-search-reaches-the-archive
  set:
    status: actioned
    addressed_by: decision-case-1118.1
  change: 'actioned: the hook grepguard refuses a Glob of ask-guppi that reaches vault/archive/ by less than one whole file name and a Grep inside the archive, and leaves the archive out of a Grep over a folder that holds it (case 1118.1)'
```

```tasks
- [x] By hand, first in Work Mode, before the hook changes: the main agent runs a Grep with the pattern `^type: lesson` over `vault/` with the glob `!**/archive/** !**/decisions/**`, in the mode that prints paths, and checks that it prints no path under `vault/archive/` or `vault/wiki/decisions/`; a path there stops Work Mode before the task of `grepguard.py`.
- [ ] update `rule-ask`
- [ ] update `rule-hook-registry`
- [x] `.guppi/guppi/grepguard.py`: `before` reads Glob beside Grep and Read. For a call whose `agent_type` is `ask-guppi`: a Glob reaches the archive when the folder it searches, its `path` read as `searched_folder` reads it, joined with its `pattern` (an absolute pattern taken as it stands, and a pattern with no `/` read as if `**/` stood before it, since such a pattern matches a file name at any depth below its folder), has a literal head, the parts before the first part that holds `*`, `?`, `[` or `{`, that lies in `archive_root` of `.guppi/guppi/cleanup.py`, or that holds that folder while the parts after the head can match the parts of the archive path below it (a part `**` matches any parts, a part with a wildcard matches by `fnmatch` with the case of a Windows path ignored, a part `{a,b}` when one of its alternatives does); such a Glob is refused by `permissionDecision: deny`, with a reason that names the path, the form `vault/archive/**/<slug>.md`, the folders `vault/wiki/` and `vault/raw/` and `rule-ask`, unless the last part of its pattern holds none of `*`, `?`, `[` and `{`. A Grep of `ask-guppi` whose searched folder lies in the archive, by `inside` of `.guppi/guppi/pageread.py`, is refused with the same kind of reason; a Grep of `ask-guppi` over a folder that holds the archive gets `!**/archive/**` before `!**/decisions/**`. `guarded_glob` takes the list of exclusions the call needs, takes off the words at the end of the glob that are exclusions of the list, and puts the list at the end in its order, `!**/decisions/**` last; it returns None when the end of the glob already holds the list. A Glob of any other agent passes unchanged, and a Grep of any other agent is judged as today. The module docstring says so.
- [x] `.guppi/tests/test_grepguard.py`: the fixture adds `vault/archive/`; tests assert that a Glob of `ask-guppi` with `vault/**/*cart*` or `**/*cart*` from the root, `*cart*` with the `path` `vault/archive`, `*cart*` with the `path` `vault`, `*cart*` with no `path`, or `vault/*/x*.md` is refused with a reason that names `rule-ask`; that `vault/archive/**/rule-x.md`, `vault/**/rule-x.md`, `vault/wiki/**/*cart*`, `*cart*` with the `path` `vault/wiki`, `vault/wiki/decisions/*.md` and `vault/raw/**/*` pass unchanged; that a Grep of `ask-guppi` with the `path` `guppi` or `vault/raw` passes unchanged; that a Read of `case-guppi`, of the librarian and of a payload with no `agent_type` outside `vault/wiki/decisions/` passes unchanged; that a Grep of `ask-guppi` with the `path` `vault/archive` or a file in it is refused; that a Grep of `ask-guppi` over the root ends its glob with `!**/archive/** !**/decisions/**`, and one with the glob `*.md !**/decisions/**` becomes `*.md !**/archive/** !**/decisions/**`; that the same Glob and Grep of `case-guppi`, of the librarian and of a payload with no `agent_type` get no refusal and no archive exclusion; and that a Read of `ask-guppi` of a file under `vault/archive/` passes unchanged. The existing tests still pass, and the module docstring names `estimate-ask-keeps-its-searches-off-the-archive`.
- [ ] create `estimate-ask-keeps-its-searches-off-the-archive`
- [ ] update `insight-ask-guppi-search-reaches-the-archive`
- [ ] `uv run --project .guppi guppi render`: `.claude/agents/ask-guppi.md`
- [ ] `uv run --project .guppi guppi render`: `.claude/settings.json`
- [ ] read `estimate-ask-keeps-its-searches-off-the-archive`
```

### Case 1118.2 — The Decision exclusion stays last in a Grep of ask-guppi

> **given:**
> `estimate-search-leaves-out-decisions-by-the-grep-hook`: its Criterion and its `method` are set anew.
> **＋** `.guppi/guppi/grepguard.py`: the hook whose Grep exclusion it reads.
> **＋** `.guppi/tests/test_grepguard.py`: the tests its `method` runs.
> **＋** `rule-search-leaves-out-decisions`: the rule of the Decision exclusion.
> **＋** `.claude/settings.json`: the file that registers the hook.
> **＋** `vault/wiki/decisions/`: the Decision pages that the exclusion leaves out.
> **＋** `!**/decisions/**`: the exclusion that the hook puts at the end of a `glob`.

> **when:**
> The main agent or any subagent calls Grep, and `uv run --project .guppi guppi grepguard` of `.guppi/guppi/grepguard.py`, registered on `PreToolUse` of `Grep` in `.claude/settings.json`, reads the call.

> **then:**
> When the searched folder — the `path` of the call, or the working directory when the call has none — is a folder that holds `vault/wiki/decisions/`, the hook returns the call by `updatedInput` with `!**/decisions/**` at the end of its `glob`, after a space when the `glob` holds another filter, and with no permission decision.
> **＋** A `glob` that already ends with `!**/decisions/**` gets no second one at its end; one that holds it elsewhere gets it again at the end.
> **＋** The Grep then prints no line and no path of a file under `vault/wiki/decisions/`.
> **＋** A call of the librarian is changed in the same way as a call of any other agent.
> **－** A Grep of an agent other than `ask-guppi` whose `path` is `vault/wiki/decisions/` or lies in it passes unchanged: an agent greps there only for a reason of its frame.
> **－** A Grep whose `path` is one file outside `vault/wiki/decisions/`, or a folder that does not hold `vault/wiki/decisions/`, gets no Decision exclusion.
> **－** The hook refuses no call, a Read of any agent included, but a Read or a Grep of `ask-guppi` on a Decision page and a Glob or a Grep of `ask-guppi` that reaches the archive; a payload it cannot read or an error lets the call pass unchanged, with one line on stderr for an error.

```then
update:
- slug: estimate-search-leaves-out-decisions-by-the-grep-hook
  set:
    status: pending
    method: uv run --project .guppi pytest .guppi/tests/test_grepguard.py, then by hand in Work Mode a Grep over vault/wiki/ with no glob in the main agent, whether it prints a file under vault/wiki/decisions/, recorded in the estimate line
  change: the Criterion replaced whole — the hook also refuses a Glob or a Grep of ask-guppi that reaches the archive, and the Decision exclusion stays last; the method drops the Grep by hand in a subagent
```

```tasks
- [ ] update `estimate-search-leaves-out-decisions-by-the-grep-hook`
- [ ] read `estimate-search-leaves-out-decisions-by-the-grep-hook`
```

### Case 1118.3 — The Decision refusals of ask-guppi stand beside the archive guard

> **given:**
> `estimate-search-leaves-out-decisions-refuses-ask-guppi`: its Criterion and its `method` are set anew.
> **＋** `.guppi/guppi/grepguard.py`: the hook whose refusals it reads.
> **＋** `.guppi/tests/test_grepguard.py`: the tests its `method` runs.
> **＋** `rule-search-leaves-out-decisions`: the rule of the Decision pages.
> **＋** `.claude/settings.json`: the file that registers the hook.
> **＋** `vault/wiki/decisions/`: the Decision pages.
> **＋** `vault/archive/`: the archive, whose searches another check reads.
> **＋** `estimate-ask-keeps-its-searches-off-the-archive`: the check of the archive guard.

> **when:**
> `ask-guppi` calls Read with a `file_path` under `vault/wiki/decisions/`, or Grep with a `path` that is `vault/wiki/decisions/` or lies in it, and `uv run --project .guppi guppi grepguard` of `.guppi/guppi/grepguard.py`, registered on `PreToolUse` of `Read` and of `Grep` in `.claude/settings.json`, reads the call with `agent_type` `ask-guppi`.

> **then:**
> The hook refuses the call by `permissionDecision: deny`, with a reason that names the path and `rule-search-leaves-out-decisions`, and exits 0; the call does not run.
> **＋** The same Read or Grep by the main agent, by `case-guppi` or by the librarian passes unchanged.
> **－** No Glob of `ask-guppi` is refused for printing the path of a Decision page: a path is no text of the page.
> **－** What the hook does with a Glob or a Grep of `ask-guppi` that reaches `vault/archive/`, the exclusion of the archive included, is outside this promise: `estimate-ask-keeps-its-searches-off-the-archive` reads it.

```then
update:
- slug: estimate-search-leaves-out-decisions-refuses-ask-guppi
  set:
    status: pending
    method: uv run --project .guppi pytest .guppi/tests/test_grepguard.py
  change: the Criterion replaced whole — no Glob of ask-guppi is refused for printing the path of a Decision page, and the archive guard of ask-guppi is read by estimate-ask-keeps-its-searches-off-the-archive; the method drops the trial by ask-guppi
```

```tasks
- [ ] update `estimate-search-leaves-out-decisions-refuses-ask-guppi`
- [ ] read `estimate-search-leaves-out-decisions-refuses-ask-guppi`
```

## Case 1119 — The milestone The clean branch moves to Closed

> **context:**
> The sprint page `entity-sprint-plugin` lists its open work under `## Milestones` and its finished work under `## Closed`, and `guppi sprint` writes `vault/wiki/sprint.md` from it. The milestone The clean branch still says that what remains is a push of `plugin` and a tag `prod-x.y.z` by the owner, and a reading of the CI run. That push came: the Result of `estimate-sprint-plugin-ci-writes-a-clean-branch`, status `passed`, checked 2026-11-03, reads run 41552724295 on the tag `prod-0.3.0` and finds the run succeeded. The brief of session 1154 reports under Flags that `sprint.md` marks the milestone `[x]` while the page says the push remains. The person chose to move the milestone to `## Closed`, as Case 1075 did for the finished work of The plugin. One `replace` pair takes the heading and the item of The clean branch out of `## Milestones`, whose text from the heading to the heading of The plugin is one section; a second pair adds a line after the last line of `## Closed`. `guppi sprint` copies `## Closed` as it stands (`.guppi/guppi/sprint.py`, the function that builds the file, lines 260 to 267 read). The check of this file listed pages that name `entity-sprint-plugin`; `entity-sprint` speaks of milestones only in its purpose line, and the others, the Estimates of the sprint page, `rule-guppi-config`, `rule-morph`, `rule-spec-box`, a lesson, `.guppi/guppi/lint.py`, `test_lint.py` and `test_prespec.py`, speak of other things than this milestone, so they stand. The promise is checked by a new one-off Estimate on the sprint page, a choice of form, as for Case 1075. `estimate-sprint-plugin-plugin-milestone-holds-the-merge-and-the-close` has a `－` line that the milestone The clean branch stays as it was; it is a passed one-off Estimate, so it gets no `update` (case 1063.1). `estimate-sprint-plugin-ci-writes-a-clean-branch` checks the CI run, not the page text, so its Criterion stands. A Grep of `.guppi/tests/` for `entity-sprint-plugin` finds only tests that write their own copy under a temporary folder (`test_casecheck.py`, `test_prespec.py`) or a string (`test_lint.py`), so no test reads the live page.

> **problem:**
> The sprint page says the milestone The clean branch waits for a push that already came and passed its reading, while `sprint.md` marks it done.

> **recommend:**
> - **What happens to the milestone "The clean branch" on the sprint page**
>   - Recommended: (a) move the milestone to Closed.
>   - Answer: agreed, (a).

> **given:**
> `entity-sprint-plugin`: the sprint page whose milestone moves.
> **＋** `estimate-sprint-plugin-clean-branch-milestone-is-closed`: the new one-off check of the move.

> **when:**
> Someone reads the `## Milestones` and the `## Closed` of `entity-sprint-plugin` in the Spec, at the Retro of the session that ratified this Criterion.

> **then:**
> `## Milestones` holds no milestone The clean branch, and the milestone The plugin is its first milestone.
> **＋** `## Closed` holds, after the lines it held, a line for the clean branch that CI writes on a tag `prod-x.y.z`.
> **－** The milestone The plugin, the `## Backlog` and the Purpose of `entity-sprint-plugin` stay as they were.

```then
create:
- slug: estimate-sprint-plugin-clean-branch-milestone-is-closed
  ref: entity-sprint-plugin
  kind: QA
  purpose: Whether the sprint page holds no milestone The clean branch and Closed holds its line; read once
  method: 'by hand, at the Retro of the session that sets this Criterion: the update of entity-sprint-plugin in the Spec read against the Criterion, recorded in the estimate line'
  once: true
  tags:
  - sprint
  - workflow
update:
- slug: entity-sprint-plugin
  replace:
  - old: |-
      ### The clean branch

      - [[rule-clean-branch]], [[estimate-sprint-plugin-ci-writes-a-clean-branch]] — CI that writes a clean version of the project to a branch of its own with no case references in its texts and no session data such as the Frontier or the sprint; what remains: the owner pushes `plugin` and a tag of the form `prod-x.y.z` on its last commit, and the CI run it starts is read by its Estimate; while a page with `core: true` that blocks the build stands — a `draft` one never `built`, or one with an Estimate `failed` — that run writes nothing to `prod`

      ### The plugin
    new: '### The plugin'
  - old: '- The README on what the project is and what it is for and on its main parts and its use, as the person confirmed it (case 1075)'
    new: |-
      - The README on what the project is and what it is for and on its main parts and its use, as the person confirmed it (case 1075)
      - The clean branch: CI writes a clean version of the project, with no case references and no session data, to the branch `prod` on a tag of the form `prod-x.y.z`, read on the tag `prod-0.3.0` (case 1119)
  change: the milestone The clean branch moves to Closed, its CI run read
```

```tasks
- [ ] update `entity-sprint-plugin`
- [ ] create `estimate-sprint-plugin-clean-branch-milestone-is-closed`
- [ ] `uv run --project .guppi guppi sprint`
- [ ] read `estimate-sprint-plugin-clean-branch-milestone-is-closed`
```

## Case 1120 — The Backlog line of the Frontier takes a sign

> **context:**
> When the main agent shows the Frontier in the chat, each line takes after its box the sign of its kind: 🧩 for a `C` line, 🔧 for a `W` line, ❓ for an `A` line, ⛔ for an `A` line of the source `stop`, and ✅ for a closed line. The last sentence of `## The acknowledging reply` in the Render of `rule-orchestration` sets these signs (case 1078.3), and the Render of `rule-skill-hi` gives the first reply of `/hi` the same signs by a pointer to `orchestration.md`. The list `## Cases` ends with the line `Backlog: N items`. That line has no box, so no sign is set for it, and it is the one line of the Frontier shown with none. The person asked for a sign there and chose 📦. `frontier.md` keeps no sign on any line, the Backlog line included.
>
> Choices of form. The sign is set in `rule-orchestration` in a new sentence after the sentence of the signs, so that the pointer to this Case ends its own sentence, as `case-schema.md` sets for a page with `core: true`. The sign stands before the first word of the line, since the line has no box. It covers each reply that shows the line, the first reply of `/hi` included. In `rule-skill-hi`, the clause that puts the Backlog line last now says that the line takes the sign `orchestration.md` sets for it. Without this, its clause that each line takes its sign after its box would leave the Backlog line out. That new text carries no pointer to this Case, because the clause ends inside a sentence that runs on. The promise is checked by `estimate-orchestration-marks-the-frontier-by-signs`. Its Criterion is replaced whole, with one more line for the Backlog sign. Its last line now says that the first reply of `/hi` keeps the form of `rule-skill-hi` but for the signs. Its `purpose` is set anew, since it lists the kinds of lines with a sign. Its `method` is set anew after a finding of `/pre-spec`. Before, it read only the new Render of `rule-orchestration` in the Spec at Retro. The new `when` also rests on the text of `rule-skill-hi`, and a reply of `/hi` with the new skill comes only in a later session. So the `method` now also reads the `update` of `rule-skill-hi` in the Spec, and the whole reading is taken at the Retro of this session.
>
> The frame. `estimate-hi-writes-frontier` of `rule-skill-hi` says that the Backlog line comes last and that each line takes the sign `orchestration.md` sets for its kind. Both stay true, so its Criterion stands. An `update` of a Render touches no Estimate of the live reading, and the behaviour is checked by the Estimate of the signs. Replacing it would set it `pending`, and its `method` has parts that wait for events in later sessions. The other Estimates of `rule-skill-hi` and the Estimates of `rule-orchestration` whose `purpose` speaks of the Frontier speak of other things: no read calls, the readings, a conserved Spec, the parts of the acknowledging reply, the Frontier after a closed line, and the opening of a sprint. `rule-orchestration` is `draft`, and the Case does not change that. No code reads the signs in a reply. `FRONTIER_LINE` of `.guppi/guppi/generate.py`, the pattern `^- \[([ x-])\] (\S+)(.*)$`, reads only box lines of `frontier.md`, and that file does not change. The signs of `.guppi/guppi/ratified.py` belong to the map of the Cases in the Spec. `QUESTION_MARK` of `.guppi/guppi/casecheck.py` belongs to the rounds. Three lines of the old Criterion change on purpose. `when` now also names the render of `.claude/skills/hi/SKILL.md`, since the new line covers the first reply of `/hi`. The `－` line on `frontier.md` now names the Backlog line. The last `－` line now leaves the signs of the first reply of `/hi` to this Criterion. The check of this file listed many pages and files that name `rule-orchestration`, `orchestration.md`, `rule-skill-hi`, `SKILL.md` or `/hi`, and I judged them by their purpose lines. Those that speak of the Frontier in a reply were read by a Grep `sign|Backlog|checklist`. `estimate-orchestration-acknowledging-reply` and `estimate-orchestration-shows-the-frontier-after-a-closed-line` set the folds of the checklist and no sign. `estimate-orchestration-acknowledges-the-opening-with-the-frontier` names no sign. The rows of `entity-glossary` on Plan Mode, `backlog.md` and `/hi` name no sign. `rule-backlog` speaks of the count. All of these stand. The others speak of other things, such as the dispatch of `case-guppi`, the batches, the other skills and the hooks.
>
> The searches. A Grep `Backlog: ` over the repository root with the glob `{vault/wiki,.claude,.guppi/guppi,.guppi/tests}/**`, in the mode that prints paths, printed `.claude/skills/hi/SKILL.md`, `vault/wiki/log.md`, `.guppi/tests/test_frontierguard.py`, `vault/wiki/rules/rule-skill-hi.md`, `vault/wiki/estimates/estimate-hi-writes-frontier.md`, `.guppi/guppi/prespec.py`, `.guppi/tests/test_prespec.py` and `vault/wiki/estimates/estimate-prespec-checks-the-frontier.md`. The skill file is the render of `rule-skill-hi`. The docstring of `prespec.py` and `estimate-prespec-checks-the-frontier` say that the line is not read in `frontier.md`. The two tests write the line into a copy of `frontier.md`. All of these stay true, and `log.md` is not read. To find each text that lists the signs, a Grep `🔧` over the repository root with the glob `{vault/wiki,.claude,.guppi/guppi}/**`, in the mode that prints paths, printed `vault/wiki/orchestration.md`, `vault/wiki/rules/rule-orchestration.md` and `vault/wiki/estimates/estimate-orchestration-marks-the-frontier-by-signs.md`, and this Case changes all three. A Grep `orchestration\.md|rule-orchestration|skills/hi|rule-skill-hi` over `.guppi/tests/`, in the mode that prints paths, printed `test_ship.py`, `test_lint.py`, `test_ratified.py`, `test_prespec.py`, `test_onward.py`, `test_orchestration.py` and `test_guard.py`. `test_orchestration.py` reads from the live `orchestration.md` only the blocks tagged `showing` and `defer`, which this Case leaves as they are. `test_the_shipped_pages_name_no_fixed_main_branch` of `test_ship.py` reads the live `rule-skill-hi` for a fixed name `main`, and the new text holds none. The other files use these names in strings or in copies under a temporary folder. The ledger of the session holds no `error` lesson, so this Case closes none. The Cases 1118 and 1119 of this session change other pages.

> **problem:**
> The line `Backlog: N items` is the one line of the Frontier that the chat shows with no sign, while every other line carries the sign of its kind.

> **recommend:**
> - **Which sign the line `Backlog: N items` takes**
>   - Recommended: (a) 🗄️, a filing cabinet.
>   - Answer: (b) 📦, a parcel.

> **given:**
> `rule-orchestration`: the signs of the Frontier lines in the chat, rendered into `vault/wiki/orchestration.md`.
> **＋** `rule-skill-hi`: the first reply of `/hi`, rendered into `.claude/skills/hi/SKILL.md`.
> **＋** `estimate-orchestration-marks-the-frontier-by-signs`: its Criterion, `purpose` and `method` are set anew.
> **＋** `vault/wiki/orchestration.md`: the file the main agent loads at `/hi`.
> **＋** `.claude/skills/hi/SKILL.md`: the skill `/hi`.
> **＋** `raw/<date>/<hi HHMM>/frontier.md`: the Frontier file, which holds no sign.
> **＋** `.guppi/guppi/generate.py`: its `FRONTIER_LINE` reads the lines of the Frontier file.

> **when:**
> The main agent shows the lines of `raw/<date>/<hi HHMM>/frontier.md` as a checklist in a reply, with `vault/wiki/orchestration.md` rendered from `rule-orchestration` and `.claude/skills/hi/SKILL.md` rendered from `rule-skill-hi`.

> **then:**
> Each line stands with the sign of its kind after its box: 🧩 for a `C` line, 🔧 for a `W` line, ❓ for an `A` line.
> **＋** An `A` line of the source `stop` takes ⛔ in place of ❓.
> **＋** A closed line takes ✅, and so does the line that folds the closed lines.
> **＋** The line `Backlog: N items`, which has no box, stands with 📦 before its first word, in each such reply and in the first reply of `/hi`.
> **＋** The id and the rest of each line follow the sign as `frontier.md` holds them.
> **－** `raw/<date>/<hi HHMM>/frontier.md` holds no sign, the line `Backlog: N items` included, so `FRONTIER_LINE` of `.guppi/guppi/generate.py` reads the id of each line as before.
> **－** But for the signs, the first reply of `/hi` shows its Frontier in the form `rule-skill-hi` sets.

```then
update:
- slug: rule-orchestration
  replace:
  - old: since the scripts read the first word after the box as the id of a line (as set in case 1078.3).
    new: 'since the scripts read the first word after the box as the id of a line (as set in case 1078.3). The line `Backlog: N items`, which has no box, stands with 📦 before its first word in each such reply and in the first reply of `/hi`, while `frontier.md` holds it with no sign (as set in case 1120).'
  change: 'the line Backlog: N items takes the sign 📦 before its first word wherever a reply shows the Frontier'
- slug: rule-skill-hi
  replace:
  - old: 'the line `Backlog: N items` last;'
    new: 'the line `Backlog: N items` last, with the sign that `orchestration.md` sets for it before its first word;'
  change: 'the line Backlog: N items takes the sign orchestration.md sets for it (case 1120)'
- slug: estimate-orchestration-marks-the-frontier-by-signs
  set:
    status: pending
    purpose: 'Whether each line of the Frontier that a reply of the main agent shows stands with the sign of its kind after its box — C, W, A, a stop line, a closed line and the folded closed lines — and the line Backlog: N items with 📦 before its first word, the first reply of /hi included, while frontier.md holds no sign'
    method: 'by hand at Retro of the session that changes it: the new Render of rule-orchestration and the update of rule-skill-hi in the Spec, read against the Criterion, recorded in the estimate line'
  change: 'the Criterion replaced whole — the line Backlog: N items takes 📦 before its first word; the method also reads the update of rule-skill-hi in the Spec'
```

```tasks
- [ ] update `rule-orchestration`
- [ ] update `rule-skill-hi`
- [ ] update `estimate-orchestration-marks-the-frontier-by-signs`
- [ ] `uv run --project .guppi guppi render`: `vault/wiki/orchestration.md`
- [ ] `uv run --project .guppi guppi render`: `.claude/skills/hi/SKILL.md`
- [ ] read `estimate-orchestration-marks-the-frontier-by-signs`
```

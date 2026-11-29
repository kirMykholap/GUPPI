<!-- approved 02:13:28 · session 50a282c2 -->

# Session 2135 — the frontierguard defect on slugs that end in frontier

**Map of the Cases** — cut from the Cases below, which follow whole; each box copies the box of its task line below and is no task of its own.

| Case | Name | ⛔ open stops | 🔍 open checks |
|---|---|---|---|
| 1101 | The Frontier guard refuses a shell command only on the name frontier.md | 0 | 1 |
| 1102 | A sprint keeps plain Case ids by the origin of its page, not by a list of names | 0 | 1 |
| 1103 | The README names the approach, links the case study and credits its sources | 0 | 1 |

```mermaid
flowchart TD
    c1101["🧩 1101 — The Frontier guard refuses a shell command only on the name frontier.md"]
    c1102["🧩 1102 — A sprint keeps plain Case ids by the origin of its page, not by a list of names"]
    c1103["🧩 1103 — The README names the approach, links the case study and credits its sources"]
    c1101 --> c1102
    c1102 --> c1103
```

- 🧩 **1101 — The Frontier guard refuses a shell command only on the name frontier.md** · `vault/raw/2026-11-28/2135/cases/case-1101.md`
  - [ ] update `rule-frontier-hook` — the hook refuses a shell command only where frontier.md stands as a name of its own
  - [ ] update `estimate-frontier-hook-refuses-a-shell-command-on-the-frontier` — the Criterion replaced whole — a command is refused only where frontier.md stands as a name of its own
  - [x] `.guppi/guppi/frontierguard.py`: `names_frontier` searches the command by `re.compile(name_pattern(FRONTIER), re.IGNORECASE)`, `name_pattern` imported from `.guppi/guppi/casecheck.py`; the docstring of the module and of `names_frontier` say that the name stands as a name of its own, with no letter, digit, `_` or `-` right before or after it, so the path of a page whose slug ends in `frontier` passes, each pointer in a bracket at the end of its sentence.
  - [x] `.guppi/tests/test_frontierguard.py`: a `Bash` `cat` and a `PowerShell` `Get-Content` of `vault/wiki/estimates/estimate-hi-writes-frontier.md` exit 0 with no line on stderr and no line in the event log; one test runs `names_frontier` and `re.search(casecheck.name_pattern("frontier.md"), command, re.IGNORECASE)` over that path, the session path, `FRONTIER.MD`, `frontier.md.bak` and `-ffrontier.md` and asserts they answer alike; the docstring of the module names the change; the tests that stand pass unchanged.
  - [ ] 🔍 read `estimate-frontier-hook-refuses-a-shell-command-on-the-frontier`
- 🧩 **1102 — A sprint keeps plain Case ids by the origin of its page, not by a list of names** · `vault/raw/2026-11-28/2135/cases/case-1102.md`
  - [ ] update `rule-ratification` — a sprint keeps plain Case ids by the origin of its live page, and no list of the names of sprints stands
  - [ ] update `estimate-ratification-case-id-carries-the-sprint` — the Criterion replaced whole — a sprint keeps plain ids by the origin of its live page, not by the list PLAIN_SPRINTS; the reading of the Renders waits for the librarian's run
  - [x] `.guppi/guppi/caseid.py`: `PLAIN_SPRINTS` and `is_plain` go; a new function `keeps_plain_ids(project_dir, sprint)` returns True when the live page `vault/wiki/entities/<SPRINT_PAGE><sprint>.md` stands, its prefix `SPRINT_PAGE` imported inside the function from `.guppi/guppi/ledger.py`, the one judgment of a sprint page, and its `origin`, read by `read_page` of `.guppi/guppi/pages.py`, matches `ORIGIN_CASE` of `.guppi/guppi/lint.py`, imported inside the function, with a Case id whose `parse` has no sprint, and False otherwise; `next_id` counts the plain ids only when its sprint is None; `run` passes None to `next_id` when `keeps_plain_ids` answers True for the open sprint; the docstring of the module and of `next_id` say that a sprint keeps plain ids by the `origin` of its live page, each pointer in a bracket at the end of its sentence.
  - [x] `.guppi/tests/test_caseid.py`: `test_next_id_counts_the_sprint_or_the_plain_ids` asserts `next_id("plugin", ids) == "plugin-1"` in place of `"787"`; `test_next_of_the_sprint_plugin_stays_plain` writes `vault/wiki/entities/entity-sprint-plugin.md` with an `origin` of a plain Case id and still expects `792` and `793`; new tests assert that `keeps_plain_ids` answers False with no page, for an `origin` of a sprint id such as `#case-kir-a-1`, and for an `origin` of the form `#L<n>`, and that `guppi caseid --next` prints `plugin-1` for sprint `plugin` with no sprint page.
  - [x] `.guppi/tests/test_casecheck.py`: `test_subagent_shape_new_number_and_the_command_give_the_same_id` writes `vault/wiki/entities/entity-sprint-plugin.md` with an `origin` of a plain Case id, so that the command still prints `13`.
  - [ ] `uv run --project .guppi guppi render`: `vault/wiki/ratification.md`
  - [ ] 🔍 read `estimate-ratification-case-id-carries-the-sprint`
- 🧩 **1103 — The README names the approach, links the case study and credits its sources** · `vault/raw/2026-11-28/2135/cases/case-1103.md`
  - [x] `README.md`: the opening names the approach with two sentences on the lean, a line links `plugin/case-study.md`, and a section `## Acknowledgements` before `## License` credits superpowers and the skills of Matt Pocock.
  - [x] `plugin/case-study.md`: added to git as it stands.
  - [ ] update `entity-guppi-repository` — README.md names the approach, links plugin/case-study.md and credits superpowers and the skills of Matt Pocock
  - [ ] create `estimate-guppi-repository-readme-names-the-approach-and-its-sources` — Whether README.md calls GUPPI spec-driven with a lean to decision-driven development and explains it, links the case study and credits superpowers and the skills of Matt Pocock, as the person confirms
  - [ ] 🔍 read `estimate-guppi-repository-readme-names-the-approach-and-its-sources` — Whether README.md calls GUPPI spec-driven with a lean to decision-driven development and explains it, links the case study and credits superpowers and the skills of Matt Pocock, as the person confirms

## Case 1101 — The Frontier guard refuses a shell command only on the name frontier.md

> **context:**
> Before a `Bash` or `PowerShell` call runs, the `PreToolUse` hook `frontierguard` refuses it when its command names the session's `frontier.md`, so that the Frontier changes only by a whole-line `Edit` or a `Write` and is read only by `Read` or `Grep` (case 1069.1). The hook judges this by `names_frontier` of `.guppi/guppi/frontierguard.py`, which asks whether the text `frontier.md` stands anywhere in the lowered command. A page whose slug ends in `frontier` has a path that holds the same text, so the hook refused a Bash call of the librarian of session 2034 on `vault/wiki/estimates/estimate-hi-writes-frontier.md`, and the librarian read the page by `Grep` instead (the Flags of `vault/wiki/brief.md`). The person chose that the hook refuses a command only where `frontier.md` stands as a name of its own: no letter, digit, `_` or `-` right before or after it, in any letter case. The session path, a relative `frontier.md` after a `cd`, `FRONTIER.MD` and a commit message that names `frontier.md` stay refused; `frontier.md.bak` stays refused too, since a `.` follows the name. An option glued to the name, such as `-ffrontier.md`, now gets past the hook, a gap the round named and the person accepted.
>
> The rule is `rule-one-judgment-one-implementation`. A Grep of `\(\?<!|def names_|in command\.lower\(\)|command\.lower` over `.guppi/guppi/` printed 8 files: `lint.py`, `generate.py`, `casecheck.py`, `frontierguard.py`, `ship.py`, `pointers.py`, `materialize.py` and `bashguard.py`. Of these, `name_pattern` of `.guppi/guppi/casecheck.py` already judges whether a text names a page or a file by its name as a whole word, for the notes of names of the check of a Case file (`names_notes`), so `frontierguard.py` imports it and writes no second copy. I read `names_frontier` and `name_pattern` whole: they part on the page path, where the first answers yes and the second no, which is the question the round put to the person; the test this Case adds runs both over that input and others. `reword_pattern` of `.guppi/guppi/generate.py` answers like `name_pattern` for a name that opens with a word character, but it is the matching rule of a `reword` pair, not of a file name; `PATH_START` of `.guppi/guppi/lint.py` leaves out a `/` before the name and would let the session path pass, so neither is the judgment. `casecheck.py` does not import `frontierguard.py`, so the import makes no cycle; `frontierguard.py` already imports `prespec.py`, which imports most of the modules `casecheck.py` imports. The docstring of `name_pattern` lists no caller, so `casecheck.py` does not change. Which module holds the shared test is a choice of form.
>
> On `rule-frontier-hook`, which has `core: true`, the sentence of its Purpose on the shell call stays true but says nothing of a longer file name, so a pair adds one sentence after it, its pointer in a bracket at its end. Of the two Estimates of the page, the Criterion of `estimate-frontier-hook-refuses-a-shell-command-on-the-frontier` says that a command which names `frontier.md` is refused, which the change narrows, so this Case replaces it whole and sets its `purpose` anew; its `method` stands. The old first line of its `Then:`, which refused a command that names `frontier.md` anywhere in any letter case, is not carried on purpose: the new first line refuses only `frontier.md` as a name of its own, and a `－` line lets the longer file name pass. The other lines of the old Criterion are carried word for word. `estimate-frontier-hook-refuses-an-open-box-with-a-closer` speaks only of `Edit`, `Write` and `MultiEdit`, so it stands. A Grep of `frontierguard` over `{vault/wiki,.claude,.guppi}/**` printed 17 files: `vault/wiki/brief.md`, `.guppi/.pytest_cache/v/cache/nodeids`, `.claude/settings.json`, `vault/wiki/log.md`, `vault/wiki/entities/entity-sprint-plugin.md`, `.guppi/guppi/ratified.py`, `.guppi/guppi/prespec.py`, `vault/wiki/rules/rule-hook-registry.md`, `vault/wiki/estimates/estimate-orchestration-dispatches-case-guppi-at-a-level.md`, `vault/wiki/estimates/estimate-frontier-hook-refuses-an-open-box-with-a-closer.md`, `vault/wiki/rules/rule-frontier-hook.md`, `vault/wiki/estimates/estimate-frontier-hook-refuses-a-shell-command-on-the-frontier.md`, `.guppi/tests/test_frontierguard.py`, `.guppi/guppi/frontierguard.py`, `vault/wiki/estimates/estimate-sprint-close-settles-unread-estimates.md`, `.guppi/guppi/cli.py` and `vault/wiki/insights/insight-ship-live-code-writes-a-case-number-outside-a-bracket.md`. The registration in `.claude/settings.json` and in the Render of `rule-hook-registry`, the list of `cli.py`, the docstrings of `prespec.py` and `ratified.py` on the judgments of an edit, the Result lines of the two other Estimates, the insight and the History of the sprint page do not speak of how a command is judged, so they stand; the brief, the log and the test cache are not read. The other hooks on `PreToolUse` of `Bash` and `PowerShell`, `rule-bash-guard` and `rule-powershell-guard`, judge a heredoc and a here-string, and this Case does not touch them. Of the files the check of this Case file listed as naming what it changes, `vault/wiki/orchestration.md` and `rule-orchestration` name `rule-frontier-hook` only for the refusal of an edit that leaves the box and the closer apart, and `rule-plan-mode` only in its `children` and History, so they stand. `insight-orchestration-frontier-closer-leaves-the-box-open` speaks of the box and the closer of an edit, and `insight-ship-live-code-writes-a-case-number-outside-a-bracket` of a case number outside a bracket in live code, which the task on `frontierguard.py` keeps in a bracket, so both stand. The other listed files name `.claude/settings.json`, which this Case does not change, and their purpose lines and paths speak of other things. A Grep of `rule-frontier-hook|estimate-frontier-hook` over `.guppi/tests/` printed only `.guppi/tests/test_frontierguard.py`, where the name stands in its docstring and no test reads the page live.

> **problem:**
> The hook `frontierguard` takes the path of a page whose slug ends in `frontier` for the session's `frontier.md`, and refuses a shell command that only reads that page.

> **recommend:**
> - **How the hook tells that a shell command names the Frontier**
>   - Recommended: (a) the file name as a whole word: no letter, digit, `_` or `-` right before or after `frontier.md`, in any letter case, by `name_pattern` of `.guppi/guppi/casecheck.py`.
>   - Answer: agreed, (a).

> **given:**
> `rule-frontier-hook`: the rule of the hook, whose Purpose names the shell call it refuses.
> **＋** `estimate-frontier-hook-refuses-a-shell-command-on-the-frontier`: its Criterion is replaced whole.
> **＋** `.guppi/guppi/frontierguard.py`: the hook, whose `names_frontier` judges a command.
> **＋** `.guppi/guppi/casecheck.py`: its `name_pattern`, the one judgment of a name as a whole word, imported and not changed.
> **＋** `.guppi/tests/test_frontierguard.py`: the tests of the hook.
> **＋** `rule-one-judgment-one-implementation`: one judgment lives in one module that both sides import.
> **＋** `vault/wiki/estimates/estimate-hi-writes-frontier.md`: the path of a page whose slug ends in `frontier`, the input the hook now lets pass.
> **＋** `.guppi/guppi/prespec.py`: the check of the Frontier, which still reports a line that a script leaves wrong; not changed.

> **when:**
> The agent calls `Bash` or `PowerShell`, and the `PreToolUse` hook `uv run --project .guppi guppi frontierguard` of `.guppi/guppi/frontierguard.py` reads `tool_input.command` of the payload.
> **＋** Or `.guppi/tests/test_frontierguard.py` runs the hook over a made-up payload of `Bash` or `PowerShell`.

> **then:**
> When the command names `frontier.md` as a name of its own, in any letter case, with no letter, digit, `_` or `-` right before or after it, the hook exits 2, and the call does not run.
> **＋** The hook judges that name by `name_pattern` of `.guppi/guppi/casecheck.py`, the one function by which the check of a Case file judges that a text names a page or a file.
> **＋** The reason on stderr says that `frontier.md` changes only by an `Edit` of the whole line or by a `Write`, and is read by `Read` or `Grep`, never through a shell command.
> **＋** The same reason says that a commit message names the Frontier in words, since a `git commit` whose message names `frontier.md` is refused too.
> **＋** Before the refusal one line goes to the day's event log, since a blocked call has no `PostToolUse`.
> **－** A command that names a longer file name that ends in `frontier.md`, such as the path `vault/wiki/estimates/estimate-hi-writes-frontier.md` of a page whose slug ends in `frontier`, exits 0 and writes no line to the event log.
> **－** A command that does not name `frontier.md` exits 0, and a payload the hook cannot read exits 0 with one line on stderr; the hook never raises.
> **－** A script that a command runs by its path and that writes `frontier.md` is not seen; the check of the Frontier in `.guppi/guppi/prespec.py` still reports a line it leaves wrong.

```then
update:
- slug: rule-frontier-hook
  replace:
  - old: got past the check of an edit (as set in case 1069.1).
    new: got past the check of an edit (as set in case 1069.1). The command names the file only where `frontier.md` stands as a name of its own, in any letter case, with no letter, digit, `_` or `-` right before or after it, so the path of a page whose slug ends in `frontier` passes (as set in case 1101).
  change: the hook refuses a shell command only where frontier.md stands as a name of its own
- slug: estimate-frontier-hook-refuses-a-shell-command-on-the-frontier
  set:
    status: pending
    purpose: Whether a Bash or PowerShell call whose command names the file frontier.md as a name of its own is refused before it runs, with a reason that says how the file is changed and read, and every other shell call passes, the path of a page whose slug ends in frontier included
  change: the Criterion replaced whole — a command is refused only where frontier.md stands as a name of its own
```

```tasks
- [ ] update `rule-frontier-hook`
- [ ] update `estimate-frontier-hook-refuses-a-shell-command-on-the-frontier`
- [x] `.guppi/guppi/frontierguard.py`: `names_frontier` searches the command by `re.compile(name_pattern(FRONTIER), re.IGNORECASE)`, `name_pattern` imported from `.guppi/guppi/casecheck.py`; the docstring of the module and of `names_frontier` say that the name stands as a name of its own, with no letter, digit, `_` or `-` right before or after it, so the path of a page whose slug ends in `frontier` passes, each pointer in a bracket at the end of its sentence.
- [x] `.guppi/tests/test_frontierguard.py`: a `Bash` `cat` and a `PowerShell` `Get-Content` of `vault/wiki/estimates/estimate-hi-writes-frontier.md` exit 0 with no line on stderr and no line in the event log; one test runs `names_frontier` and `re.search(casecheck.name_pattern("frontier.md"), command, re.IGNORECASE)` over that path, the session path, `FRONTIER.MD`, `frontier.md.bak` and `-ffrontier.md` and asserts they answer alike; the docstring of the module names the change; the tests that stand pass unchanged.
- [ ] read `estimate-frontier-hook-refuses-a-shell-command-on-the-frontier`
```

## Case 1102 — A sprint keeps plain Case ids by the origin of its page, not by a list of names

> **context:**
> A Case id of a sprint opened after sprint ids came in is the sprint id, a hyphen and a number, such as `kir-plugin-12`; the Cases of the sprints opened before then keep plain numbers, such as `1102`, to their close (case 788.2). `.guppi/guppi/caseid.py` knows those sprints by the fixed list `PLAIN_SPRINTS = ("migration", "plugin")`, which `is_plain` reads and `next_id` calls, so the clean version that ships to other projects holds the names of the sprints of GUPPI. Case 907 put off the removal of the list until sprint `plugin` closes, as a `defer` on `rule-ratification`; it asked also for a new Criterion sentence of `estimate-ratification-case-id-carries-the-sprint`, a new test in `.guppi/tests/test_caseid.py` and a new sentence of the Render. Sprint `plugin` is still open, with its `/merge-main` and `/sprint-close` sessions to come, and with the list removed now `next_id("plugin", ...)` would print `plugin-1` for their Cases. The person chose to replace the list now by a reading of the sprint page: a sprint keeps plain ids when the `origin` of its live page `vault/wiki/entities/entity-sprint-<id>.md` names a Case with a plain id. `entity-sprint-plugin` has `origin: raw/2026-10-10/1713/ledger.md#case-756.1`, so the Cases of `plugin` stay plain to its close. A sprint that `/sprint-open` opens has its opening Case `<id>-1`, so its page names a sprint id. So the end that Case 907 named comes without a wait: once `plugin` closes and its page goes to the archive, only an id that already has no sprint part stays plain. This Case carries `{supersedes:case 907}` and names `rule-ratification`, so the defer is retired.
>
> I read `.guppi/guppi/caseid.py` whole. `next_id` judges plain by `is_plain`, which is true for no sprint or a sprint of the list, and `run` gives it `open_sprint`, the sprint of the session's ledger, else the first heading of `vault/wiki/sprint.md` (`opened_sprint` and `sprint_id` of `.guppi/guppi/materialize.py`, read whole). `new_number` of `.guppi/guppi/casecheck.py`, the other caller, passes the sprint of the Case built again, which is None for a plain id, so it needs no change. The new judgment goes into `caseid.py` as one function, `keeps_plain_ids`, and `next_id` takes a plain id only for no sprint; `run` passes None for a sprint that keeps plain ids. Which function holds the judgment is a choice of form. The rule is `rule-one-judgment-one-implementation`: the Case id in an `origin` is already judged by `ORIGIN_CASE` of `.guppi/guppi/lint.py`, the pattern `check_origin` uses (read whole), and the Case id itself by `parse` of `caseid.py`, so the new function imports `ORIGIN_CASE` inside its body and calls `parse`. The prefix of a sprint page is already defined once, `SPRINT_PAGE` of `.guppi/guppi/ledger.py`, beside `is_sprint_page`, which its docstring calls the one judgment of a sprint page (case 772.4), so the new function imports `SPRINT_PAGE` too and writes no prefix of its own (a finding of `/pre-spec`). `lint.py` imports `ID` of `caseid.py` at the top, so a top-level import would make a cycle; `caseid.py` already imports `casecheck` and `materialize` inside its functions for the same reason. The page is read by `read_page` of `.guppi/guppi/pages.py`, read whole with `strip_refs`, which leaves `origin` as it is. The reader looks only at the live page: in the session that opens a sprint, the page does not stand until the librarian's run, and the sprint ids hold; a closed sprint needs no plain id. A Grep of `PLAIN_SPRINTS|is_plain` over `{vault/wiki,.claude,.guppi/guppi,.guppi/tests}/**` printed `.guppi/guppi/caseid.py`, `vault/wiki/estimates/estimate-clean-branch-ships-neutral-texts.md`, `vault/wiki/estimates/estimate-ratification-case-id-carries-the-sprint.md`, `vault/wiki/log.md`, `vault/wiki/ratification.md` and `vault/wiki/rules/rule-ratification.md`. The log and the History lines are not read. `vault/wiki/ratification.md` changes by the render. In `estimate-clean-branch-ships-neutral-texts` the name stands only in its `## Result`, the record of a past reading, and its Criterion speaks of sentences that hold only in the repository of GUPPI, which this Case removes and adds none of, so it stands.
>
> A Grep of `next_id|is_plain|open_sprint` over `.guppi/guppi/` and `.guppi/tests/` printed `.guppi/guppi/caseid.py`, `.guppi/guppi/casecheck.py`, `.guppi/tests/test_caseid.py` and `.guppi/tests/test_casecheck.py`. A Grep of `## plugin|"plugin"\)|caseid\.run` over `.guppi/tests/` printed `.guppi/tests/test_backlog.py`, `.guppi/tests/test_casecheck.py`, `.guppi/tests/test_caseid.py` and `.guppi/tests/test_ship.py`. In `test_caseid.py`, `test_next_id_counts_the_sprint_or_the_plain_ids` asserts `next_id("plugin", ids) == "787"` and `test_next_of_the_sprint_plugin_stays_plain` expects plain ids from a `sprint.md` alone, and in `test_casecheck.py`, `test_subagent_shape_new_number_and_the_command_give_the_same_id` expects `13` from `guppi caseid --next` with `## plugin` in `sprint.md`; each makes no sprint page, so each would fail on the new code, and the tasks on the two test files change them. In `test_backlog.py` and `test_ship.py` the hits are a mark of a close and a folder name, and do not run `caseid`. No test of `.guppi/tests/` reads the live `ratification.md` or `rule-ratification`: a Grep of `ratification\.md|rule-ratification|caseid` over `.guppi/tests/` printed `test_ship.py`, `test_ledger.py`, `test_casecheck.py` and `test_caseid.py`; the first two write the file into a temporary folder or quote its name in a message, and the last two import `caseid` and run it over temporary folders. The tests last ran at the librarian's run of session 2034 with `uv run --project .guppi guppi test`: exit 0, 2098 passed, 6 skipped, 2 deselected (the Readings at the close of `vault/wiki/brief.md`).
>
> `rule-ratification` has `core: true`, so the new sentence of its Render keeps its pointer in a bracket at its end; it states a condition that holds in any project. The Criterion of `estimate-ratification-case-id-carries-the-sprint` names the list in three lines of its `Then:`, so this Case replaces it whole: those three lines are not carried on purpose, since the new first line and the new third line of `Then:` state the sprint form and the plain form without the list, and the other lines are carried word for word. Its `purpose` does not name the list and stands. Its `method` read the Renders by hand with no moment named, but the render line of this Case is run by the librarian, so at the Retro of this session `vault/wiki/ratification.md` still names the list. Its `method` therefore keeps the tests and reads the Renders by hand after the librarian's run of the session that replaces this Criterion, a moment that comes again in any project (a finding of `/pre-spec`). `estimate-ratification-ledger-line-form` checks the written form of a ledger line and `estimate-ratification-loaded` checks that the Render is loaded, so both stand. The ledger of the session holds no `error` lesson, so no line carries `{addresses:...}`. Case 1101 of this session changes `rule-frontier-hook` and `.guppi/guppi/frontierguard.py`, and no text this Case changes. Of the files the check of this Case file listed as naming what it changes, `.guppi/guppi/box.py` imports `ID`, `parse` and `top` and `.guppi/guppi/gate.py` imports `sort_key` of `caseid.py`, which this Case does not change, so both stand; `estimate-case-check-sends-back-a-case-number-held-by-another-agent` and `estimate-spec-box-refuses-a-stale-spec` speak of a plain id and an id of a sprint, both forms that stand, so they stand too. The other listed pages and files name `guppi caseid`, `caseid.py` or `test_casecheck.py` for the session option, the store, the plan file, the window of the ledger or the checks of a Case file, and their purpose lines speak of other things. Of the files listed as naming `rule-ratification` or `ratification.md`, `vault/wiki/backlog.md` holds the line of this item, which `guppi backlog` writes from `deferred_by`, which the retired defer clears. `.guppi/guppi/prespec.py` names the file in a comment on the form of a decision line. `.guppi/tests/test_ledger.py` and `.guppi/tests/test_ship.py` are read above. The other pages, the glossary and the agent and skill files name the rule or its file for the one rule, the ledger form, atomicity, the render or the loading at `/hi`. The sentence on Case ids is in none of them, so they stand. The check also listed `vault/raw/2026-11-28/2135/cases/case-1103.md`, which names `caseid.py`. I read Case 1103 whole after its build ended. It changes `README.md`, `plugin/case-study.md` and `entity-guppi-repository`, and no text this Case changes. It names `caseid.py` only in a search over `.guppi/guppi/` for the word `plugin`, where it says the hits are the sprint `plugin`. That search finds the folders that could take a new file under `plugin/`, and this Case adds no walk of a folder to `caseid.py`, so the claim of Case 1103 stands.

> **problem:**
> The code that ships to other projects knows the sprints of GUPPI that keep plain Case ids by a fixed list of their names.

> **recommend:**
> - **When the fixed list of sprints goes**
>   - Recommended: (b) replace the list now with a reading of the sprint page: a sprint keeps plain numbers when the Case that created its page had a plain id, by the field `origin` of the page.
>   - Answer: agreed, (b).

> **given:**
> `rule-ratification`: the rule whose Render states the two forms of a Case id.
> **＋** `estimate-ratification-case-id-carries-the-sprint`: its Criterion is replaced whole.
> **＋** `.guppi/guppi/caseid.py`: the one grammar of a Case id and the count of the next id.
> **＋** `.guppi/guppi/lint.py`: its `ORIGIN_CASE`, the one pattern of the Case id in an `origin`, imported and not changed.
> **＋** `.guppi/guppi/casecheck.py`, `.guppi/guppi/ratified.py`, `.guppi/guppi/gate.py` and `.guppi/guppi/materialize.py`: the other readers of a Case id, not changed.
> **＋** `vault/wiki/entities/entity-sprint-<id>.md`: the live page of a sprint, whose `origin` names the Case that created it.
> **＋** `.guppi/tests/test_caseid.py` and `.guppi/tests/test_casecheck.py`: the tests of the id and of the count of a Case built again.
> **＋** `rule-orchestration`: its Render `vault/wiki/orchestration.md` sets when the main agent runs the command; not changed.
> **＋** `raw/<date>/<hi HHMM>/ledger.md` and `vault/wiki/sprint.md`: where the command takes the open sprint; not changed.
> **＋** `/sprint-open`: the skill that sets the id of the opening Case of a sprint; not changed.

> **when:**
> `.guppi/guppi/casecheck.py`, `.guppi/guppi/ratified.py`, `.guppi/guppi/lint.py`, `.guppi/guppi/gate.py` or `.guppi/guppi/materialize.py` reads a Case id in a ledger line, a heading of a Case file, a file name `case-<id>.md` or an `origin`.
> **＋** The main agent, with `vault/wiki/orchestration.md` rendered from `rule-orchestration`, runs `uv run --project .guppi guppi caseid --next --session <stamp>`, `<stamp>` the stamp of the `hi:` line of its session, before it dispatches a new top-level Case.
> **＋** Or `uv run --project .guppi guppi caseid --next` runs without `--session`, or with a stamp whose session has no plan file.

> **then:**
> A Case id of a sprint that keeps no plain ids is the sprint id, a hyphen and the number of the Case in that sprint, from 1, with a dot for each sub-case level, such as `kir-plugin-12.1`, and its Case file is `case-<id>.md` of its top-level Case (sprint ids came in with case 788.2).
> **＋** The readers read a Case id through `.guppi/guppi/caseid.py`, which takes both forms and reads the sprint id as the text before the last hyphen ahead of the number.
> **＋** A sprint whose live page `vault/wiki/entities/entity-sprint-<id>.md` has an `origin` that names a Case with no sprint part keeps plain ids to its close; `.guppi/guppi/caseid.py` reads that `origin` by `ORIGIN_CASE` of `.guppi/guppi/lint.py` and its Case id by `parse`, and holds no list of the names of sprints (as set in case 1102).
> **＋** The main agent creates the plan file of its session with its title line before its first run of the command.
> **＋** `uv run --project .guppi guppi caseid --next --session <stamp>` takes the open sprint from the `create` decision line of a sprint page in `raw/<date>/<hi HHMM>/ledger.md` of the session of that stamp, else from the first heading of `vault/wiki/sprint.md`, and prints the next id of that sprint.
> **＋** It holds the id it prints in `<plan>.checked.json` of the plan file of that session, under that id, with no `agent_id` and no text, so that the next run prints the id after it.
> **＋** The main agent dispatches each new top-level Case with the id that the command printed, but the opening Case of a sprint, whose id `/sprint-open` sets.
> **－** A sprint with no live page, or whose page has an `origin` that names a Case with a sprint part or names no Case, keeps no plain ids.
> **－** The main agent runs the command only to get the id of a new top-level Case, once for each Case, and never to check an id or what the store holds, since each run holds a new id.
> **－** Without `--session` the command prints no id: it prints its usage error and exits 2.
> **－** With a stamp whose session has no plan file, the command prints no id, holds nothing, prints one line on stderr and exits 1.
> **－** An id with no sprint part, such as `785.1`, stays as it is, and no page, file or citation is renamed.

```then
update:
- slug: rule-ratification
  replace:
  - old: An N with no sprint part, such as `case 785.1`, is the form of the Cases of the sprints that `PLAIN_SPRINTS` of `.guppi/guppi/caseid.py` lists, which keep that form to their close (in the repository of GUPPI the sprints `migration` and `plugin` and the Cases from before sprint ids, as set in case 788.2).
    new: An N with no sprint part, such as `case 785.1`, is the form of the Cases from before sprint ids and of the Cases of a sprint whose live page `entity-sprint-<id>` has an `origin` that names a Case with such an id, which keep that form to their close (as set in cases 788.2 and 1102).
  change: a sprint keeps plain Case ids by the origin of its live page, and no list of the names of sprints stands
- slug: estimate-ratification-case-id-carries-the-sprint
  set:
    status: pending
    method: 'uv run --project .guppi pytest .guppi/tests/test_caseid.py; by hand, after the librarian''s run of the session that replaces this Criterion: the Render of rule-orchestration in vault/wiki/orchestration.md and the Render of rule-ratification in vault/wiki/ratification.md read against the Criterion'
  change: the Criterion replaced whole — a sprint keeps plain ids by the origin of its live page, not by the list PLAIN_SPRINTS; the reading of the Renders waits for the librarian's run
```

```tasks
- [ ] update `rule-ratification`
- [ ] update `estimate-ratification-case-id-carries-the-sprint`
- [x] `.guppi/guppi/caseid.py`: `PLAIN_SPRINTS` and `is_plain` go; a new function `keeps_plain_ids(project_dir, sprint)` returns True when the live page `vault/wiki/entities/<SPRINT_PAGE><sprint>.md` stands, its prefix `SPRINT_PAGE` imported inside the function from `.guppi/guppi/ledger.py`, the one judgment of a sprint page, and its `origin`, read by `read_page` of `.guppi/guppi/pages.py`, matches `ORIGIN_CASE` of `.guppi/guppi/lint.py`, imported inside the function, with a Case id whose `parse` has no sprint, and False otherwise; `next_id` counts the plain ids only when its sprint is None; `run` passes None to `next_id` when `keeps_plain_ids` answers True for the open sprint; the docstring of the module and of `next_id` say that a sprint keeps plain ids by the `origin` of its live page, each pointer in a bracket at the end of its sentence.
- [x] `.guppi/tests/test_caseid.py`: `test_next_id_counts_the_sprint_or_the_plain_ids` asserts `next_id("plugin", ids) == "plugin-1"` in place of `"787"`; `test_next_of_the_sprint_plugin_stays_plain` writes `vault/wiki/entities/entity-sprint-plugin.md` with an `origin` of a plain Case id and still expects `792` and `793`; new tests assert that `keeps_plain_ids` answers False with no page, for an `origin` of a sprint id such as `#case-kir-a-1`, and for an `origin` of the form `#L<n>`, and that `guppi caseid --next` prints `plugin-1` for sprint `plugin` with no sprint page.
- [x] `.guppi/tests/test_casecheck.py`: `test_subagent_shape_new_number_and_the_command_give_the_same_id` writes `vault/wiki/entities/entity-sprint-plugin.md` with an `origin` of a plain Case id, so that the command still prints `13`.
- [ ] `uv run --project .guppi guppi render`: `vault/wiki/ratification.md`
- [ ] read `estimate-ratification-case-id-carries-the-sprint`
```

## Case 1103 — The README names the approach, links the case study and credits its sources

> **context:**
> The opening of `README.md` calls GUPPI a harness for Claude Code governed by ratified decisions, with an Obsidian vault as its memory. It does not name the approach, spec-driven development that leans toward decision-driven development, and it does not link `plugin/case-study.md`, the case study the person added, which git status shows as untracked. The README also does not name the projects GUPPI draws on. The person chose two plain sentences that explain the lean and no figures, since the counts stand in the case study with their date and a copy in the README would go stale. The person also asked to credit `superpowers` and the skills of Matt Pocock, `grill-me` and `wait-what` among them. A WebFetch of `https://github.com/obra/superpowers` says it is an agentic skills framework and development method by Jesse Vincent and Prime Radiant, under the MIT license. A WebFetch of `https://github.com/mattpocock/skills` says it is the agent skills repository of Matt Pocock, and its Productivity list holds `grill-me` and `wait-what`. `rule-skill-wait-what` already says that `wait-what` comes from github.com/mattpocock/skills. Choices of form: the link stands on its own line under the opening paragraph, and the credits stand in a section `## Acknowledgements` before `## License`. The page is `entity-guppi-repository`, whose `code_ref` lists `README.md`; its `code_ref` gains `plugin/case-study.md`, so that a page names the new file. The check is a new Estimate on that page, read by the person's answer after the handoff, the same form that cases 1074 and 1076 used. `estimate-sprint-plugin-readme-describes-the-project` has passed, and its Criterion still holds, since no section it names is removed. So it is not touched. The other Estimates of `entity-guppi-repository` that read the README promise sections that this Case keeps. `guppi ship` does not write `README.md` or `plugin/case-study.md` into the clean copy. `ROOT_FILES` of `.guppi/guppi/ship.py` lists only `CLAUDE.md`, `.gitattributes` and `LICENSE`. Of `plugin/`, ship takes only `plugin/plugin.json` and `plugin/marketplace.json` by `PLUGIN_FILES`, which it writes into `.claude-plugin/`, and each file under `plugin/skills/` by `PLUGIN_SKILLS`, which it writes under `skills/`. Its docstring says that no file of `plugin/` is written at its own path, and `.guppi/tests/test_ship.py` asserts that the copy holds no `plugin` folder. So the case study adds no case reference to `prod`, and the relative link works on the branches of the repository on GitHub. A Grep of `.guppi/tests/` for `README|case-study` printed only `test_generate.py` and `test_ship.py`, and each hit there is a `README.md` under a temporary or test folder, so no test reads the root `README.md` live. The ledger of the session holds no `error` lesson. The check named files that name `entity-guppi-repository`, `README.md` or `LICENSE`. I read the two README Estimates of `entity-guppi-repository`, and the sections they promise stand. Each other file stands for a reason of its own. `entity-guppi` and `rule-github-repository` only name the page. The Estimates on the license, the remote, the development project, the merge tasks, the size of the picture of the first sketch, the shipped license, the setup, the install and the list members check other things, and so does `rule-plugin-install`. `sprint.md` lists the passed README Estimate, which stays passed. Each hit in `test_generate.py` and `test_ship.py` is a README of a test folder. The searches for the folders of the new file come next. A Grep of `.guppi/guppi/` for `plugin/|\bplugin\b` printed 4 files: `casecheck.py`, `caseid.py`, `lint.py` and `ship.py`. In `ship.py` the hits are the lists above, and in `caseid.py` the hits are the sprint `plugin`. A Grep of `.claude/` for the same pattern printed 1 file, `.claude/skills/sprint-open/SKILL.md`. A Grep of `vault/wiki/rules/` printed 18 files. None of these takes every file of `plugin/`. A Grep of `.guppi/guppi/` for `os\.walk\(|rglob\(|iterdir\(` printed 15 files. A Grep of `.guppi/tests/` for `os\.walk|rglob|\.glob\(|iterdir` printed 16 files. The walks I read in `.guppi/guppi/` take the folders under `vault/`, the folders of `NAMED_IN` of `casecheck.py`, which are `vault/wiki`, `.claude`, `.guppi/guppi` and `.guppi/tests`, and the trees of `ship.py`. None of them walks `plugin/` whole. The root `.gitignore` holds no line that matches `plugin/case-study.md`, so git tracks the file once it is added, and the new file does not make the `.gitignore` wrong. `plugin/` holds no `.gitignore`. One reader takes every file of the repository: `changed_files` of `.guppi/guppi/shellwrite.py` runs `git ls-files -m -o --exclude-standard` at the root after each `Bash` and `PowerShell` call. So it takes `plugin/case-study.md` while the file is untracked or changed. The file is a Markdown text like the other texts that reader takes, so the new file does not make that reader wrong.

> **problem:**
> A reader of the README does not learn which approach GUPPI follows or which projects it draws on, and cannot find the case study that shows one decision end to end.

> **recommend:**
> - **What else the README says besides the two changes you asked for**
>   - Recommended: (b) the two changes and two plain sentences on what the lean to decision-driven development means, with no figures.
>   - Answer: agreed, (b); the person also asks to credit the repositories that influenced GUPPI: superpowers, and Matt Pocock's skills, grill-me, used in every Case, and wait-what in particular.

> **given:**
> `README.md`: the front page of the repository on GitHub.
> **＋** `plugin/case-study.md`: the case study that the README links.
> **＋** `entity-guppi-repository`: the page whose `code_ref` lists the files of the repository on GitHub.
> **＋** `estimate-guppi-repository-readme-names-the-approach-and-its-sources`: the new check of the README.

> **when:**
> The person reads `README.md` at the root of the branch of the session whose Work Mode wrote its new text.

> **then:**
> The opening of `README.md` calls GUPPI a harness for spec-driven development that leans toward decision-driven development.
> **＋** Two plain sentences after that phrase say that the plan the agent carries out is built from decisions the person ratifies one at a time, and that each decision keeps its options, the person's answer and its check.
> **＋** A line under the opening paragraph links `plugin/case-study.md` by a relative link.
> **＋** A section `## Acknowledgements` before `## License` links the repository superpowers of Jesse Vincent and the repository of the skills of Matt Pocock on GitHub as projects GUPPI draws on, and names `grill-me` and `wait-what` as skills taken from the second.
> **＋** The person says that the new text describes GUPPI as intended.
> **－** No section that `README.md` holds today is removed.
> **－** `README.md` holds no count from `plugin/case-study.md`.

```then
create:
- slug: estimate-guppi-repository-readme-names-the-approach-and-its-sources
  ref: entity-guppi-repository
  kind: QA
  purpose: Whether README.md calls GUPPI spec-driven with a lean to decision-driven development and explains it, links the case study and credits superpowers and the skills of Matt Pocock, as the person confirms
  method: 'by hand, after the handoff of the session whose Work Mode writes the new text of README.md: the person''s answer on README.md, read at the root of the branch of that session at a /hi after that handoff; the estimate line keeps the person''s answer'
  tags:
  - readme
  - github
update:
- slug: entity-guppi-repository
  set:
    code_ref:
    - README.md
    - LICENSE
    - plugin/assets/GUPPI.png
    - plugin/case-study.md
  change: README.md names the approach, links plugin/case-study.md and credits superpowers and the skills of Matt Pocock
```

```tasks
- [x] `README.md`: the opening names the approach with two sentences on the lean, a line links `plugin/case-study.md`, and a section `## Acknowledgements` before `## License` credits superpowers and the skills of Matt Pocock.
- [x] `plugin/case-study.md`: added to git as it stands.
- [ ] update `entity-guppi-repository`
- [ ] create `estimate-guppi-repository-readme-names-the-approach-and-its-sources`
- [ ] read `estimate-guppi-repository-readme-names-the-approach-and-its-sources`
```

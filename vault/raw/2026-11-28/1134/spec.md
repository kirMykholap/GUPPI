<!-- approved 16:52:47 · session e5fedce2 -->

# Session 1134 — the map of the plan file and the Cases before the close of plugin

**Map of the Cases** — cut from the Cases below, which follow whole; each box copies the box of its task line below and is no task of its own.

| Case | Name | ⛔ open stops | 🔍 open checks |
|---|---|---|---|
| 1092 | The maps of the plan file and of spec.md hold no marker lines | 0 | 1 |
| 1093 | The main agent knows the working note of case-guppi | 0 | 1 |
| 1094 | The checks of a push run the tests on Linux too | 0 | 2 |
| 1095 | Six Estimates of the sprint page are read at the Retro of this session | 0 | 6 |

```mermaid
flowchart TD
    c1092["🧩 1092 — The maps of the plan file and of spec.md hold no marker lines"]
    c1093["🧩 1093 — The main agent knows the working note of case-guppi"]
    c1094["🧩 1094 — The checks of a push run the tests on Linux too"]
    c1094_1["🧩 1094.1 — The job test-linux runs the tests on Linux"]
    c1094_2["🧩 1094.2 — The tested copy of prod no longer binds checks.yml"]
    c1095["🧩 1095 — Six Estimates of the sprint page are read at the Retro of this session"]
    c1095_1["🧩 1095.1 — The root cause of the lesson holds no bare link, read now"]
    c1095_2["🧩 1095.2 — The graph of the links is gone, read now"]
    c1095_3["🧩 1095.3 — The skills name the main branch by its setting, read now"]
    c1095_4["🧩 1095.4 — The texts of the vault writers name the main branch, read now"]
    c1095_5["🧩 1095.5 — Done counts a one-off reading, read now"]
    c1095_6["🧩 1095.6 — A passed one-off Estimate is not read again, read now"]
    c1092 --> c1093
    c1093 --> c1094
    c1094 --> c1095
    c1094 --> c1094_1
    c1094 --> c1094_2
    c1095 --> c1095_1
    c1095 --> c1095_2
    c1095 --> c1095_3
    c1095 --> c1095_4
    c1095 --> c1095_5
    c1095 --> c1095_6
```

- 🧩 **1092 — The maps of the plan file and of spec.md hold no marker lines** · `vault/raw/2026-11-28/1134/cases/case-1092.md`
  - [ ] update `rule-spec-write` — a map holds no marker line: it opens with its first line and ends before the first heading below it
  - [ ] create `estimate-spec-write-map-has-no-marker-lines` — Whether the maps of the plan file and of spec.md hold no line that only marks where they start or end, are found by their first line by one function one document at a time, each in a spec.md of several approved documents, and end before a heading, a --- separator or an approval stamp, and whether a map of the old form between two HTML comment lines is still found and rebuilt in the new form
  - [x] `.guppi/guppi/ratified.py`: `case_map` writes no `MAP_OPEN` and no `MAP_CLOSE` line, so a map opens with its head line; one function finds where each map stands, one document at a time, a document being the text from one line that opens with `APPROVED` to the next, or the whole text where no such line stands: in each document, by a head line that starts with the bold words Map of the Cases and stands before any Case heading of that document, or by an old `MAP_OPEN` line, and ends it at an old `MAP_CLOSE` line or just before the first line that `materialize.HEADING` matches, that is a `---` separator line or that opens with `APPROVED`, or at the end of the document; `without_map`, `without_maps`, `plan_cases`, `with_map` and `rebuild_spec_maps` use it, and the docstring of the module says it, its pointer to this Case in a bracket of its own.
  - [x] `.guppi/tests/test_ratified.py`: `map_lines` takes a map by the function of `ratified.py` that finds it; the tests of the map assert the head line in place of `MAP_OPEN` and `MAP_CLOSE`; new tests with `map` in their names assert that no line of a map opens with `<!--`, that a plan file and a `spec.md` with a map of the old form, with and without its closing line, get one map of the new form, that a `spec.md` of two approved documents with maps of the new form has the map of each one found, cut out by `without_maps` and rebuilt, that a map with no heading below it ends before the `---` separator line and the stamp of the next document, and that a line of the head words below a Case heading opens no map.
  - [x] `.guppi/tests/test_spec.py`: the tests of an approval with a Cases file assert that `spec.md` holds the head line `MAP_HEAD` before the first Case and no line `<!-- map:` or `<!-- /map -->`; `MAP_PLAN` stays in the old form, and new tests with `map` in their names run the approval on a plan of the new form twice and find one copy of it, run a second approval of the same session into a `spec.md` that already holds a document with a map of the new form and find it appended under `---` and its stamp, and append a plan with no Cases file before a later approval and find its map kept whole.
  - [x] `uv run --project .guppi pytest .guppi/tests/test_ratified.py .guppi/tests/test_spec.py .guppi/tests/test_generate.py .guppi/tests/test_render.py .guppi/tests/test_sprint_close.py -k map`, before the commit
  - [ ] 🔍 read `estimate-spec-write-map-has-no-marker-lines` — Whether the maps of the plan file and of spec.md hold no line that only marks where they start or end, are found by their first line by one function one document at a time, each in a spec.md of several approved documents, and end before a heading, a --- separator or an approval stamp, and whether a map of the old form between two HTML comment lines is still found and rebuilt in the new form
- 🧩 **1093 — The main agent knows the working note of case-guppi** · `vault/raw/2026-11-28/1134/cases/case-1093.md`
  - [ ] update `rule-orchestration` — the main agent knows the working note of case-guppi, which goes to the archive with its session folder
  - [ ] create `estimate-orchestration-names-the-working-note-of-case-guppi` — Whether the main agent knows from orchestration.md that case-guppi keeps a working note beside each Case, also with no Case, takes it for no stray file that goes to the archive with its session folder, and asks nobody where it goes
  - [ ] `uv run --project .guppi guppi render`: `vault/wiki/orchestration.md`
  - [ ] 🔍 read `estimate-orchestration-names-the-working-note-of-case-guppi` — Whether the main agent knows from orchestration.md that case-guppi keeps a working note beside each Case, also with no Case, takes it for no stray file that goes to the archive with its session folder, and asks nobody where it goes
- 🧩 **1094 — The checks of a push run the tests on Linux too** · `vault/raw/2026-11-28/1134/cases/case-1094.md`
- 🧩 **1094.1 — The job test-linux runs the tests on Linux** · `vault/raw/2026-11-28/1134/cases/case-1094.md`
  - [x] `.github/workflows/checks.yml`: add the job `test-linux` after the job `test`, with `runs-on: ubuntu-latest` and the same three steps as `test` (`actions/checkout@v4`, `astral-sh/setup-uv@v5`, `uv run --project .guppi guppi test`), and replace its comment sentence `The runner is Windows, where the suite is known to run.` with one that says the jobs `style`, `test` and `lint` run on Windows, where the suite is known to run, and the job `test-linux` runs the tests on Linux too, so that a failure that shows only there appears on each push and each pull request, its pointer to case 1094 in a bracket at the end of the sentence, with no name of a page, no `Makefile` and no `[[`.
  - [ ] update `rule-github-repository` — the job test-linux of checks.yml runs guppi test on ubuntu-latest and blocks no merge
  - [ ] create `estimate-github-repository-checks-run-the-tests-on-linux` — Whether checks.yml runs guppi test on ubuntu-latest in the job test-linux on each push and pull request, beside its Windows jobs, with no Linux run of style or lint, and whether the ruleset on main leaves that job out of its required checks
  - [ ] 🔍 read `estimate-github-repository-checks-run-the-tests-on-linux` — Whether checks.yml runs guppi test on ubuntu-latest in the job test-linux on each push and pull request, beside its Windows jobs, with no Linux run of style or lint, and whether the ruleset on main leaves that job out of its required checks
- 🧩 **1094.2 — The tested copy of prod no longer binds checks.yml** · `vault/raw/2026-11-28/1134/cases/case-1094.md`
  - [ ] update `estimate-clean-branch-prod-commits-only-a-tested-copy` — the Criterion replaced whole, without its line that checks.yml does not change, since case 1094.1 adds the job test-linux to it
  - [ ] 🔍 read `estimate-clean-branch-prod-commits-only-a-tested-copy`
- 🧩 **1095 — Six Estimates of the sprint page are read at the Retro of this session** · `vault/raw/2026-11-28/1134/cases/case-1095.md`
- 🧩 **1095.1 — The root cause of the lesson holds no bare link, read now** · `vault/raw/2026-11-28/1134/cases/case-1095.md`
  - [ ] update `estimate-sprint-plugin-lesson-root-cause-holds-no-bare-link` — the Criterion written back word for word and the method read at the Retro of this session, so that the reading is taken before the close
  - [ ] 🔍 read `estimate-sprint-plugin-lesson-root-cause-holds-no-bare-link`
- 🧩 **1095.2 — The graph of the links is gone, read now** · `vault/raw/2026-11-28/1134/cases/case-1095.md`
  - [ ] update `estimate-sprint-plugin-link-graph-is-gone` — the search of the Criterion leaves out sprint.md, which renders the purpose of this check, the rest of the Criterion kept word for word, and the method read at the Retro of this session, so that the reading is taken before the close
  - [ ] 🔍 read `estimate-sprint-plugin-link-graph-is-gone`
- 🧩 **1095.3 — The skills name the main branch by its setting, read now** · `vault/raw/2026-11-28/1134/cases/case-1095.md`
  - [ ] update `estimate-sprint-plugin-skills-name-the-main-branch-by-its-setting` — the When of the Criterion names the render it waits for, its Then kept word for word, and the method read at the Retro of this session, so that the reading is taken before the close
  - [ ] 🔍 read `estimate-sprint-plugin-skills-name-the-main-branch-by-its-setting`
- 🧩 **1095.4 — The texts of the vault writers name the main branch, read now** · `vault/raw/2026-11-28/1134/cases/case-1095.md`
  - [ ] update `estimate-sprint-plugin-vault-writer-texts-name-the-main-branch` — the When of the Criterion names the run it waits for, its Then kept word for word, and the method read at the Retro of this session, so that the reading is taken before the close
  - [ ] 🔍 read `estimate-sprint-plugin-vault-writer-texts-name-the-main-branch`
- 🧩 **1095.5 — Done counts a one-off reading, read now** · `vault/raw/2026-11-28/1134/cases/case-1095.md`
  - [ ] update `estimate-sprint-plugin-done-counts-a-one-off-reading` — the When of the Criterion names the run it waits for, its Then kept word for word, and the method read at the Retro of this session, so that the reading is taken before the close
  - [ ] 🔍 read `estimate-sprint-plugin-done-counts-a-one-off-reading`
- 🧩 **1095.6 — A passed one-off Estimate is not read again, read now** · `vault/raw/2026-11-28/1134/cases/case-1095.md`
  - [ ] update `estimate-sprint-plugin-passed-one-off-estimate-is-not-read-again` — the Criterion written back word for word and the method read at the Retro of this session, so that the reading is taken before the close
  - [ ] 🔍 read `estimate-sprint-plugin-passed-one-off-estimate-is-not-read-again`

## Case 1092 — The maps of the plan file and of spec.md hold no marker lines

> **context:**
> Each time the `Stop` hook of `rule-spec-write` writes, places or removes a Case, it rebuilds the map of the Cases right under the title line of the plan file. The hook `guppi spec` copies the approved plan, map included, into `spec.md`, and the maps there are rebuilt in the same way. Today the writer, `case_map` of `.guppi/guppi/ratified.py`, opens each map with the line `MAP_OPEN`, `<!-- map: written by guppi ratified from the Cases below -->`, and closes it with `MAP_CLOSE`, `<!-- /map -->`. `without_map` finds a map only by these two lines and cuts it out before each rebuild. The plan file of session 0041, `C:\Users\kir\.claude\plans\velvety-discovering-flask-of-1118623f-1ce5-4584-b265-f4355281dea9.md`, holds them at its lines 3 and 33. At the /hi of this session the person said that VS Code showed both lines as visible text in that plan file, and the ledger line of `estimate-spec-write-shows-the-boxes-in-the-plan-file` records it. The page on the VS Code extension, https://code.claude.com/docs/en/vs-code, says that VS Code opens the plan as a full Markdown document in the editor, and says nothing about HTML or HTML comments, so a hidden form of marker is not checked; the person chose to have no marker lines in either file. The opening line also says that the Cases stand below it, which is false in the plan file, where they stand in the Cases file.
>
> For the claims on the code I read in `.guppi/guppi/ratified.py` the functions `case_map`, `plan_map_head`, `plan_cases`, `without_map`, `without_maps`, `with_map`, `rebuild_map`, `print_map` and `rebuild_spec_maps`, and in `.guppi/guppi/spec.py` the whole module, `capture` and `append_plan` among them. Two judgments of whether a text holds a map stand today. `without_map` needs both lines, and with an opening line and no closing line it cuts nothing. `rebuild_spec_maps` takes a document as holding a map when one line equals `MAP_OPEN`, so on that input it rebuilds the document, and the new map goes above the old lines. The person chose that the opening line alone starts an old map, which then ends where a map of the new form ends. So one function of `ratified.py` finds where a map stands, and `without_map`, `without_maps`, `plan_cases`, `with_map` and `rebuild_spec_maps` use it, as `rule-one-judgment-one-implementation` sets it. `capture` of `spec.py` judges whether the plan already stands in `spec.md` through `without_maps`, so it follows with no change of its own. A Grep of `.guppi/` for `without_map|MAP_OPEN|MAP_CLOSE|MAP_HEAD|plan_map_head` printed `.guppi/guppi/ratified.py`, `.guppi/guppi/spec.py`, `.guppi/tests/test_ratified.py` and `.guppi/tests/test_spec.py`; that search is the ground of the claim that no other code judges where a map stands. A Grep for `MAP_OPEN|MAP_CLOSE|without_map` over `{vault/wiki,.claude}/**` printed nothing. A Grep for `Map of the Cases` over `{vault/wiki,.claude,.guppi/guppi,.guppi/tests}/**` printed `.guppi/guppi/ratified.py`, `.guppi/tests/test_spec.py` and `vault/wiki/estimates/estimate-spec-write-shows-the-map-in-the-plan-view.md`. The hit on that estimate page is in its `## Result`, which records a past reading, so it stands.
>
> In `.guppi/tests/test_ratified.py`, `map_lines` cuts a map by `MAP_OPEN` and `MAP_CLOSE`. The tests of the map assert that the plan file starts with `MAP_OPEN`, count it, place `MAP_CLOSE` before a Case, and take the head line as the third line of the map. In `.guppi/tests/test_spec.py`, `MAP_PLAN` holds the old form, and two tests assert `<!-- map:` and `<!-- /map -->` in `spec.md`. Both files are tasks of this Case, and `MAP_PLAN` stays as an input of the old form. The `spec_map` tests of `.guppi/tests/test_generate.py`, `.guppi/tests/test_render.py` and `.guppi/tests/test_sprint_close.py` build their maps by `with_map` and assert no marker line, so they stand. A Grep of `.guppi/tests/` for `rule-spec-write|rule-spec-capture` printed `.guppi/tests/test_orchestration.py` and `.guppi/tests/test_spec.py`, each a docstring that names the rule, so no test reads the live page that this Case updates. The sentence of `rule-spec-capture` that says the hook rebuilds the map of the new document stays true. So does the Criterion of `estimate-spec-capture-appends`: it says that `spec.md` gets the plan text, its title line and its map, and that the line that opens the rebuilt map says that each box copies the box of its task line below, and after this change that line is the first line of the map. The check of this file listed the files that name `rule-spec-write`, `.guppi/guppi/ratified.py`, `guppi ratified`, `.guppi/tests/test_ratified.py`, `.claude/settings.json` and `.guppi/tests/test_spec.py`. Of those, I read `estimate-spec-capture-appends`, `estimate-clean-branch-code-holds-pointers-only-in-brackets` and `estimate-one-judgment-one-implementation-followed`, and a Grep for `\bmaps?\b` over `vault/wiki/` with the glob `{orchestration.md,sprint.md}` printed nothing. The task on the docstring of `ratified.py` keeps its pointer to this Case in a bracket of its own, as the Criterion of the estimate on pointers asks. The Criterion of the estimate on one judgment speaks of how the agent writes code, and this Case follows it. Each other listed file has a purpose line or a path about something else, such as the check of a Case, a ticker, the settings or the guards, so none needs a change. The check also listed two Case files of this session. I read `vault/raw/2026-11-28/1134/cases/case-1093.md` whole: it names `rule-spec-write` only to say that this Case touches nothing of it, and it changes `rule-orchestration`, so the two do not clash. Cases 1094 and 1095 are built at the same time as this one, and the check names `vault/raw/2026-11-28/1134/cases/case-1094.md` and `vault/raw/2026-11-28/1134/cases/case-1095.md`, so I read no file of either; this Case rests on nothing of them.
>
> The pair on `rule-spec-write` adds to its Purpose the form of the map and the way it is found. No sentence of that Purpose names the marker lines, and each sentence on the map, its place and the line that opens it stays true. The Criteria of `estimate-spec-write-writes-the-map`, `estimate-spec-write-rebuilds-the-maps-of-the-spec`, `estimate-spec-write-map-follows-the-ticks-of-the-scripts`, `estimate-spec-write-shows-the-map-in-the-plan-view` and `estimate-spec-write-shows-the-boxes-in-the-plan-file` say nothing of the marker lines and stay true, so this Case leaves them as they are. As a choice of form, the promise takes the new `estimate-spec-write-map-has-no-marker-lines`, a test, which the person chose over a reading of the view in VS Code. The plan file and the `spec.md` of this session are written in Plan Mode by the code as it stands, so they hold the old lines until Work Mode changes the code. The first rebuild after that, such as the one by `--boxes` after a tick of `spec.md`, writes both maps in the new form. The old form stays readable with no end date, since the `spec.md` files of past sessions hold it and the tickers of the librarian's run may rebuild their maps. That reader refuses nothing, so no Case of a later session needs to remove it. `/pre-spec` raised two findings on the first build, and this build fixes both. First, `without_maps` runs on the whole text of a `spec.md` of several approved documents, and `append_plan` of `spec.py` compares the plan with the whole file. A map found only before any Case heading of the whole text would leave the maps of the later documents in place, and a second run of the hook would append the plan again, against the Criterion of `estimate-spec-capture-appends`. So the finder works one document at a time, each document bounded by the approval stamps that `rebuild_spec_maps` already cuts by. Second, `append_plan` writes the `---` separator at the end of the earlier document, before the next stamp. A map with no heading below it, such as one in a plan appended with no Cases file, would run over that line, so a map also ends before a `---` separator line. The ledger of this session holds no lesson.

> **problem:**
> The hook marks the start and the end of each map by an HTML comment line. The view of the plan file in VS Code shows both lines as text, so the person sees two lines of machinery around the map, and the opening line says that the Cases stand below it, which is false in the plan file.

> **recommend:**
> - **Where the marker lines of the map go**
>   - Recommended: (b) no marker lines in either file; a map opens at its first line, the bold words Map of the Cases, and ends before the first heading below it or at the end of the document, and a map of the old form is still recognised and rebuilt in the new form.
>   - Answer: agreed, (b).
> - **How the change is checked**
>   - Recommended: (a) a test only, over the plan file and `spec.md`, the old form included.
>   - Answer: agreed, (a).
> - **What counts as an old map when its closing line is missing**
>   - Recommended: (b) the opening line alone starts an old map, which ends at its closing line, or, with none, where a map of the new form ends.
>   - Answer: agreed, (b).

> **given:**
> `rule-spec-write`: the rule of the Spec hook and of the map; its Purpose gains the form of the map.
> **＋** `estimate-spec-write-map-has-no-marker-lines`: the new check of the form of the map.
> **＋** `.guppi/guppi/ratified.py`: the writer of the maps and the one function that finds where a map stands.
> **＋** `.guppi/guppi/spec.py`: the hook that copies the approved plan into `spec.md`.
> **＋** `raw/<date>/<hi HHMM>/spec.md`: the Spec of the session, whose maps are rebuilt.
> **＋** `.guppi/tests/test_ratified.py`: the tests of the map.
> **＋** `.guppi/tests/test_spec.py`: the tests of the copy of the approved plan.
> **＋** `rule-one-judgment-one-implementation`: one judgment of where a map stands.

> **when:**
> The `Stop` hook `uv run --project .guppi guppi ratified` of `.guppi/guppi/ratified.py` writes, places or removes a Case in the Cases file beside the plan file of the session, or in `raw/<date>/<hi HHMM>/spec.md`.
> **＋** Or `uv run --project .guppi guppi ratified --boxes` runs after an edit of a `spec.md` of a session folder.
> **＋** Or the hook `guppi spec` of `.guppi/guppi/spec.py` appends the approved plan to `raw/<date>/<hi HHMM>/spec.md`.

> **then:**
> The map of the plan file and each map of `spec.md` hold no HTML comment line, and no other line that only marks where the map starts or ends.
> **＋** A map opens with its first line, which starts with the bold words `Map of the Cases`, right under the title line of its document: in `spec.md` the text from one approval stamp line to the next, and in the plan file the whole file.
> **＋** A map ends just before the first heading, `---` separator line or approval stamp line below its first line, or at the end of its document, and each rebuild replaces it whole, so each document holds one map.
> **＋** One function of `.guppi/guppi/ratified.py` finds where a map stands, one document at a time, so that in a `spec.md` of several approved documents it finds the map of each one; the rebuild of the map of the plan file, the rebuild of the maps of `spec.md`, the choice of the documents of `spec.md` that hold a map and the check of `.guppi/guppi/spec.py` whether the approved plan already stands in `spec.md` all use it.
> **＋** A map of the old form, which opens and closes with the HTML comment lines that `.guppi/guppi/ratified.py` wrote before this change, is still found: it ends at its closing comment line, or, where that line is missing, where a map of the new form ends, and it is cut out and rebuilt in the new form.
> **＋** When the approved plan lands in `spec.md`, the map of its document is rebuilt there and opens with the line of `spec.md`, and a plan that already stands in the file is not appended again, even when the hook runs twice, while a second approval of the session appends under `---` and its stamp.
> **－** A line that starts with the words `Map of the Cases` and stands below a Case heading of its document opens no map.

```then
create:
- slug: estimate-spec-write-map-has-no-marker-lines
  ref: rule-spec-write
  kind: QA
  purpose: Whether the maps of the plan file and of spec.md hold no line that only marks where they start or end, are found by their first line by one function one document at a time, each in a spec.md of several approved documents, and end before a heading, a --- separator or an approval stamp, and whether a map of the old form between two HTML comment lines is still found and rebuilt in the new form
  method: uv run --project .guppi pytest .guppi/tests/test_ratified.py .guppi/tests/test_spec.py -k map
  tags:
  - hooks
  - harness
  - workflow
update:
- slug: rule-spec-write
  replace:
  - old: prints the map of the Cases of a file and of the Cases file beside it (as set in cases 1078.1, 1085.1 and 1087.1).
    new: 'prints the map of the Cases of a file and of the Cases file beside it (as set in cases 1078.1, 1085.1 and 1087.1). A map holds no line that only marks where it starts or ends, such as an HTML comment, which the view of the plan in VS Code shows as text: it opens with its first line, the bold words Map of the Cases, under the title line of its document, the text from one approval stamp to the next in `spec.md` and the whole plan file, and ends just before the first heading, `---` separator line or approval stamp line below it, or at the end of its document; one function of `.guppi/guppi/ratified.py` finds it, one document at a time, for each rebuild of a map and for the copy of the approved plan into `spec.md`, and a map written before between two HTML comment lines is still found and rebuilt in that form (as set in case 1092).'
  change: 'a map holds no marker line: it opens with its first line and ends before the first heading below it'
```

```tasks
- [ ] update `rule-spec-write`
- [ ] create `estimate-spec-write-map-has-no-marker-lines`
- [x] `.guppi/guppi/ratified.py`: `case_map` writes no `MAP_OPEN` and no `MAP_CLOSE` line, so a map opens with its head line; one function finds where each map stands, one document at a time, a document being the text from one line that opens with `APPROVED` to the next, or the whole text where no such line stands: in each document, by a head line that starts with the bold words Map of the Cases and stands before any Case heading of that document, or by an old `MAP_OPEN` line, and ends it at an old `MAP_CLOSE` line or just before the first line that `materialize.HEADING` matches, that is a `---` separator line or that opens with `APPROVED`, or at the end of the document; `without_map`, `without_maps`, `plan_cases`, `with_map` and `rebuild_spec_maps` use it, and the docstring of the module says it, its pointer to this Case in a bracket of its own.
- [x] `.guppi/tests/test_ratified.py`: `map_lines` takes a map by the function of `ratified.py` that finds it; the tests of the map assert the head line in place of `MAP_OPEN` and `MAP_CLOSE`; new tests with `map` in their names assert that no line of a map opens with `<!--`, that a plan file and a `spec.md` with a map of the old form, with and without its closing line, get one map of the new form, that a `spec.md` of two approved documents with maps of the new form has the map of each one found, cut out by `without_maps` and rebuilt, that a map with no heading below it ends before the `---` separator line and the stamp of the next document, and that a line of the head words below a Case heading opens no map.
- [x] `.guppi/tests/test_spec.py`: the tests of an approval with a Cases file assert that `spec.md` holds the head line `MAP_HEAD` before the first Case and no line `<!-- map:` or `<!-- /map -->`; `MAP_PLAN` stays in the old form, and new tests with `map` in their names run the approval on a plan of the new form twice and find one copy of it, run a second approval of the same session into a `spec.md` that already holds a document with a map of the new form and find it appended under `---` and its stamp, and append a plan with no Cases file before a later approval and find its map kept whole.
- [x] `uv run --project .guppi pytest .guppi/tests/test_ratified.py .guppi/tests/test_spec.py .guppi/tests/test_generate.py .guppi/tests/test_render.py .guppi/tests/test_sprint_close.py -k map`, before the commit
- [ ] read `estimate-spec-write-map-has-no-marker-lines`
```

## Case 1093 — The main agent knows the working note of case-guppi

> **context:**
> While `case-guppi` builds a Case, it keeps a working note `note-<N>.md` beside the file of its Case under `cases/`, so that it can go on after a compaction; `rule-case-build` sets that note (case 896.2), and the check of `rule-case-check` takes it for no Case (case 896.4). `case-guppi` writes the note before each answer, a `**Fact:**` answer with no Case included: in session 0041 the `case-guppi` of item C2 wrote no Case file and left only `vault/raw/2026-11-28/0041/cases/note-1089.md`, whose to-do list says that `case-1089.md` was not written. The rules the main agent loads do not name the note, so the handoff of session 0041 called it a file that nobody asked for and asked the librarian to judge whether it moves with the session folder; the librarian did not judge it, and the brief put it on the Frontier of this session as item C5. The person chose that the note moves with its folder, as today, and that the main agent's rules name the note. `guppi archive` already moves a done session folder whole: `moves_of` and `sweep` of `.guppi/guppi/archive.py`, read whole, take the session folder as one source and move it with `shutil.move`, and a Glob `vault/archive/plugin/2026-11-27/2214/raw/**/*` printed `cases/note-1087.md` and `cases/note-1088.md` beside the two Case files of that session. So the first answer changes no code and no page: `estimate-raw-archive` (`passed`) checks the move by its lines that a done session moves whole and that no file is cut, and its Criterion stands. The second answer is one sentence in `## Who builds a Case` of `rule-orchestration`, after the sentence on an item that needs no decision, since a lone note is left by a `case-guppi` that builds no Case; which page holds the sentence and where is a choice of form. A Grep `note-<|working note` over `vault/wiki/orchestration.md` printed 0 lines, and a Grep `note-|working note` over `.claude/` printed only `.claude/agents/case-guppi.md`, so no text the main agent loads names the note today. A Grep `note-<N>|working note` over `vault/wiki/` printed 10 files: `brief.md`, `log.md`, `rule-orchestration.md`, `rule-case-build.md`, `rule-spec-reconcile.md`, `rule-case-check.md`, `estimate-case-build-writes-the-case.md`, `estimate-case-build-goes-on-after-a-live-compaction.md`, `estimate-case-check-notes-the-files-that-name-what-a-case-changes.md` and `estimate-case-check-sends-back-a-faulty-case.md`. The hits in `rule-orchestration.md` and `rule-spec-reconcile.md` are History lines, and `brief.md` and `log.md` are not read; each other hit sets the note of `case-guppi` or leaves it out of a check, and the new sentence makes none of them false. `rule-handoff` names no file of `cases/`, and the new sentence binds the main agent when it writes the handoff, since `/hi` loads `orchestration.md` for the whole session. By its `purpose`, no Estimate of `rule-orchestration` speaks of the working note, so this Case creates `estimate-orchestration-names-the-working-note-of-case-guppi`, read at the Retro of this session against the new Render in the Spec, as `estimate-orchestration-passes-a-change-to-an-item-not-built` is read; a Glob `vault/wiki/**/estimate-orchestration-names-the-working-note*.md` printed nothing, so the slug is free. `estimate-orchestration-loaded` (`passed`) promises that `CLAUDE.md`, `case-schema.md` and `ratification.md` repeat no paragraph of `orchestration.md`; the new sentence stands in none of them, so its Criterion stands. A Grep `orchestration` over `.guppi/tests/` printed `test_casecheck.py`, `test_onward.py`, `test_orchestration.py` and `test_ratified.py`; only `test_orchestration.py` reads the live `vault/wiki/orchestration.md`, and it reads only the blocks tagged `showing` and `defer`, outside of which the new sentence stands. A Grep `lesson\[|\{addresses:` over `vault/raw/2026-11-28/`, glob `*/ledger.md`, printed nothing, so this Case closes no lesson. The check of this file listed the files that name `rule-orchestration` or `orchestration.md`. Of those, I read `estimate-orchestration-shows-the-built-case`, whose line that the main agent closes an item that needs no decision alone, with no dispatch, stands beside the new sentence, and whose line that the main agent edits no Case under `cases/` agrees with it; the lines of `estimate-case-build-writes-the-case` on the note, which say that `case-guppi` writes it before each answer and so support the words also when it answers with no Case; `insight-orchestration-writes-from-its-own-reading`, which is `actioned` and speaks of facts copied from a summary or a transcript; and the file of Case 1092, which changes `rule-spec-write` and the map of the plan file and touches nothing of this Case. Each other listed file has a purpose line or a path about something else, such as the Frontier, a batch, the acknowledging reply, a skill or a hook that loads `orchestration.md`, so none needs a change.

> **problem:**
> The main agent does not know that `case-guppi` keeps a working note beside each Case, also when it builds no Case, so it reports such a note as a stray file and asks the librarian where it goes.

> **recommend:**
> - **What happens to a working note when its session goes to the archive**
>   - Recommended: (a) it moves with the folder, as today; no code or page changes for it.
>   - Answer: agreed, (a).
> - **Whether the main agent is told that `case-guppi` keeps a working note**
>   - Recommended: (b) the main agent's rules name the note, in one sentence of `orchestration.md`.
>   - Answer: agreed, (b).

> **given:**
> `rule-orchestration`: the page whose Render `vault/wiki/orchestration.md` holds the rules of the main agent.
> **＋** `rule-case-build`: sets the working note that `case-guppi` keeps.
> **＋** `rule-raw-archive`: moves a done session folder whole into the archive.
> **＋** `rule-handoff`: the handoff that the main agent writes at Retro.
> **＋** `raw/<date>/<hi HHMM>/cases/note-<N>.md`: the working note of `case-guppi`, N the id of the top-level Case.
> **＋** `estimate-orchestration-names-the-working-note-of-case-guppi`: the new check of the sentence on the note.

> **when:**
> With `vault/wiki/orchestration.md` rendered from `rule-orchestration`, the main agent meets a file `raw/<date>/<hi HHMM>/cases/note-<N>.md` that `case-guppi` wrote, in Plan Mode, in Work Mode, or as it writes `handoff.md` by the skill of `rule-handoff` at Retro.

> **then:**
> The main agent holds from `vault/wiki/orchestration.md` that `case-guppi` keeps the working note that `rule-case-build` sets beside the file of the Case it builds, also when it answers with no Case.
> **＋** The main agent takes the note for no file of a Case and for no stray file: the note stays where `case-guppi` wrote it and goes to the archive with its session folder, as `rule-raw-archive` sets it.
> **＋** The main agent asks the librarian and the person nothing on where the note goes, in `handoff.md` or in the chat.
> **－** The main agent does not move, empty or delete the note.

```then
create:
- slug: estimate-orchestration-names-the-working-note-of-case-guppi
  ref: rule-orchestration
  kind: QA
  purpose: Whether the main agent knows from orchestration.md that case-guppi keeps a working note beside each Case, also with no Case, takes it for no stray file that goes to the archive with its session folder, and asks nobody where it goes
  method: by hand, at the Retro of the session that changes it, the new Render of rule-orchestration in the Spec read against the Criterion, recorded in the estimate line
  tags:
  - session
  - harness
update:
- slug: rule-orchestration
  replace:
  - old: An item that needs no decision — Work, a reading again — the agent closes alone, with no dispatch.
    new: 'An item that needs no decision — Work, a reading again — the agent closes alone, with no dispatch. Beside the file of the Case it builds, and also when it answers with no Case, `case-guppi` keeps the working note `raw/<date>/<hi HHMM>/cases/note-<N>.md`, N the id of the top-level Case, that `rule-case-build` sets; the note is no file of a Case and no stray file: it stays in the `cases/` folder and goes to the archive with its session folder, as `rule-raw-archive` sets it, so the main agent does not move, empty or delete it, and asks the librarian and the person nothing on where it goes, in `handoff.md` or in the chat (as set in case 1093).'
  change: the main agent knows the working note of case-guppi, which goes to the archive with its session folder
```

```tasks
- [ ] update `rule-orchestration`
- [ ] create `estimate-orchestration-names-the-working-note-of-case-guppi`
- [ ] `uv run --project .guppi guppi render`: `vault/wiki/orchestration.md`
- [ ] read `estimate-orchestration-names-the-working-note-of-case-guppi`
```

## Case 1094 — The checks of a push run the tests on Linux too

> **context:**
> The workflow `.github/workflows/checks.yml` runs its jobs `style`, `test` and `lint` on GitHub on each pull request and on each push to a branch other than `prod`, all three on `windows-latest`; the ruleset on `main` lets a pull request merge only after `style` and `test` pass. The suite runs on Linux only in `.github/workflows/prod.yml`, at a push to `main` or of a tag `prod-*`, and there only over the clean copy, which leaves out `.guppi/tests/test_ship.py`. In session 0041 two tests that wrote Windows paths by hand passed on Windows and in `checks.yml`, and failed first on the Linux runner of `prod.yml` at the tag `prod-0.4.0` (`lesson-ci-tests-write-windows-paths-by-hand`, fixed by case 1091); the handoff of that session notes that other Linux-only failures could still stand. The person chose a new job, `test-linux`, which runs `uv run --project .guppi guppi test` on `ubuntu-latest` beside the job `test` and blocks no merge, as the red of `lint` blocks none, and chose the tests alone: `style` and `lint` stay on Windows only. The name `test-linux` is a choice of form. A matrix on the job `test` was not recommended: the GitHub pages read (https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/collaborating-on-repositories-with-code-quality-features/troubleshooting-required-status-checks, which says a required check that never reports stays pending and blocks the merge; https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets; https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions, first part) do not say how GitHub names the checks of a matrix job, so that fact is not checked; a new job leaves the required check `test` as it reports today. Whether the full suite passes on Linux is not known: the brief of session 0041 reports `uv run --project .guppi guppi test` at the close, on Windows, as exit 0, 2074 passed, 6 skipped, 2 deselected, and no run of the full suite on Linux. A red first run of `test-linux` is not fixed by this Case: it is a lesson and a Case of a later session. The `checks.yml` of this repository ships in the clean version, so each project that installs GUPPI gets the job `test-linux` too.
>
> The Purpose of `rule-github-repository` says the workflow runs its three commands on `windows-latest`; Case 1094.1 adds the sentence on `test-linux` there, and creates `estimate-github-repository-checks-run-the-tests-on-linux`, the first Estimate of that page (its `estimates` is empty); its slug is free by a Glob `vault/wiki/**/estimate-github-repository-*.md`, which printed nothing; its `method` waits for the owner's push, since a session pushes nothing during a sprint. The other sentences of that Purpose that speak of the jobs — the merge waits for `style` and `test`, `lint` blocks no merge, the owner's pull request waits for `style` and `test` — stay true. The Criterion of `estimate-clean-branch-prod-commits-only-a-tested-copy` (passed, not one-off) holds the line that `.github/workflows/checks.yml` does not change, which this Case makes false, so Case 1094.2 replaces that Criterion with its old `When` and `Then` minus that line; its `purpose` and `method` speak only of `prod.yml` and stand; it goes `pending` until the next run of `prod.yml`, which its `method` waits for; the close of the sprint waits on the Estimates of the sprint page, not on this one (`rule-sprint-close`).
>
> A Grep of `` jobs? `(style|test|lint)` `` over `{vault/wiki,.claude,.guppi/guppi}/**` printed `estimate-lint-runs-every-step.md`, `estimate-guppi-config-runs-the-test-and-style-commands.md`, `rule-lint.md`, `.guppi/guppi/check.py`, `estimate-sprint-plugin-pull-requests-reviewed-on-github.md` and `rule-github-repository.md`. Of these, `estimate-sprint-plugin-pull-requests-reviewed-on-github` says the workflow runs `test`, `lint` and `style` on `windows-latest`, which stays true; the `When` of `estimate-guppi-config-runs-the-test-and-style-commands` lists the places where `guppi test` runs, among them the jobs `test` and `style`, and its promise is how the command runs its list, which the new job does not change, so it stands; `estimate-lint-runs-every-step`, `rule-lint` and `check.py` name the job `lint`, which does not change. A Grep of `checks\.yml|windows-latest|github-repository` over `{vault/wiki,.claude,.guppi/guppi,.guppi/tests}/**` printed 17 files: `brief.md`, `log.md`, `rule-clean-branch.md`, `lesson-ci-tests-write-windows-paths-by-hand.md`, `estimate-clean-branch-prod-commits-only-a-tested-copy.md`, `entity-guppi-repository.md`, `rule-morph.md`, `rule-plugin-install.md`, `estimate-plugin-install-sets-aside-the-files-of-the-project.md`, `.guppi/tests/test_ship.py`, `.guppi/guppi/ship.py`, `lesson-case-build-context-claims-a-run-it-did-not-make.md`, `estimate-lint-runs-every-step.md`, `estimate-guppi-config-runs-the-test-and-style-commands.md`, `estimate-clean-branch-ships-the-checks-workflow.md`, `estimate-sprint-plugin-pull-requests-reviewed-on-github.md` and `rule-github-repository.md`; `rule-clean-branch`, `ship.py` and `estimate-clean-branch-ships-the-checks-workflow` say the clean version holds `checks.yml`, the CI that runs the tests, the vault checks and the style check of a project, cleaned and judged in place, which stays true; `rule-morph`, `rule-plugin-install` and its Estimate name `checks.yml` as a file the install sets aside, which does not change; `estimate-clean-branch-ships-the-checks-workflow`, read whole, promises that `guppi ship` writes `checks.yml` cleaned and that its comment names no page the clean version does not hold, which the new comment keeps, so it stands; `ship.py`, read around its constant `CI`, takes `checks.yml` as one file whatever its jobs, so it stands; `lesson-ci-tests-write-windows-paths-by-hand`, read whole, records why the failure of session 0041 came at a tag, which was true when it happened, so it stands, and it was already addressed by case 1091; `lesson-case-build-context-claims-a-run-it-did-not-make` names `checks.yml` only as where `guppi test` runs a test, which stays true. Case 1094.2 leaves out on purpose the Criterion line that `.github/workflows/checks.yml` does not change. The `then` lines of the two sub-cases share words, since both name a run of the tests on `ubuntu-latest`, but they speak of two workflows: Case 1094.1 of the job `test-linux` of `checks.yml` on a push or a pull request, Case 1094.2 of the test steps of `prod.yml` before it commits; read side by side they do not contradict, and neither promise is signed twice. Of the tests, a Grep of `REPO\b|ship\.CI|checks\.yml` over `.guppi/tests/` printed lines of `test_generate.py`, `test_guppi_package.py`, `test_schemas.py` and `test_ship.py`; the ones that read the live `checks.yml` are `test_the_checks_workflow_of_this_repository_names_no_page_the_copy_does_not_hold`, which asserts its comment holds no `rule-github-repository`, no `Makefile` and no `[[`, and the builds of the live repository in `test_ship.py` and `test_guppi_package.py`, which judge its pointers; the new comment holds none of those words and its pointer stands in a bracket at the end of its sentence. The session's ledger holds no `lesson[error]` line, by a Grep of `lesson\[error\]`, so the Case closes no lesson of this session. I read the finished files of Cases 1092 and 1095 of this session whole. Case 1092 changes `rule-spec-write`, `.guppi/guppi/ratified.py`, `.guppi/guppi/spec.py` and their tests. Case 1095 changes six Estimates of `entity-sprint-plugin`; its reading of `estimate-sprint-plugin-link-graph-is-gone` runs `uv run --project .guppi guppi test` at Retro, on this machine, which the new job does not change. Neither touches a page or a file of this Case, so the three do not clash.

> **problem:**
> The tests run on GitHub on Linux only at a tag, so a failure that shows only on Linux appears after the tag is pushed and stops the release there.

> **recommend:**
> - **How the Linux test run enters `checks.yml`**
>   - Recommended: (a) a new Linux job beside `test` that does not block a merge.
>   - Answer: agreed, (a).
> - **Which jobs of `checks.yml` run on Linux**
>   - Recommended: (a) the tests only.
>   - Answer: agreed, (a).

### Case 1094.1 — The job test-linux runs the tests on Linux

> **given:**
> `.github/workflows/checks.yml`: the workflow of the checks of a push and a pull request.
> **＋** `rule-github-repository`: the rule of the repository on GitHub, its rulesets and its workflow of checks.
> **＋** `estimate-github-repository-checks-run-the-tests-on-linux`: the new check of the Linux job.

> **when:**
> Someone pushes a branch other than `prod` to the repository `GUPPI` on GitHub, or opens a pull request there, and `.github/workflows/checks.yml` runs, as `rule-github-repository` sets it.

> **then:**
> The job `test-linux` runs `uv run --project .guppi guppi test` on `ubuntu-latest` and shows its result on the run.
> **＋** The jobs `style`, `test` and `lint` run on `windows-latest`, as before.
> **－** The ruleset on `main` does not require the job `test-linux`, so its red result blocks no merge into `main`.
> **－** No job of `.github/workflows/checks.yml` runs `uv run --project .guppi guppi style` or `uv run --project .guppi guppi check` on `ubuntu-latest`.

```then
create:
- slug: estimate-github-repository-checks-run-the-tests-on-linux
  ref: rule-github-repository
  kind: QA
  purpose: Whether checks.yml runs guppi test on ubuntu-latest in the job test-linux on each push and pull request, beside its Windows jobs, with no Linux run of style or lint, and whether the ruleset on main leaves that job out of its required checks
  method: 'by hand: .github/workflows/checks.yml read against the Criterion; by hand, after a push of a branch other than prod to GitHub: the output of gh run view --log of the run of checks.yml on that push and the required checks of the ruleset on main, read on GitHub, read against the Criterion, written into the estimate line'
  tags:
  - github
  - ci
  - tests
update:
- slug: rule-github-repository
  replace:
  - old: on `windows-latest`, where the suite is known to run.
    new: on `windows-latest`, where the suite is known to run. Its job `test-linux` also runs `uv run --project .guppi guppi test` on `ubuntu-latest`, so that a failure that shows only on Linux appears on a push or a pull request before a tag; the ruleset on `main` does not require it, so its red is a signal and blocks no merge, as the red of `lint` does not (as set in case 1094).
  change: the job test-linux of checks.yml runs guppi test on ubuntu-latest and blocks no merge
```

```tasks
- [x] `.github/workflows/checks.yml`: add the job `test-linux` after the job `test`, with `runs-on: ubuntu-latest` and the same three steps as `test` (`actions/checkout@v4`, `astral-sh/setup-uv@v5`, `uv run --project .guppi guppi test`), and replace its comment sentence `The runner is Windows, where the suite is known to run.` with one that says the jobs `style`, `test` and `lint` run on Windows, where the suite is known to run, and the job `test-linux` runs the tests on Linux too, so that a failure that shows only there appears on each push and each pull request, its pointer to case 1094 in a bracket at the end of the sentence, with no name of a page, no `Makefile` and no `[[`.
- [ ] update `rule-github-repository`
- [ ] create `estimate-github-repository-checks-run-the-tests-on-linux`
- [ ] read `estimate-github-repository-checks-run-the-tests-on-linux`
```

### Case 1094.2 — The tested copy of prod no longer binds checks.yml

> **given:**
> `estimate-clean-branch-prod-commits-only-a-tested-copy`: its Criterion is replaced whole, without its line on `checks.yml`.
> **＋** `.github/workflows/prod.yml`: the workflow that writes the clean version to `prod`.
> **＋** `uv run --project .guppi pytest .guppi/tests/test_ship.py -k own_style`: the step that runs the style check over a clean version.
> **＋** `uv run --project .guppi pytest .guppi/tests/test_ship.py -m live -k own_tests`: the step that runs the tests over a clean version.
> **＋** `rule-clean-branch`: the rule of the clean version and of `prod.yml`.

> **when:**
> A push to `main`, or a push of a tag `prod-*` on a commit of another branch, starts a run of `.github/workflows/prod.yml` on GitHub, as `rule-clean-branch` sets it, and its step `uv run --project .guppi guppi ship` exits 0.

> **then:**
> Before its step that commits to `prod`, the job runs `uv run --project .guppi pytest .guppi/tests/test_ship.py -k own_style` and `uv run --project .guppi pytest .guppi/tests/test_ship.py -m live -k own_tests` on its runner `ubuntu-latest`.
> **＋** Each of the two exits 0 there on a commit whose clean version passes the commands of the keys `style` and `test` of `guppi.toml`.
> **－** A run where either of the two exits non-zero fails and writes nothing to `prod`.

```then
update:
- slug: estimate-clean-branch-prod-commits-only-a-tested-copy
  set:
    status: pending
  change: the Criterion replaced whole, without its line that checks.yml does not change, since case 1094.1 adds the job test-linux to it
```

```tasks
- [ ] update `estimate-clean-branch-prod-commits-only-a-tested-copy`
- [ ] read `estimate-clean-branch-prod-commits-only-a-tested-copy`
```

## Case 1095 — Six Estimates of the sprint page are read at the Retro of this session

> **context:**
> An Estimate whose target is the live sprint page `entity-sprint-plugin` is read at the Retro of the session that finishes its work, or by the closing Case of `/sprint-close`, as `rule-retro` sets it; `rule-brief` keeps such a reading out of the Work of the brief until that moment. The work of the six Estimates of this Case was done in the sessions of cases 978, 999.1, 1046, 1063.1, 1070.4 and 1070.5. But each `method` waited for the librarian's run of its session, which comes after Retro, so no Retro read them, and no later Retro reads them by the rules. They now wait for the close. The handoff of session 0041 lists them under Debt as readable now, and the brief of its librarian puts them on the Cases of this session. The person picked this item, whose title says that they are taken before the close.
> The Case takes them now by the one path the rules give: each sub-case gives one Estimate an `update` in this session, and `rule-retro` reads each Estimate the session updates at the Retro of this session, on the Criterion of the Spec. Each Estimate is a promise of its own, so each stands in a sub-case of its own (choice of form). Each `update` sets the Estimate `pending`, which it already is, and gives it a new `method`: the part `by hand, after ...:` becomes `by hand, at the Retro of the session that sets this method:`, and the rest of the `method` stands word for word. The reason: `rule-retro` leaves `pending` an Estimate the session updates whose event "has not come in this session", and each of these events came in an earlier session (choice of form). The Criteria of 1095.1 and 1095.6 are written back word for word, as case 1084 did for `estimate-work-mode-runs-the-style-check-before-a-stop`, so by `case-schema.md` they are no new Criterion. The Criteria of 1095.3 and 1095.4 open with "After the librarian's run of the session that ratified this check", and that of 1095.5 reads the Purpose "after the librarian's run", which its old `method` tied to session 0816. After this Case the first would name this session, and the second would name no session, while the librarian of this session runs after its Retro. So their `When:` names instead the run that wrote the texts they read, and their `Then:` stands word for word (choice of form, the second on finding 5 of `/pre-spec`). For 1095.5 that run is the one of session 2026-11-25/0816: its ledger holds `decision[case 1057.1][update][entity-sprint-plugin]`, and the History of `entity-sprint-plugin` names case 1057.1 as the change that says a one-off Estimate is done when one reading passes. The check of the case file notes that a line of each of the old Criteria of 1095.2, 1095.3, 1095.4 and 1095.5 is not carried: the first line of 1095.3, 1095.4 and 1095.5 and the fourth `Then:` line of 1095.2. Those lines are the changes this Case makes. In 1095.2 the fourth `Then:` line also leaves out `sprint.md`, and the rest of the Criterion stands word for word (finding 3 of `/pre-spec`): `vault/wiki/sprint.md` line 16 renders the `purpose` of this Estimate, which names `.guppi/links.md` and `guppi links`, so the reading would fail on the Estimate's own purpose. A Grep for `links\.md|guppi links|graph of the links` over `{vault/wiki,.claude,.guppi/guppi,.guppi/tests}/**` printed `brief.md`, `log.md` and `sprint.md` at the root of `vault/wiki/`, `entities/entity-guppi.md`, `rules/rule-case-build.md`, `rules/rule-hook-registry.md`, `estimates/estimate-sprint-plugin-check-finds-no-bare-slug-link.md` and `estimates/estimate-sprint-plugin-link-graph-is-gone.md`. The hits of `entity-guppi`, `rule-case-build` and `rule-hook-registry` are History lines, and the hit of `estimate-sprint-plugin-check-finds-no-bare-slug-link` stands in its `## Result`, so each stands inside an exclusion of the Criterion. With `sprint.md` left out, no hit stands outside one. It also notes that some `then` lines of 1095.3 and 1095.4 share most of their words. They stand, since each line checks other pages: the Renders of the skills in 1095.3, and the librarian's file, the Purposes of `rule-page-generation` and `rule-vault-layout` and the glossary in 1095.4, as the two Criteria wrote them in case 1070. No new `method` reads the transcript of a session, so case 1071.1 does not stop them. Each of the six carries `once: true` and stands `pending`, so case 1063.1 lets a Case update it. Done means the reading of each Estimate on its Criterion. A reading that fails is a `failed` line, and the next session shows it as a Case.
> A Grep for the six slugs over `{.guppi/**,.claude/**,vault/wiki/**}` printed `vault/wiki/brief.md`, `vault/wiki/log.md`, `vault/wiki/entities/entity-sprint-plugin.md` and `vault/wiki/estimates/estimate-sprint-plugin-link-graph-is-gone.md`. `entity-sprint-plugin` lists them in its `estimates`, which stays true. `estimate-sprint-plugin-link-graph-is-gone` names itself in its Criterion, which stands. `brief.md` and `log.md` are not read. No file of `.guppi/tests/` names them, so no test reads these pages. The ledger of this session holds no `error` lesson. Cases 1092, 1093 and 1094 of this session change none of these pages.

> **problem:**
> Six Estimates of the sprint page have their work done but wait for the close of the sprint, since no Retro reads them, so a reading that fails would show only at the close.

> **recommend:**
> - **Six Estimates of the sprint page are read at the Retro of this session**
>   - Recommended: each of the six gets an `update` in this session, its `method` read at the Retro of this session and its Criterion kept, so that this Retro reads it.
>   - Answer: ratified as built

### Case 1095.1 — The root cause of the lesson holds no bare link, read now

> **given:**
> `estimate-sprint-plugin-lesson-root-cause-holds-no-bare-link`: the check, set `pending` with its Criterion written back and a new `method`.
> **＋** `lesson-ledger-reading-writes-a-bare-wikilink`: the lesson whose root cause the check reads.
> **＋** `.guppi/guppi/lint.py`: the lint that `uv run --project .guppi guppi check` runs.
> **＋** `vault/wiki/`: the live pages the lint reads.
> **＋** `rule-retro`: the rule that reads at Retro an Estimate the session updates.

> **when:**
> `uv run --project .guppi guppi check` runs the lint of `.guppi/guppi/lint.py` over the live pages of `vault/wiki/`, after the librarian's run that applies the `update` of `lesson-ledger-reading-writes-a-bare-wikilink`.
> **＋** The last change of the file of `lesson-ledger-reading-writes-a-bare-wikilink` is read by `git log -p -1` on its path.

> **then:**
> It prints no `ref` line for `lesson-ledger-reading-writes-a-bare-wikilink`.
> **＋** The `## Root cause` and the field `root_cause` of `lesson-ledger-reading-writes-a-bare-wikilink` hold `[[slug]]` inside a code span, and the rest of their text as it stood.
> **－** The `## Trigger`, the status and the other fields of `lesson-ledger-reading-writes-a-bare-wikilink` do not change, and its `## History` changes only by the line the update appends.

```then
update:
- slug: estimate-sprint-plugin-lesson-root-cause-holds-no-bare-link
  set:
    status: pending
    method: 'by hand, at the Retro of the session that sets this method: the output of uv run --project .guppi guppi check and the output of git log -p -1 -- vault/wiki/lessons/lesson-ledger-reading-writes-a-bare-wikilink.md, the diff of the Root cause and the root_cause field, one line added to the History, and of no other field or section, read against the Criterion, both outputs in the estimate line'
  sections:
    Criterion: |-
      When:
      `uv run --project .guppi guppi check` runs the lint of `.guppi/guppi/lint.py` over the live pages of `vault/wiki/`, after the librarian's run that applies the `update` of `lesson-ledger-reading-writes-a-bare-wikilink`.
      **＋** The last change of the file of `lesson-ledger-reading-writes-a-bare-wikilink` is read by `git log -p -1` on its path.

      Then:
      It prints no `ref` line for `lesson-ledger-reading-writes-a-bare-wikilink`.
      **＋** The `## Root cause` and the field `root_cause` of `lesson-ledger-reading-writes-a-bare-wikilink` hold `[[slug]]` inside a code span, and the rest of their text as it stood.
      **－** The `## Trigger`, the status and the other fields of `lesson-ledger-reading-writes-a-bare-wikilink` do not change, and its `## History` changes only by the line the update appends.
  change: the Criterion written back word for word and the method read at the Retro of this session, so that the reading is taken before the close
```

```tasks
- [ ] update `estimate-sprint-plugin-lesson-root-cause-holds-no-bare-link`
- [ ] read `estimate-sprint-plugin-lesson-root-cause-holds-no-bare-link`
```

### Case 1095.2 — The graph of the links is gone, read now

> **given:**
> `estimate-sprint-plugin-link-graph-is-gone`: the check, set `pending` with a new `method` and a Criterion whose search leaves out `sprint.md`.
> **＋** `entity-link-graph` and `rule-link-graph-at-session-start`: the archived pages of the graph of the links and of its hook.
> **＋** `estimate-link-graph-prints-the-neighbours` and `estimate-link-graph-at-session-start-writes-the-file`: the archived checks of the graph.
> **＋** `rule-hook-registry`: the rule that `.claude/settings.json` is rendered from, with its `SessionStart` key.
> **＋** `.guppi/guppi/links.py` and `.guppi/links.md`: the removed module of the command and the file its hook wrote.
> **＋** `vault/wiki/`, `.claude/`, `.guppi/guppi/` and `.guppi/tests/`: the places the search of the Criterion covers, `log.md`, `brief.md` and `sprint.md` among the pages.
> **＋** `vault/wiki/decisions/`: the Decision pages, which the search of the Criterion leaves out.
> **＋** `rule-retro`: the rule that reads at Retro an Estimate the session updates.

> **when:**
> The librarian's run applies the `delete` of `entity-link-graph` and `rule-link-graph-at-session-start` and renders `.claude/settings.json` from `rule-hook-registry`, after the Work Mode that removes `.guppi/guppi/links.py`.

> **then:**
> No file `.guppi/links.md` stands, and no `SessionStart` hook of `.claude/settings.json` runs `guppi links --write`.
> **＋** `uv run --project .guppi guppi links` prints that the command is unknown and exits 2.
> **＋** `entity-link-graph`, `rule-link-graph-at-session-start`, `estimate-link-graph-prints-the-neighbours` and `estimate-link-graph-at-session-start-writes-the-file` stand in the archive, and no live page lists them in a field.
> **＋** No live page of `vault/wiki/`, no file of `.claude/` and no file of `.guppi/guppi/` or `.guppi/tests/` names `.guppi/links.md` or `guppi links`, or counts the graph of the links among the parts of GUPPI or of its harness, outside History lines, a `## Result`, a lesson, the pages under `vault/wiki/decisions/`, `log.md`, `brief.md`, `sprint.md` and `estimate-sprint-plugin-link-graph-is-gone`.
> **＋** `uv run --project .guppi guppi test` reports no failed test.

```then
update:
- slug: estimate-sprint-plugin-link-graph-is-gone
  set:
    status: pending
    method: 'by hand, at the Retro of the session that sets this method: the output of uv run --project .guppi guppi links entity-guppi, of git status, of uv run --project .guppi guppi test and of a Grep for links.md, guppi links and graph of the links over vault/wiki/, .claude/, .guppi/guppi/ and .guppi/tests/, and the SessionStart key of .claude/settings.json, read against the Criterion, the outputs in the estimate line'
  sections:
    Criterion: |-
      When:
      The librarian's run applies the `delete` of `entity-link-graph` and `rule-link-graph-at-session-start` and renders `.claude/settings.json` from `rule-hook-registry`, after the Work Mode that removes `.guppi/guppi/links.py`.

      Then:
      No file `.guppi/links.md` stands, and no `SessionStart` hook of `.claude/settings.json` runs `guppi links --write`.
      **＋** `uv run --project .guppi guppi links` prints that the command is unknown and exits 2.
      **＋** `entity-link-graph`, `rule-link-graph-at-session-start`, `estimate-link-graph-prints-the-neighbours` and `estimate-link-graph-at-session-start-writes-the-file` stand in the archive, and no live page lists them in a field.
      **＋** No live page of `vault/wiki/`, no file of `.claude/` and no file of `.guppi/guppi/` or `.guppi/tests/` names `.guppi/links.md` or `guppi links`, or counts the graph of the links among the parts of GUPPI or of its harness, outside History lines, a `## Result`, a lesson, the pages under `vault/wiki/decisions/`, `log.md`, `brief.md`, `sprint.md` and `estimate-sprint-plugin-link-graph-is-gone`.
      **＋** `uv run --project .guppi guppi test` reports no failed test.
  change: the search of the Criterion leaves out sprint.md, which renders the purpose of this check, the rest of the Criterion kept word for word, and the method read at the Retro of this session, so that the reading is taken before the close
```

```tasks
- [ ] update `estimate-sprint-plugin-link-graph-is-gone`
- [ ] read `estimate-sprint-plugin-link-graph-is-gone`
```

### Case 1095.3 — The skills name the main branch by its setting, read now

> **given:**
> `estimate-sprint-plugin-skills-name-the-main-branch-by-its-setting`: the check, set `pending` with a new `method` and a Criterion whose `When:` names the render it waits for.
> **＋** `rule-git-context`, `rule-skill-sprint-open` and `rule-skill-sprint-close`: rules whose Render and Purpose the check reads.
> **＋** `rule-work-mode` and `rule-where-to-stop`: rules whose Render and Purpose the check reads.
> **＋** `rule-guppi-config`: the rule whose Render sets the value of `main_branch`.
> **＋** `rule-morph`: the rule of the setup Case that may set another main branch.
> **＋** `rule-retro`: the rule that reads at Retro an Estimate the session updates.

> **when:**
> After the librarian's run that rendered the files of `rule-git-context`, `rule-skill-sprint-open`, `rule-skill-sprint-close`, `rule-work-mode` and `rule-where-to-stop` with `{{main_branch}}`, someone reads the `## Render` and the `## Purpose` of those rules, and the files that `guppi render` writes from them.

> **then:**
> Each place where those Renders name the main branch of the project, in prose or in a `git` or `gh` command, writes `{{main_branch}}`.
> **＋** The file each of them governs writes there the value of `main_branch` that the `## Render` of `rule-guppi-config` sets, and `uv run --project .guppi guppi render --check` exits 0.
> **＋** Step 4 of the Render of `rule-skill-sprint-open` says that, in a session that ratified the setup Case of `rule-morph`, the main branch of that step is the name that the `update` of `rule-guppi-config` of that Case sets, and that the step writes that name into the prompt of the opening Case beside the branch of `Branch:`.
> **＋** The paragraph of the Render of `rule-work-mode` on the branch and the fifth condition of `rule-where-to-stop` say that, where the Spec holds the setup Case of `rule-morph`, the main branch is the name that its `update` of `rule-guppi-config` sets.
> **＋** The `## Purpose` of `rule-git-context` and of `rule-work-mode` names the main branch in words, not as `main`.
> **－** The `gh` placeholders `{owner}` and `{repo}` of `rule-skill-sprint-close` stay as they are.

```then
update:
- slug: estimate-sprint-plugin-skills-name-the-main-branch-by-its-setting
  set:
    status: pending
    method: 'by hand, at the Retro of the session that sets this method: a Grep of the pages and the files the Criterion names for main and for {{main_branch}}, and the output of uv run --project .guppi guppi render --check, read against the Criterion, recorded in the estimate line'
  sections:
    Criterion: |-
      When:
      After the librarian's run that rendered the files of `rule-git-context`, `rule-skill-sprint-open`, `rule-skill-sprint-close`, `rule-work-mode` and `rule-where-to-stop` with `{{main_branch}}`, someone reads the `## Render` and the `## Purpose` of those rules, and the files that `guppi render` writes from them.

      Then:
      Each place where those Renders name the main branch of the project, in prose or in a `git` or `gh` command, writes `{{main_branch}}`.
      **＋** The file each of them governs writes there the value of `main_branch` that the `## Render` of `rule-guppi-config` sets, and `uv run --project .guppi guppi render --check` exits 0.
      **＋** Step 4 of the Render of `rule-skill-sprint-open` says that, in a session that ratified the setup Case of `rule-morph`, the main branch of that step is the name that the `update` of `rule-guppi-config` of that Case sets, and that the step writes that name into the prompt of the opening Case beside the branch of `Branch:`.
      **＋** The paragraph of the Render of `rule-work-mode` on the branch and the fifth condition of `rule-where-to-stop` say that, where the Spec holds the setup Case of `rule-morph`, the main branch is the name that its `update` of `rule-guppi-config` sets.
      **＋** The `## Purpose` of `rule-git-context` and of `rule-work-mode` names the main branch in words, not as `main`.
      **－** The `gh` placeholders `{owner}` and `{repo}` of `rule-skill-sprint-close` stay as they are.
  change: the When of the Criterion names the render it waits for, its Then kept word for word, and the method read at the Retro of this session, so that the reading is taken before the close
```

```tasks
- [ ] update `estimate-sprint-plugin-skills-name-the-main-branch-by-its-setting`
- [ ] read `estimate-sprint-plugin-skills-name-the-main-branch-by-its-setting`
```

### Case 1095.4 — The texts of the vault writers name the main branch, read now

> **given:**
> `estimate-sprint-plugin-vault-writer-texts-name-the-main-branch`: the check, set `pending` with a new `method` and a Criterion whose `When:` names the run it waits for.
> **＋** `rule-documentation`: the rule whose Render is `.claude/agents/librarian-guppi.md`.
> **＋** `rule-page-generation` and `rule-vault-layout`: rules whose Purpose the check reads.
> **＋** `entity-glossary`: the page whose rows `guppi glossary` writes into `vault/wiki/glossary.md`.
> **＋** `.claude/agents/librarian-guppi.md` and `vault/wiki/glossary.md`: the files the check reads.
> **＋** `rule-guppi-config`: the rule whose Render sets the value of `main_branch`.
> **＋** `rule-retro`: the rule that reads at Retro an Estimate the session updates.

> **when:**
> After the librarian's run that rendered `.claude/agents/librarian-guppi.md` from `rule-documentation` with `{{main_branch}}` and wrote `vault/wiki/glossary.md` from `entity-glossary`, someone reads the `## Render` of `rule-documentation`, the `## Purpose` of `rule-page-generation` and `rule-vault-layout`, the rows Librarian and Work Mode of `entity-glossary`, and the files `.claude/agents/librarian-guppi.md` and `vault/wiki/glossary.md`.

> **then:**
> The `## Render` of `rule-documentation` names the main branch as `{{main_branch}}` where it says what a merge into a branch writes, and `.claude/agents/librarian-guppi.md` writes there the value of `main_branch` that the `## Render` of `rule-guppi-config` sets.
> **＋** The `## Purpose` of `rule-page-generation` and of `rule-vault-layout` names the main branch in words, not as `main`, where it says what a merge into a branch writes.
> **＋** The rows Librarian and Work Mode of `entity-glossary` and of `vault/wiki/glossary.md` name the main branch in words, not as `main`.

```then
update:
- slug: estimate-sprint-plugin-vault-writer-texts-name-the-main-branch
  set:
    status: pending
    method: 'by hand, at the Retro of the session that sets this method: a Grep of the pages and the files the Criterion names for main and for {{main_branch}}, read against the Criterion, recorded in the estimate line'
  sections:
    Criterion: |-
      When:
      After the librarian's run that rendered `.claude/agents/librarian-guppi.md` from `rule-documentation` with `{{main_branch}}` and wrote `vault/wiki/glossary.md` from `entity-glossary`, someone reads the `## Render` of `rule-documentation`, the `## Purpose` of `rule-page-generation` and `rule-vault-layout`, the rows Librarian and Work Mode of `entity-glossary`, and the files `.claude/agents/librarian-guppi.md` and `vault/wiki/glossary.md`.

      Then:
      The `## Render` of `rule-documentation` names the main branch as `{{main_branch}}` where it says what a merge into a branch writes, and `.claude/agents/librarian-guppi.md` writes there the value of `main_branch` that the `## Render` of `rule-guppi-config` sets.
      **＋** The `## Purpose` of `rule-page-generation` and of `rule-vault-layout` names the main branch in words, not as `main`, where it says what a merge into a branch writes.
      **＋** The rows Librarian and Work Mode of `entity-glossary` and of `vault/wiki/glossary.md` name the main branch in words, not as `main`.
  change: the When of the Criterion names the run it waits for, its Then kept word for word, and the method read at the Retro of this session, so that the reading is taken before the close
```

```tasks
- [ ] update `estimate-sprint-plugin-vault-writer-texts-name-the-main-branch`
- [ ] read `estimate-sprint-plugin-vault-writer-texts-name-the-main-branch`
```

### Case 1095.5 — Done counts a one-off reading, read now

> **given:**
> `estimate-sprint-plugin-done-counts-a-one-off-reading`: the check, set `pending` with a new `method` and a Criterion whose `When:` names the run it waits for.
> **＋** `entity-sprint-plugin`: the sprint page whose Purpose the check reads.
> **＋** `rule-retro`: the rule that reads at Retro an Estimate the session updates.

> **when:**
> Someone reads the Purpose of `entity-sprint-plugin` after the librarian's run of session 2026-11-25/0816, which wrote there when a one-off Estimate is done.

> **then:**
> An Estimate of the page is done when it passes, one with `once: true` too.
> **＋** A one-off Estimate whose reading failed is not done, and it is worked on until one reading passes.
> **－** A failed reading of a one-off Estimate is not called done or kept as its record of done.

```then
update:
- slug: estimate-sprint-plugin-done-counts-a-one-off-reading
  set:
    status: pending
    method: 'by hand, at the Retro of the session that sets this method: the Purpose of vault/wiki/entities/entity-sprint-plugin.md read against the Criterion, in the estimate line'
  sections:
    Criterion: |-
      When:
      Someone reads the Purpose of `entity-sprint-plugin` after the librarian's run of session 2026-11-25/0816, which wrote there when a one-off Estimate is done.

      Then:
      An Estimate of the page is done when it passes, one with `once: true` too.
      **＋** A one-off Estimate whose reading failed is not done, and it is worked on until one reading passes.
      **－** A failed reading of a one-off Estimate is not called done or kept as its record of done.
  change: the When of the Criterion names the run it waits for, its Then kept word for word, and the method read at the Retro of this session, so that the reading is taken before the close
```

```tasks
- [ ] update `estimate-sprint-plugin-done-counts-a-one-off-reading`
- [ ] read `estimate-sprint-plugin-done-counts-a-one-off-reading`
```

### Case 1095.6 — A passed one-off Estimate is not read again, read now

> **given:**
> `estimate-sprint-plugin-passed-one-off-estimate-is-not-read-again`: the check, set `pending` with its Criterion written back and a new `method`.
> **＋** `vault/wiki/case-schema.md` and `vault/wiki/estimates/schema.yaml`: the form of a Case and the schema of an Estimate, which the check reads.
> **＋** `.claude/agents/case-guppi.md` and `.claude/skills/pre-spec/SKILL.md`: the agent that builds a Case and the skill of `/pre-spec`, which the check reads.
> **＋** `rule-case-protocol`, `rule-case-build`, `rule-prespec` and `rule-estimates-schema`: the rules those files are rendered from.
> **＋** `entity-sprint-plugin`: the sprint page whose `## Backlog` the check reads.
> **＋** `rule-retro`: the rule that reads at Retro an Estimate the session updates.

> **when:**
> The agent reads `vault/wiki/case-schema.md`, `.claude/agents/case-guppi.md`, `.claude/skills/pre-spec/SKILL.md` and `vault/wiki/estimates/schema.yaml` after the render of `rule-case-protocol`, `rule-case-build`, `rule-prespec` and `rule-estimates-schema`.

> **then:**
> `vault/wiki/case-schema.md` says that a later Case gives a passed Estimate with `once: true` no `update` and does not set it `pending`.
> **＋** `vault/wiki/case-schema.md` says that an Estimate with `once: true` that is `pending` or `failed` is updated as any other, and that a Case that needs the same state checked again creates a new one-off Estimate.
> **＋** `.claude/agents/case-guppi.md` says that a passed Estimate with `once: true` that the Case does not name is no contradiction.
> **＋** `.claude/skills/pre-spec/SKILL.md` says that a passed Estimate with `once: true` that the Case does not name is no finding.
> **＋** `vault/wiki/estimates/schema.yaml` says, in the description of the field `once`, that a passed one-off Estimate is not read again.
> **＋** The `## Backlog` of `entity-sprint-plugin` no longer asks whether a passed one-off Estimate is read again.
> **－** In `vault/wiki/case-schema.md`, `.claude/agents/case-guppi.md` and `.claude/skills/pre-spec/SKILL.md`, an Estimate without `once` whose Criterion speaks of what a Case changes still gets an `update` from that Case.

```then
update:
- slug: estimate-sprint-plugin-passed-one-off-estimate-is-not-read-again
  set:
    status: pending
    method: 'by hand, at the Retro of the session that sets this method: vault/wiki/case-schema.md, .claude/agents/case-guppi.md, .claude/skills/pre-spec/SKILL.md and vault/wiki/estimates/schema.yaml read against the Criterion, the sentences found in the estimate line'
  sections:
    Criterion: |-
      When:
      The agent reads `vault/wiki/case-schema.md`, `.claude/agents/case-guppi.md`, `.claude/skills/pre-spec/SKILL.md` and `vault/wiki/estimates/schema.yaml` after the render of `rule-case-protocol`, `rule-case-build`, `rule-prespec` and `rule-estimates-schema`.

      Then:
      `vault/wiki/case-schema.md` says that a later Case gives a passed Estimate with `once: true` no `update` and does not set it `pending`.
      **＋** `vault/wiki/case-schema.md` says that an Estimate with `once: true` that is `pending` or `failed` is updated as any other, and that a Case that needs the same state checked again creates a new one-off Estimate.
      **＋** `.claude/agents/case-guppi.md` says that a passed Estimate with `once: true` that the Case does not name is no contradiction.
      **＋** `.claude/skills/pre-spec/SKILL.md` says that a passed Estimate with `once: true` that the Case does not name is no finding.
      **＋** `vault/wiki/estimates/schema.yaml` says, in the description of the field `once`, that a passed one-off Estimate is not read again.
      **＋** The `## Backlog` of `entity-sprint-plugin` no longer asks whether a passed one-off Estimate is read again.
      **－** In `vault/wiki/case-schema.md`, `.claude/agents/case-guppi.md` and `.claude/skills/pre-spec/SKILL.md`, an Estimate without `once` whose Criterion speaks of what a Case changes still gets an `update` from that Case.
  change: the Criterion written back word for word and the method read at the Retro of this session, so that the reading is taken before the close
```

```tasks
- [ ] update `estimate-sprint-plugin-passed-one-off-estimate-is-not-read-again`
- [ ] read `estimate-sprint-plugin-passed-one-off-estimate-is-not-read-again`
```

---
type: estimate
kind: QA
status: passed
target: "[[rule-clean-branch]]"
purpose: Whether a test of guppi test fails on a page that the clean version takes and that writes main as the fixed name of a branch, but for the name taken when no name is set and the value of the key in the Render of rule-guppi-config, and finds none once the pages of this change are applied
method: "uv run --project .guppi pytest .guppi/tests/test_ship.py -k fixed_main; by hand, after the librarian's run of the session that sets this method: the same command, recorded in the estimate line"
checked: 2026-11-28
origin: raw/2026-11-28/1722/ledger.md#case-1098.8
sprint: plugin
created: 2026-11-28
tags: [plugin, git, ci]
---

## Criterion

When:
`uv run --project .guppi guppi test` runs the tests of `.guppi/tests/test_ship.py` over the working tree of the repository of GUPPI.

Then:
A test reads each page that `plan` of `.guppi/guppi/ship.py` takes into the clean version: the `purpose` and the `method` of each, and each section but `## Result` and `## History`.
**＋** It fails, and names the page and the line, on each place that writes `main` as the name of a branch: `main` in a code span of its own, `-b main`, `--base main`, `origin/main`, `commits/main`, `switch main`, or `main` in double quotes.
**＋** It passes `main` in a code span of its own followed by the word `where`, the name taken when no name is set, and the line `main_branch = "main"` of the `## Render` of `rule-guppi-config`.
**＋** Until the librarian's run that applies the pages of this change, it passes by each page that this change rewords while the `## History` of that page holds no line with the words `the main branch by its setting`.
**＋** After that run, `rule-default-mode`, `rule-skill-hi`, `rule-guppi-config`, `rule-lessons-schema` and the shipped Estimates name the main branch in words, by `<main>` or by the key `main_branch`, and the test finds no such place.
**－** The files that `guppi render` writes from those pages are not read, since in the repository of GUPPI they write `main` from `{{main_branch}}`.

## Result

2026-11-28, `uv run --project .guppi pytest .guppi/tests/test_ship.py -k fixed_main` after the librarian's run of session 1722: 2 passed, 83 deselected, exit 0; the ten reworded pages each hold the History line `the main branch by its setting` (brief of 1722), so none is passed by and the test finds no place that writes `main` as a fixed branch name

## History

- 2026-11-28 created · [[decision-case-1098.8]]
- 2026-11-28 status: pending → passed · raw/2026-11-28/2034/ledger.md#L1

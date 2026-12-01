---
type: estimate
kind: QA
status: passed
target: "[[rule-clean-branch]]"
purpose: Whether guppi lint over the clean version of this repository, after its own guppi render --sync, run as a project that installs GUPPI runs both, prints no line, the emptied children of a MOC and the reading by hand on rule-plan-mode included, with no line passed over
method: uv run --project .guppi pytest .guppi/tests/test_ship.py -k own_lint
checked: 2026-11-30
origin: raw/2026-11-30/0009/ledger.md#case-1112
sprint: plugin
created: 2026-11-30
tags: [ci, plugin]
---

## Criterion

When:
The test `test_own_lint_passes_over_the_copy` of `.guppi/tests/test_ship.py` builds the clean version of this repository from its working tree by `guppi ship` of `.guppi/guppi/ship.py` into an empty temporary folder, runs in it the `guppi render --sync` of that clean version, as the `SessionStart` hook of a project that installs GUPPI runs it, and then the `guppi lint` of that clean version, with no module of the command `ship`, as such a project runs it.

Then:
The test fails on each line that `guppi lint` prints over the clean version, and on each line that the render prints on stderr.
**＋** The render writes `guppi.toml` from the Render of `rule-guppi-config` of the clean version, so lint finds the file that page governs.
**＋** On a page whose `children` names only pages that stay in this repository, such as a MOC, `guppi ship` writes `children` as an empty list, so lint finds the field that the schema of its category requires on a MOC.
**＋** The `method` of `estimate-plan-mode-verified` names `pytest` with the test files of its pipeline and no `make` target, so the clean version writes it beside `estimate-plan-mode-names-its-estimates`.
**＋** The reading by hand of `estimate-plan-mode-verified` reads the Spec of a session at its Retro and no transcript of a session.
**＋** `guppi lint` over the clean version gives no `method` finding on `estimate-plan-mode-names-its-estimates`.
**－** The test passes over no line that `guppi lint` prints, whatever the `method` of `estimate-plan-mode-verified` in the working tree names.
**－** `estimate-plan-mode-verified` keeps its status `passed` and its Criterion.

## Result

2026-11-30, uv run --project .guppi pytest .guppi/tests/test_ship.py -k own_lint; 1 passed, 85 deselected, after WAITING_LINT_LINE and its filter were removed (commit b43dcc4b), so the test asserts that guppi lint over the clean version prints no line

## History

- 2026-11-30 created · [[decision-case-1112]]
- 2026-11-30 status: pending → passed · raw/2026-11-30/1154/ledger.md#L1
- 2026-11-30 updated: the Criterion replaced whole — the test passes over no lint line, the exception for the old method of estimate-plan-mode-verified removed; purpose and method set anew · [[decision-case-1114]]
- 2026-11-30 status: pending → passed · raw/2026-11-30/1154/ledger.md#L13

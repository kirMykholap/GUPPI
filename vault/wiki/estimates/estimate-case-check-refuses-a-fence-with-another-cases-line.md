---
type: estimate
kind: QA
status: passed
target: "[[rule-case-check]]"
purpose: Whether the Stop check refuses a shown Case whose ratification fence holds a ledger line of a Case that is neither that Case nor one of its sub-cases, and still reads a fence of its sub-cases as their showing
method: uv run --project .guppi pytest .guppi/tests/test_casecheck.py -k "line_of_another_case or stop_list"
origin: raw/2026-11-30/1154/ledger.md#case-1117
sprint: plugin
created: 2026-11-30
tags: [hooks, harness, workflow]
---

## Criterion

When:
`Stop` fires after a reply of the main agent that shows a Case under `## Case N —` with at least one of its sections, and the fence of its `ratification` holds a ledger line that names a Case that is neither N nor one of its sub-cases, as `.guppi/guppi/casecheck.py` reads it.

Then:
The check compares Case N whole with the Case N that `case-guppi` stored, its `ratification` included, so the line of the other Case is a difference and the reply exits 2 with a reason that names Case N.
**＋** A fence under the heading of Case N whose lines name only N and its sub-cases is read as before, as the showing of each sub-case it names.
**＋** The Spec hook `.guppi/guppi/ratified.py` reads a showing by the same `showings` of `.guppi/guppi/casecheck.py`, so at ratification such a fence is no list showing either.
**－** The other Case that the stray line names is still compared under its own heading, as before.

## Result

2026-11-30, uv run --project .guppi pytest .guppi/tests/test_casecheck.py -k "line_of_another_case or stop_list"; 6 passed, 252 deselected; with the change of casecheck.py stashed the new test failed (1 failed), so it tests the fix; guppi test 2104 passed, 6 skipped, 2 deselected

## History

- 2026-11-30 created · [[decision-case-1117]]
- 2026-11-30 status: pending → passed · raw/2026-11-30/1154/ledger.md#L15

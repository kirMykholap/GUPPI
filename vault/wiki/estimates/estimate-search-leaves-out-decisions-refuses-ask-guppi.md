---
type: estimate
kind: QA
status: passed
target: "[[rule-search-leaves-out-decisions]]"
purpose: Whether the PreToolUse hook grepguard refuses a Read of a Decision page and a Grep inside vault/wiki/decisions/ made by ask-guppi, and leaves the same calls of every other agent unchanged
method: uv run --project .guppi pytest .guppi/tests/test_grepguard.py
checked: 2026-11-30
origin: raw/2026-10-30/0304/ledger.md#case-925.1
sprint: plugin
created: 2026-10-30
tags: [hooks, harness, session]
---

## Criterion

When:
`ask-guppi` calls Read with a `file_path` under `vault/wiki/decisions/`, or Grep with a `path` that is `vault/wiki/decisions/` or lies in it, and `uv run --project .guppi guppi grepguard` of `.guppi/guppi/grepguard.py`, registered on `PreToolUse` of `Read` and of `Grep` in `.claude/settings.json`, reads the call with `agent_type` `ask-guppi`.

Then:
The hook refuses the call by `permissionDecision: deny`, with a reason that names the path and `rule-search-leaves-out-decisions`, and exits 0; the call does not run.
**＋** The same Read or Grep by the main agent, by `case-guppi` or by the librarian passes unchanged.
**－** No Glob of `ask-guppi` is refused for printing the path of a Decision page: a path is no text of the page.
**－** What the hook does with a Glob or a Grep of `ask-guppi` that reaches `vault/archive/`, the exclusion of the archive included, is outside this promise: `estimate-ask-keeps-its-searches-off-the-archive` reads it.

## Result

2026-11-30, uv run --project .guppi pytest -q .guppi/tests/test_grepguard.py: 69 passed, on the Criterion of Case 1118.3 in vault/raw/2026-11-30/1355/spec.md: a Read of ask-guppi of a Decision page (absolute and relative) and a Grep of ask-guppi on vault/wiki/decisions/ or a file in it are refused with a reason naming the path and rule-search-leaves-out-decisions, exit 0; the same calls of case-guppi, the librarian and a payload with no agent_type pass unchanged; the Glob vault/wiki/decisions/*.md of ask-guppi, which prints Decision paths, passes unchanged

## History

- 2026-10-30 created · [[decision-case-925.1]]
- 2026-10-30 deferred · [[decision-case-936]]
- 2026-10-31 defer by decision-case-936 superseded · [[decision-case-954.1]]
- 2026-10-31 updated: the Criterion written back unchanged; the method reads the refusal from a deliberate start of ask-guppi after the render of the hook trial; the defer retired (case 954.1) · [[decision-case-954.1]]
- 2026-10-31 status: pending → passed · raw/2026-10-31/0431/ledger.md#L36
- 2026-11-30 updated: the Criterion replaced whole — no Glob of ask-guppi is refused for printing the path of a Decision page, and the archive guard of ask-guppi is read by estimate-ask-keeps-its-searches-off-the-archive; the method drops the trial by ask-guppi · [[decision-case-1118.3]]
- 2026-11-30 status: pending → passed · raw/2026-11-30/1355/ledger.md#L15

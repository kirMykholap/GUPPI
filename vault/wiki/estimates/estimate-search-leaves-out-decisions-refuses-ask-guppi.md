---
type: estimate
kind: QA
status: passed
target: "[[rule-search-leaves-out-decisions]]"
purpose: Whether the PreToolUse hook grepguard refuses a Read of a Decision page and a Grep inside vault/wiki/decisions/ made by ask-guppi, and leaves the same calls of every other agent unchanged
method: uv run --project .guppi pytest .guppi/tests/test_grepguard.py
checked: 2026-11-30
origin: guppi
sprint: guppi
created: 2026-12-01
tags: [hooks, harness, session]
core: true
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

2026-11-30, passed in the repository of GUPPI.

## History

- 2026-12-01 shipped with GUPPI

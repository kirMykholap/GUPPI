---
type: estimate
kind: QA
status: passed
target: "[[rule-ask]]"
purpose: Whether the PreToolUse hook grepguard refuses a Glob of ask-guppi that can reach vault/archive/ by less than one whole file name and a Grep of ask-guppi inside vault/archive/, leaves the archive out of a Grep of ask-guppi over a folder that holds it, and leaves the same calls of every other agent without a refusal or an archive exclusion
method: uv run --project .guppi pytest .guppi/tests/test_grepguard.py
origin: guppi
sprint: guppi
created: 2026-12-01
tags: [harness, hooks, prespec]
core: true
---

## Criterion

When:
An agent calls Glob or Grep, and `uv run --project .guppi guppi grepguard` of `.guppi/guppi/grepguard.py`, registered on `PreToolUse` of `Glob` and of `Grep` in `.claude/settings.json`, reads the call with its `agent_type`.

Then:
A Glob of `ask-guppi` whose folder and pattern can reach `vault/archive/` is refused by `permissionDecision: deny`, with a reason that names `rule-ask` and the form of a check by slug, unless the last part of its pattern is one whole file name with no wildcard.
**＋** A Glob of `ask-guppi` whose last part is one whole file name passes unchanged, and so does a Glob of `ask-guppi` that cannot reach `vault/archive/`.
**＋** A Grep of `ask-guppi` whose `path` is `vault/archive/` or lies in it is refused by `permissionDecision: deny`, with a reason that names `rule-ask`.
**＋** A Grep of `ask-guppi` over a folder that holds `vault/archive/` runs with an exclusion of the archive in its `glob`, just before the Decision exclusion that ends it.
**＋** A Grep of `ask-guppi` over a folder that neither holds nor lies in `vault/archive/` or the Decision pages, such as a folder of the code, passes unchanged.
**－** A Glob or a Grep of another agent, `case-guppi` and the librarian included, gets no refusal and no exclusion of the archive.
**－** A Read of `ask-guppi` of a page under `vault/archive/` is not judged by this guard.

## Result

2026-11-30, passed in the repository of GUPPI.

## History

- 2026-12-01 shipped with GUPPI

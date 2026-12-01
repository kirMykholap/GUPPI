---
type: estimate
kind: QA
status: passed
target: "[[rule-ask]]"
purpose: Whether the PreToolUse hook grepguard refuses a Glob of ask-guppi that can reach vault/archive/ by less than one whole file name and a Grep of ask-guppi inside vault/archive/, leaves the archive out of a Grep of ask-guppi over a folder that holds it, and leaves the same calls of every other agent without a refusal or an archive exclusion
method: uv run --project .guppi pytest .guppi/tests/test_grepguard.py
origin: raw/2026-11-30/1355/ledger.md#case-1118.1
sprint: plugin
created: 2026-11-30
tags: [harness, hooks, prespec]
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

2026-11-30, uv run --project .guppi pytest -q .guppi/tests/test_grepguard.py: 69 passed; on the Criterion of Case 1118.1 in vault/raw/2026-11-30/1355/spec.md: Globs of ask-guppi vault/**/*cart*, **/*cart* from the root, *cart* with the path vault/archive, vault or none, vault/*/x*.md, an absolute vault/**/*cart* and vault/{wiki,archive}/**/*cart* are refused with a reason naming rule-ask and vault/archive/**/<slug>.md; vault/archive/**/rule-x.md, vault/**/rule-x.md, vault/wiki/**/*cart*, *cart* with the path vault/wiki, vault/wiki/decisions/*.md, vault/raw/**/* and vault/{wiki,raw}/**/*cart* pass unchanged; a Grep of ask-guppi in vault/archive or on a file in it is refused; over the root or vault its glob ends !**/archive/** !**/decisions/**, *.md !**/decisions/** becomes *.md !**/archive/** !**/decisions/**; a Grep with the path guppi or vault/raw passes unchanged; the same Globs and Greps of case-guppi, the librarian and a payload with no agent_type get no refusal and no archive exclusion; a Read of ask-guppi in the archive passes unchanged

## History

- 2026-11-30 created · [[decision-case-1118.1]]
- 2026-11-30 status: pending → passed · raw/2026-11-30/1355/ledger.md#L13

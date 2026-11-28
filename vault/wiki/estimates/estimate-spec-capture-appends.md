---
type: estimate
kind: QA
status: passed
target: "[[rule-spec-capture]]"
method: "pytest in .guppi/tests/test_spec.py with piped payloads against a temp vault; by hand, after the approval of a plan in a later session: the spec.md of that session read against the Criterion"
checked: 2026-11-28
origin: guppi
sprint: guppi
created: 2026-11-28
tags: [session, hooks, harness, workflow]
core: true
---

## Criterion

When:
`ExitPlanMode` is approved, and `uv run --project .guppi guppi spec` of `.guppi/guppi/spec.py` runs on its `PostToolUse` with the plan in `tool_response.plan`.

Then:
In a session with a `hi`, `raw/<hi date>/<hi HHMM>/spec.md` gets, once, even when the hook runs twice: a `---` separator when the file has content, the stamp `<!-- approved HH:MM:SS · session xxxxxxxx -->`, the plan text — its title line and its map — and then the text of the Cases file `<plan stem>.cases.md` beside the plan file that `plan_path` of `.guppi/guppi/ledger.py` finds, the two joined by `with_cases` of the same module.
**＋** The map of the new document is then rebuilt from its Cases by `rebuild_spec_maps` of `.guppi/guppi/ratified.py`, so the line that opens it says that each box copies the box of its task line below.
**＋** With no Cases file beside the plan file, the plan text alone is appended.
**＋** A second approval of the same session appends under `---` and its stamp.
**＋** The hook changes nothing that stands in the file: earlier documents, the sections the `Stop` hook of `rule-spec-write` wrote and a `## Deferred` section stay as they are, and `uv run --project .guppi guppi materialize` reads their Cases.
**－** Without a `hi` the hook exits 2 naming the session, and the file is untouched.
**－** The payload of another tool writes nothing: exit 0.

## Result

2026-11-28, passed in the repository of GUPPI.

## History

- 2026-11-28 shipped with GUPPI

---
type: estimate
kind: QA
status: passed
target: "[[rule-spec-capture]]"
method: "pytest in .guppi/tests/test_spec.py with piped payloads against a temp vault; by hand, after the approval of a plan in a later session: the spec.md of that session read against the Criterion"
checked: 2026-11-28
origin: raw/2026-09-09/ledger.md#case-20
sprint: migration
created: 2026-09-09
tags: [session, hooks, harness, workflow]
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

2026-11-28, `vault/raw/2026-11-28/0041/spec.md` of this session read against the Criterion after the approval of its plan by `ExitPlanMode` at 01:14:12: line 1 the one stamp `<!-- approved 01:14:12 · session 1118623f -->` (no `---`, the file had no content), line 3 the title line of the plan, line 7 the map rebuilt with "each box copies the box of its task line below", then `## Case 1090` from the Cases file `velvety-discovering-flask-of-1118623f-1ce5-4584-b265-f4355281dea9.cases.md` beside the plan file; `## Case 1091`, ratified in Work Mode, written below it by the `Stop` hook, the earlier text left as it stood

## History

- 2026-09-09 created · raw/2026-09-09/ledger.md#case-20
- 2026-09-10 status: pending → passed · raw/2026-09-10/ledger.md#L77
- 2026-09-11 updated: the Retro section survives a later approval; pending until the live reading · [[decision-case-57]]
- 2026-09-12 status: pending → passed · raw/2026-09-12/ledger.md#L34
- 2026-09-12 updated: the Deferred heading (cases 59.5, 66) · [[decision-case-66]]
- 2026-09-12 criterion: case 73.2 added · [[decision-case-73.2]]
- 2026-09-14 status: pending → passed · raw/2026-09-14/1029/ledger.md#L37
- 2026-09-26 updated: the Criterion replaced whole — the Stop hook of rule-spec-write, not the agent, writes the sections the append leaves (case 441.10) · [[decision-case-441.10]]
- 2026-09-27 status: pending → passed · raw/2026-09-27/1819/ledger.md#L35
- 2026-10-15 reworded: `uv run guppi` → `uv run --project .guppi guppi` · [[decision-case-819.1]]
- 2026-10-15 reworded: `tests/` → `.guppi/tests/` · [[decision-case-819.1]]
- 2026-10-26 updated: the part by hand of the method names its moment by its kind · [[decision-case-881.25]]
- 2026-11-28 updated: the Criterion replaced whole — the map of the plan and then its Cases file are appended · [[decision-case-1087.12]]
- 2026-11-28 status: pending → passed · raw/2026-11-28/0041/ledger.md#L6

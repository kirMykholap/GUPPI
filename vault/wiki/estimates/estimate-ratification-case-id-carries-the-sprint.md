---
type: estimate
kind: QA
status: passed
target: "[[rule-ratification]]"
purpose: Whether every reader of a Case id takes an id that carries its sprint and a plain id alike, and guppi caseid --next --session <stamp> prints and holds the next id of the open sprint, which the main agent runs only for the id of a new top-level Case and never to check an id, and prints no id without --session or without the plan file of the session
method: "uv run --project .guppi pytest .guppi/tests/test_caseid.py; by hand, after the librarian's run of the session that replaces this Criterion: the Render of rule-orchestration in vault/wiki/orchestration.md and the Render of rule-ratification in vault/wiki/ratification.md read against the Criterion"
checked: 2026-11-29
origin: raw/2026-10-12/2349/ledger.md#case-788.2
sprint: plugin
created: 2026-10-12
tags: [ledger, harness, session]
---

## Criterion

When:
`.guppi/guppi/casecheck.py`, `.guppi/guppi/ratified.py`, `.guppi/guppi/lint.py`, `.guppi/guppi/gate.py` or `.guppi/guppi/materialize.py` reads a Case id in a ledger line, a heading of a Case file, a file name `case-<id>.md` or an `origin`.
**＋** The main agent, with `vault/wiki/orchestration.md` rendered from `rule-orchestration`, runs `uv run --project .guppi guppi caseid --next --session <stamp>`, `<stamp>` the stamp of the `hi:` line of its session, before it dispatches a new top-level Case.
**＋** Or `uv run --project .guppi guppi caseid --next` runs without `--session`, or with a stamp whose session has no plan file.

Then:
A Case id of a sprint that keeps no plain ids is the sprint id, a hyphen and the number of the Case in that sprint, from 1, with a dot for each sub-case level, such as `kir-plugin-12.1`, and its Case file is `case-<id>.md` of its top-level Case (sprint ids came in with case 788.2).
**＋** The readers read a Case id through `.guppi/guppi/caseid.py`, which takes both forms and reads the sprint id as the text before the last hyphen ahead of the number.
**＋** A sprint whose live page `vault/wiki/entities/entity-sprint-<id>.md` has an `origin` that names a Case with no sprint part keeps plain ids to its close; `.guppi/guppi/caseid.py` reads that `origin` by `ORIGIN_CASE` of `.guppi/guppi/lint.py` and its Case id by `parse`, and holds no list of the names of sprints (as set in case 1102).
**＋** The main agent creates the plan file of its session with its title line before its first run of the command.
**＋** `uv run --project .guppi guppi caseid --next --session <stamp>` takes the open sprint from the `create` decision line of a sprint page in `raw/<date>/<hi HHMM>/ledger.md` of the session of that stamp, else from the first heading of `vault/wiki/sprint.md`, and prints the next id of that sprint.
**＋** It holds the id it prints in `<plan>.checked.json` of the plan file of that session, under that id, with no `agent_id` and no text, so that the next run prints the id after it.
**＋** The main agent dispatches each new top-level Case with the id that the command printed, but the opening Case of a sprint, whose id `/sprint-open` sets.
**－** A sprint with no live page, or whose page has an `origin` that names a Case with a sprint part or names no Case, keeps no plain ids.
**－** The main agent runs the command only to get the id of a new top-level Case, once for each Case, and never to check an id or what the store holds, since each run holds a new id.
**－** Without `--session` the command prints no id: it prints its usage error and exits 2.
**－** With a stamp whose session has no plan file, the command prints no id, holds nothing, prints one line on stderr and exits 1.
**－** An id with no sprint part, such as `785.1`, stays as it is, and no page, file or citation is renamed.

## Result

2026-11-29, /hi of session 0238, uv run --project .guppi pytest .guppi/tests/test_caseid.py, then vault/wiki/orchestration.md and vault/wiki/ratification.md read against the Criterion after the librarian's run of session 2135: 25 passed; ratification.md gives the sprint id form such as case kir-plugin-12.1, plain ids kept to the close by a sprint whose live page entity-sprint-<id> has an origin naming a Case with no sprint part (cases 788.2, 1102), no PLAIN_SPRINTS, every reader taking both forms, no id renamed, and caseid --next --session printing no id without --session or the plan file; orchestration.md has the plan file created with its title line before the first run, the command run only for the id of a new top-level Case, once each, never to check an id, and the opening Case's id set by /sprint-open

## History

- 2026-10-13 created · [[decision-case-788.2]]
- 2026-10-13 status: pending → passed · raw/2026-10-12/2349/ledger.md#L48
- 2026-10-14 updated: the Criterion replaced whole — guppi caseid --next takes --session with the stamp of the hi: line, and prints no id without it or without the plan file of the session · [[decision-case-812.1]]
- 2026-10-14 status: pending → passed · raw/2026-10-14/0232/ledger.md#L12
- 2026-10-14 updated: the Criterion replaced whole — the main agent runs guppi caseid --next only for the id of a new top-level Case, never to check an id · [[decision-case-813]]
- 2026-10-14 status: pending → passed · raw/2026-10-14/1536/ledger.md#L8
- 2026-10-15 reworded: `uv run guppi` → `uv run --project .guppi guppi` · [[decision-case-819.1]]
- 2026-10-15 reworded: `uv run pytest` → `uv run --project .guppi pytest` · [[decision-case-819.1]]
- 2026-10-15 reworded: `guppi/` → `.guppi/guppi/` · [[decision-case-819.1]]
- 2026-10-15 reworded: `tests/` → `.guppi/tests/` · [[decision-case-819.1]]
- 2026-10-15 updated: the Criterion replaced whole — its pointers stand in brackets; the method reads the live Renders · [[decision-case-823.5]]
- 2026-10-15 status: pending → passed · raw/2026-10-15/1959/ledger.md#L69
- 2026-10-17 updated: the method reads the Renders where they live, with no past moment · [[decision-case-875]]
- 2026-10-17 updated: the Criterion replaced whole — the sprints with plain ids named by the fixed list PLAIN_SPRINTS, not as migration and plugin, the pointers kept in brackets · [[decision-case-880.15]]
- 2026-10-17 status: pending → passed · raw/2026-10-17/1805/ledger.md#L72
- 2026-10-30 updated: the Criterion replaced whole — a sentence states that, in the repository of GUPPI, PLAIN_SPRINTS names the sprints opened before sprint ids came in · [[decision-case-922]]
- 2026-10-30 status: pending → passed · raw/2026-10-30/0304/ledger.md#L37
- 2026-11-29 updated: the Criterion replaced whole — a sprint keeps plain ids by the origin of its live page, not by the list PLAIN_SPRINTS; the reading of the Renders waits for the librarian's run · [[decision-case-1102]]
- 2026-11-29 status: pending → passed · raw/2026-11-29/0238/ledger.md#L1

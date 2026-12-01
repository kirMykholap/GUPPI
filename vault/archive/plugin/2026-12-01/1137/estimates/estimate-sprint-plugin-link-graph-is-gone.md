---
type: estimate
kind: QA
status: archived
target: "[[entity-sprint-plugin]]"
purpose: Whether, after the librarian's run that deletes the graph of links, no .guppi/links.md, no command guppi links and no SessionStart hook for it stand, its pages and Estimates are archived, no live text names them and the tests pass
method: "by hand, at the Retro of the session that sets this method: the output of uv run --project .guppi guppi links entity-guppi, of git status, of uv run --project .guppi guppi test and of a Grep for links.md, guppi links and graph of the links over vault/wiki/, .claude/, .guppi/guppi/ and .guppi/tests/, and the SessionStart key of .claude/settings.json, read against the Criterion, the outputs in the estimate line"
checked: 2026-11-28
origin: raw/2026-11-02/0039/ledger.md#case-999.1
sprint: plugin
created: 2026-11-02
tags: [sprint, harness]
once: true
---

## Criterion

When:
The librarian's run applies the `delete` of `entity-link-graph` and `rule-link-graph-at-session-start` and renders `.claude/settings.json` from `rule-hook-registry`, after the Work Mode that removes `.guppi/guppi/links.py`.

Then:
No file `.guppi/links.md` stands, and no `SessionStart` hook of `.claude/settings.json` runs `guppi links --write`.
**＋** `uv run --project .guppi guppi links` prints that the command is unknown and exits 2.
**＋** `entity-link-graph`, `rule-link-graph-at-session-start`, `estimate-link-graph-prints-the-neighbours` and `estimate-link-graph-at-session-start-writes-the-file` stand in the archive, and no live page lists them in a field.
**＋** No live page of `vault/wiki/`, no file of `.claude/` and no file of `.guppi/guppi/` or `.guppi/tests/` names `.guppi/links.md` or `guppi links`, or counts the graph of the links among the parts of GUPPI or of its harness, outside History lines, a `## Result`, a lesson, the pages under `vault/wiki/decisions/`, `log.md`, `brief.md`, `sprint.md` and `estimate-sprint-plugin-link-graph-is-gone`.
**＋** `uv run --project .guppi guppi test` reports no failed test.

## Result

2026-11-28, Retro of session 1134: `uv run --project .guppi guppi links entity-guppi` printed "guppi: unknown command 'links'", exit 2; `.guppi/links.md` does not stand (ls) and git status names no such file; the SessionStart key of .claude/settings.json holds `guppi event session-start`, `guppi render --sync` and `guppi recall`, no `guppi links`; entity-link-graph, rule-link-graph-at-session-start, estimate-link-graph-prints-the-neighbours and estimate-link-graph-at-session-start-writes-the-file stand under vault/archive/plugin/2026-11-02/0039/ and none under vault/wiki/; a Grep for `links\.md|guppi links|graph of the links|link-graph` over vault/wiki/, .claude/, .guppi/guppi/ and .guppi/tests/ printed hits only in History lines (entity-guppi, entity-sprint-plugin, rule-case-build, rule-harness, rule-hook-registry, estimate-case-build-searches-the-names-of-what-it-changes), a `## Result` (estimate-case-build-reads-the-readers-of-a-changed-step, estimate-materialize-lifts-a-create-value-by-the-schema, estimate-sprint-plugin-check-finds-no-bare-slug-link), a lesson, log.md, brief.md, sprint.md, this Estimate, and slugs of the archived pages in the purpose and Criterion of estimate-sprint-plugin-check-finds-no-bare-slug-link and in the purpose line of entity-sprint-plugin, none of which names `.guppi/links.md` or `guppi links`; `uv run --project .guppi guppi test` 2082 passed, 6 skipped, 2 deselected

## History

- 2026-11-02 created · [[decision-case-999.1]]
- 2026-11-28 updated: the search of the Criterion leaves out sprint.md, which renders the purpose of this check, the rest of the Criterion kept word for word, and the method read at the Retro of this session, so that the reading is taken before the close · [[decision-case-1095.2]]
- 2026-11-28 status: pending → passed · raw/2026-11-28/1134/ledger.md#L18
- 2026-12-01 status: passed → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

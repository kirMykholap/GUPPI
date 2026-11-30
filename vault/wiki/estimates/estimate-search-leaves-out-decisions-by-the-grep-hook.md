---
type: estimate
kind: QA
status: passed
target: "[[rule-search-leaves-out-decisions]]"
purpose: Whether every Grep over vault/wiki/ or a folder that holds it runs with !**/decisions/** at the end of its glob, added by the PreToolUse hook, and prints nothing under vault/wiki/decisions/
method: uv run --project .guppi pytest .guppi/tests/test_grepguard.py, then by hand in Work Mode a Grep over vault/wiki/ with no glob in the main agent, whether it prints a file under vault/wiki/decisions/, recorded in the estimate line
checked: 2026-11-30
origin: raw/2026-10-05/1616/ledger.md#case-664.1
sprint: migration
created: 2026-10-05
tags: [hooks, harness, session]
---

## Criterion

When:
The main agent or any subagent calls Grep, and `uv run --project .guppi guppi grepguard` of `.guppi/guppi/grepguard.py`, registered on `PreToolUse` of `Grep` in `.claude/settings.json`, reads the call.

Then:
When the searched folder — the `path` of the call, or the working directory when the call has none — is a folder that holds `vault/wiki/decisions/`, the hook returns the call by `updatedInput` with `!**/decisions/**` at the end of its `glob`, after a space when the `glob` holds another filter, and with no permission decision.
**＋** A `glob` that already ends with `!**/decisions/**` gets no second one at its end; one that holds it elsewhere gets it again at the end.
**＋** The Grep then prints no line and no path of a file under `vault/wiki/decisions/`.
**＋** A call of the librarian is changed in the same way as a call of any other agent.
**－** A Grep of an agent other than `ask-guppi` whose `path` is `vault/wiki/decisions/` or lies in it passes unchanged: an agent greps there only for a reason of its frame.
**－** A Grep whose `path` is one file outside `vault/wiki/decisions/`, or a folder that does not hold `vault/wiki/decisions/`, gets no Decision exclusion.
**－** The hook refuses no call, a Read of any agent included, but a Read or a Grep of `ask-guppi` on a Decision page and a Glob or a Grep of `ask-guppi` that reaches the archive; a payload it cannot read or an error lets the call pass unchanged, with one line on stderr for an error.

## Result

2026-11-30, uv run --project .guppi pytest -q .guppi/tests/test_grepguard.py: 69 passed, on the Criterion of Case 1118.2 in vault/raw/2026-11-30/1355/spec.md (the exclusion at the end of the glob after a space, no second one at an end that holds it, again at the end when it stands elsewhere, the librarian changed as any agent, a Grep of another agent in vault/wiki/decisions/ unchanged, one file or a folder that does not hold the Decision pages gets no Decision exclusion, no refusal but those of ask-guppi on a Decision page or the archive, a Read of case-guppi, the librarian or no agent_type outside the Decision pages unchanged, an unreadable payload and an error pass); then by hand in Work Mode in the main agent a Grep ^type: decision over vault/wiki/ with no glob, count mode: one match, vault/wiki/rules/rule-decisions-schema.md, no file under vault/wiki/decisions/

## History

- 2026-10-05 created · [[decision-case-664.1]]
- 2026-10-05 status: pending → passed · raw/2026-10-05/1831/ledger.md#L4
- 2026-10-15 reworded: `uv run guppi` → `uv run --project .guppi guppi` · [[decision-case-819.1]]
- 2026-10-15 reworded: `uv run pytest` → `uv run --project .guppi pytest` · [[decision-case-819.1]]
- 2026-10-15 reworded: `guppi/` → `.guppi/guppi/` · [[decision-case-819.1]]
- 2026-10-15 reworded: `tests/` → `.guppi/tests/` · [[decision-case-819.1]]
- 2026-10-30 updated: the Criterion replaced whole — the hook refuses the Decision reads of ask-guppi alone (case 925.2) · [[decision-case-925.2]]
- 2026-10-30 status: pending → passed · raw/2026-10-30/0304/ledger.md#L38
- 2026-11-30 updated: the Criterion replaced whole — the hook also refuses a Glob or a Grep of ask-guppi that reaches the archive, and the Decision exclusion stays last; the method drops the Grep by hand in a subagent · [[decision-case-1118.2]]
- 2026-11-30 status: pending → passed · raw/2026-11-30/1355/ledger.md#L14

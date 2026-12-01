---
type: estimate
kind: QA
status: passed
target: "[[rule-compact-recall]]"
purpose: After a compaction of a working session the hook's header, the paths of the /hi files, the Spec and the Frontier's text stand in the context; an ordinary session and another source get nothing
method: "uv run --project .guppi pytest .guppi/tests/test_recall.py on a temp project; by hand, after the first compaction in Plan Mode of a later session with a Cases file beside its plan file: the hook's text in the context read against the Criterion"
checked: 2026-11-29
origin: raw/2026-09-21/0019/ledger.md#case-287
sprint: migration
created: 2026-09-21
tags: [session, hooks, harness]
---

## Criterion

When:
The client compacts the context of a session, on the person's command or on its own, and `SessionStart` fires with `source: compact` and runs `.guppi/guppi/recall.py`.

Then:
With a `hi` in the session's window, stdout holds a header line, "recall: the context was compacted at HH:MM:SS; the session is" followed by the session folder under the vault, such as `raw/<date>/<hi HHMM>/`, and "Read before the next reply:". Then comes one path per line: the `@` files of `.claude/skills/hi/SKILL.md` in their order, the session's `frontier.md` when it exists, and the Spec when one exists. Last come the line `Frontier:` and the text of `frontier.md` as it stands.
**＋** The Spec is the `spec.md` of the folder, or before the approval the plan file the event log names last and, on the next line, the Cases file `<plan stem>.cases.md` beside it when it stands, by `plan_cases_file` of `.guppi/guppi/ledger.py`.
**＋** The list of paths is the `@` lines of the skill file at the moment the hook fires, with no copy in the code: a file added to those lines is in the list without a change to the hook.
**＋** The texts of the files, the Frontier apart, are not printed, only the paths; the output stays under 10,000 characters.
**－** Before the approval, with no Cases file beside the plan file, the plan file alone is named.
**－** Without a `hi` in the window, nothing is printed on stdout, and the exit is 0.
**－** Another `source` gives nothing: the matcher keeps the hook from firing, and the code checks `source` itself.
**－** Exit 0 always; an error prints nothing and blocks nothing; the hook writes no file and no event line — `session-start compact` is written by `guppi event`.

## Result

2026-11-29, uv run --project .guppi pytest -q .guppi/tests/test_recall.py: 8 passed; the hook_success record SessionStart:compact at line 447 of ~/.claude/projects/c--PROJECTS-GUPPI/9573ad15-5fc0-4739-99d6-10548ad49e8b.jsonl after the person's /compact in Plan Mode, exit 0, 1880 characters: "recall: the context was compacted at 20:24:55; the session is raw/2026-11-29/1943/. Read before the next reply:", then the seven @ files of .claude/skills/hi/SKILL.md in their order (lines 8-14), vault/raw/2026-11-29/1943/frontier.md, the plan file and on the next line its .cases.md, then "Frontier:" and the text of frontier.md; no text of another file

## History

- 2026-09-21 created · [[decision-case-287]]
- 2026-09-22 status: pending → passed · raw/2026-09-22/0014/ledger.md#L2
- 2026-09-29 updated: the Criterion replaced whole — When and Then only, Given, the docs and the lesson out (case 493.1) · [[decision-case-493.1]]
- 2026-10-03 updated: method names the kind of its moment (case 613.3) · [[decision-case-613.3]]
- 2026-10-03 status: pending → passed · raw/2026-10-03/1416/ledger.md#L7
- 2026-10-15 reworded: `guppi/` → `.guppi/guppi/` · [[decision-case-819.1]]
- 2026-10-15 reworded: `tests/` → `.guppi/tests/` · [[decision-case-819.1]]
- 2026-10-30 updated: the Criterion replaced whole — the example session folder is a pattern, not a folder of this repository · [[decision-case-920.1]]
- 2026-10-30 status: pending → passed · raw/2026-10-30/0304/ledger.md#L35
- 2026-11-28 updated: the Criterion replaced whole — before the approval the Cases file beside the plan file is named with it · [[decision-case-1087.14]]
- 2026-11-30 status: pending → passed · raw/2026-11-29/1943/ledger.md#L16

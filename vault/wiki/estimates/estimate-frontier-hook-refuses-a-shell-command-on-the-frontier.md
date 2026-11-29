---
type: estimate
kind: QA
status: passed
target: "[[rule-frontier-hook]]"
purpose: Whether a Bash or PowerShell call whose command names the file frontier.md as a name of its own is refused before it runs, with a reason that says how the file is changed and read, and every other shell call passes, the path of a page whose slug ends in frontier included
method: uv run --project .guppi guppi test, which runs .guppi/tests/test_frontierguard.py
checked: 2026-11-29
origin: raw/2026-11-26/1515/ledger.md#case-1069.1
sprint: plugin
created: 2026-11-26
tags: [hooks, harness, session]
---

## Criterion

When:
The agent calls `Bash` or `PowerShell`, and the `PreToolUse` hook `uv run --project .guppi guppi frontierguard` of `.guppi/guppi/frontierguard.py` reads `tool_input.command` of the payload.
**＋** Or `.guppi/tests/test_frontierguard.py` runs the hook over a made-up payload of `Bash` or `PowerShell`.

Then:
When the command names `frontier.md` as a name of its own, in any letter case, with no letter, digit, `_` or `-` right before or after it, the hook exits 2, and the call does not run.
**＋** The hook judges that name by `name_pattern` of `.guppi/guppi/casecheck.py`, the one function by which the check of a Case file judges that a text names a page or a file.
**＋** The reason on stderr says that `frontier.md` changes only by an `Edit` of the whole line or by a `Write`, and is read by `Read` or `Grep`, never through a shell command.
**＋** The same reason says that a commit message names the Frontier in words, since a `git commit` whose message names `frontier.md` is refused too.
**＋** Before the refusal one line goes to the day's event log, since a blocked call has no `PostToolUse`.
**－** A command that names a longer file name that ends in `frontier.md`, such as the path `vault/wiki/estimates/estimate-hi-writes-frontier.md` of a page whose slug ends in `frontier`, exits 0 and writes no line to the event log.
**－** A command that does not name `frontier.md` exits 0, and a payload the hook cannot read exits 0 with one line on stderr; the hook never raises.
**－** A script that a command runs by its path and that writes `frontier.md` is not seen; the check of the Frontier in `.guppi/guppi/prespec.py` still reports a line it leaves wrong.

## Result

2026-11-29, Retro: uv run --project .guppi guppi test, 2102 passed, 6 skipped, 2 deselected; .guppi/tests/test_frontierguard.py 25 passed — the session path, FRONTIER.MD, a commit message and frontier.md.bak are refused with the reason and one event-log line; cat and Get-Content of vault/wiki/estimates/estimate-hi-writes-frontier.md exit 0 with no stderr and no log line; names_frontier and casecheck.name_pattern answer alike on six commands, -ffrontier.md passing

## History

- 2026-11-26 created · [[decision-case-1069.1]]
- 2026-11-26 status: pending → passed · raw/2026-11-26/1515/ledger.md#L35
- 2026-11-29 updated: the Criterion replaced whole — a command is refused only where frontier.md stands as a name of its own · [[decision-case-1101]]
- 2026-11-29 status: pending → passed · raw/2026-11-28/2135/ledger.md#L7

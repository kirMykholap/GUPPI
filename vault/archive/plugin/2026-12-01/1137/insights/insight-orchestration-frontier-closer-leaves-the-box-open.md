---
type: insight
pattern: the main agent closes a Frontier line by an Edit whose old_string holds only the end of the line and appends the closer there, so the box at the start of the line, which marks it closed, stays open and guppi prespec --check prints the line as open
status: archived
children: ["[[lesson-orchestration-closes-a-frontier-line-by-its-closer-alone]]", "[[lesson-frontier-closer-appended-without-ticking-the-box]]", "[[lesson-frontier-line-closed-in-two-changes-through-bash]]", "[[lesson-frontier-line-closed-in-two-edits]]", "[[lesson-orchestration-frontier-closer-edited-at-the-tail-alone]]"]
severity: 0
addressed_by: "[[decision-case-1116]]"
origin: raw/2026-11-02/1548/ledger.md#L12
sprint: plugin
created: 2026-11-02
tags: [orchestration, session, workflow]
---

## Pattern

Twice the main agent closed a Frontier line of frontier.md by an Edit that matched only the tail of the line and appended the closer, and left the box `[ ]` at its start: C7 at the ratification of Cases 977 and 978 (raw/2026-11-01/0141/ledger.md#L19), and C2, C3 and C5 in session 1548 (raw/2026-11-02/1548/ledger.md#L12). Each time the first run of guppi prespec --check printed the lines as open.

## Proposal

A suggestion, not a decision: the text of orchestration.md that sets the closers could say that a closer is the box and the tail together, written by one Edit whose old_string holds the whole line; or a command could close a Frontier line by its id, writing the box and the closer at once.

## History

- 2026-11-02 created · raw/2026-11-02/1548/ledger.md#L12
- 2026-11-03 updated: actioned: a PreToolUse hook refuses an edit of the Frontier that leaves an open box beside a closer (case 1012) · [[decision-case-1012]]
- 2026-11-26 updated: child lesson-frontier-line-closed-in-two-changes-through-bash added, reopened since the box and the closer were again written in two changes after case 1012 (synthesis) · raw/2026-11-26/1336/ledger.md#L14
- 2026-11-26 updated: actioned: the hook refuses a shell command that names frontier.md, and an edit that leaves a closed box with no closer (case 1069) · [[decision-case-1069.1]]
- 2026-11-27 updated: child lesson-frontier-line-closed-in-two-edits added (synthesis); reopened from actioned, its pattern seen again after case 1069.1 · raw/2026-11-27/0947/ledger.md#L35
- 2026-11-28 updated: actioned: orchestration.md says that a Frontier line closes by one Edit of the whole line, while the hook of rule-frontier-hook refuses any other edit (case 1088) · [[decision-case-1088]]
- 2026-11-29 updated: child lesson-orchestration-frontier-closer-edited-at-the-tail-alone added, status actioned to open (synthesis) · raw/2026-11-28/2135/ledger.md#L8
- 2026-11-30 updated: actioned: the hook of rule-frontier-hook already refuses an edit that leaves the box and the closer apart, and the lesson that reopened the Insight shows a refused call, not a line left half closed (case 1116) · [[decision-case-1116]]
- 2026-12-01 status: actioned → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

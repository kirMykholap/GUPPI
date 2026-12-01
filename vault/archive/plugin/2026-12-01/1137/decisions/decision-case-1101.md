---
type: decision
case: "1101"
status: archived
update: ["[[rule-frontier-hook]]", "[[estimate-frontier-hook-refuses-a-shell-command-on-the-frontier]]"]
origin: raw/2026-11-28/2135/ledger.md#case-1101
sprint: plugin
created: 2026-11-28
tags: [hooks, harness, session]
---

## Problem

The hook `frontierguard` takes the path of a page whose slug ends in `frontier` for the session's `frontier.md`, and refuses a shell command that only reads that page.

## Recommend

- **How the hook tells that a shell command names the Frontier**
  - Recommended: (a) the file name as a whole word: no letter, digit, `_` or `-` right before or after `frontier.md`, in any letter case, by `name_pattern` of `.guppi/guppi/casecheck.py`.
  - Answer: agreed, (a).

## History

- 2026-11-29 created · raw/2026-11-28/2135/ledger.md#case-1101
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

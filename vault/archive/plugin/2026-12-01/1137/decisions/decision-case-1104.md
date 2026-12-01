---
type: decision
case: "1104"
status: archived
update: ["[[estimate-sprint-plugin-retro-loads-in-the-cli]]"]
origin: raw/2026-11-29/0238/ledger.md#case-1104
sprint: plugin
created: 2026-11-29
tags: [sprint, session, harness]
---

## Problem

The check that `/retro` loads in the CLI with the output of its commands failed before its fix, and no reading has come since the fix, so it stands `failed` with no way to pass. Its text also accepts a call from a copy of the skill that does not hold the fix.

## Recommend

- **What becomes of the failed check of /retro in the CLI**
  - Recommended: (a) read it again in any CLI session: the check goes back to `pending` with its promise and its `method` word for word, and the next session whose `/work` ends with `/retro` in the CLI takes the reading from its transcript.
  - Answer: agreed, (a).
- **Narrow the way of reading of the /retro CLI check?**
  - Recommended: (a) narrow it to a call after this session's librarian's run, in a project whose `.claude/skills/retro/SKILL.md` holds the `allowed-tools` line, this repository or a fresh copy; the `When` and the `method` both say it, and old copies give no reading.
  - Answer: agreed, (a).

## History

- 2026-11-29 created · raw/2026-11-29/0238/ledger.md#case-1104
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

---
type: decision
case: "1100"
status: archived
update: ["[[rule-skill-hi]]", "[[estimate-hi-writes-frontier]]"]
origin: raw/2026-11-28/2034/ledger.md#case-1100
sprint: plugin
created: 2026-11-28
tags: [session, harness, workflow]
---

## Problem

A Frontier line from the brief, or one the person adds, that names an item of a later milestone of the sprint has a source other than `sprint`, and no closer fits it when the person puts it off.

## Recommend

- **How a brief line that names an item of a later milestone stands and closes**
  - Recommended: (a) the line takes the source `sprint` and, put off, closes `[-] … · sprint · defer` with no short Case; texts only, no code.
  - Answer: (a).
- **Change**
  - Asked: at `/pre-spec`, on the finding that the new Criterion said a later-milestone item reaches the Frontier only through a line of the brief, the person chose (a): widen the rule to any Cases line that names an item of a later milestone, a line of the brief or a line the person adds; both take the source `sprint` and close `[-] … · sprint · defer` when put off, and the word only leaves the Criterion; text only, no code.
  - Taken: the new clause of `rule-skill-hi` and the two changed lines of the Criterion cover a line of the brief and a line the person adds; with them, the fixes of the other findings of `/pre-spec`: the rule on a title that opens with slugs is bound to the current milestone, the `method` gains a reading after a `/hi` of a sprint whose Frontier holds such a line, and `context` states how C3 of this session was closed.

## History

- 2026-11-28 created · raw/2026-11-28/2034/ledger.md#case-1100
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

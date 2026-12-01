---
type: decision
case: "1115"
status: archived
create: ["[[estimate-case-build-marks-an-output-it-did-not-run]]"]
update: ["[[rule-case-build]]", "[[insight-case-build-claims-the-output-of-a-run-it-did-not-make]]"]
origin: raw/2026-11-30/1154/ledger.md#case-1115
sprint: plugin
created: 2026-11-30
tags: [session, workflow, harness, case-build, plugin]
---

## Problem

A Case can state what a run prints, or how many items a list still holds, with no run behind it and no mark, so the person ratifies a guess as a fact and the guess fails at `/pre-spec` or in Work Mode.

## Recommend

- **What a Case does with an output it did not run**
  - Recommended: (a) name the run, or mark it as not run, and run it first in Work Mode.
  - Answer: agreed, (a).
- **Counts read from a list**
  - Recommended: (b) also a count read from a list.
  - Answer: agreed, (b).
- **Change**
  - Asked: at `/pre-spec`, drop the form of a count not checked: a count read from a list always names the Glob or the Grep that printed it, and the form of an output not run stays only for a command or a test that `case-guppi` cannot run.
  - Taken: the new sentences, the `then` and the `purpose` of the new Estimate say so; the Estimates of the sentences of cases 798.2 and 690.1 are named in `context` and stand.

## History

- 2026-11-30 created · raw/2026-11-30/1154/ledger.md#case-1115
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

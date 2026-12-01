---
type: decision
case: "1093"
status: archived
create: ["[[estimate-orchestration-names-the-working-note-of-case-guppi]]"]
update: ["[[rule-orchestration]]"]
origin: raw/2026-11-28/1134/ledger.md#case-1093
sprint: plugin
created: 2026-11-28
tags: [session, harness, workflow]
---

## Problem

The main agent does not know that `case-guppi` keeps a working note beside each Case, also when it builds no Case, so it reports such a note as a stray file and asks the librarian where it goes.

## Recommend

- **What happens to a working note when its session goes to the archive**
  - Recommended: (a) it moves with the folder, as today; no code or page changes for it.
  - Answer: agreed, (a).
- **Whether the main agent is told that `case-guppi` keeps a working note**
  - Recommended: (b) the main agent's rules name the note, in one sentence of `orchestration.md`.
  - Answer: agreed, (b).

## History

- 2026-11-28 created · raw/2026-11-28/1134/ledger.md#case-1093
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

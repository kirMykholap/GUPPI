---
type: decision
case: "1092"
status: archived
create: ["[[estimate-spec-write-map-has-no-marker-lines]]"]
update: ["[[rule-spec-write]]"]
origin: raw/2026-11-28/1134/ledger.md#case-1092
sprint: plugin
created: 2026-11-28
tags: [hooks, harness, workflow, session]
---

## Problem

The hook marks the start and the end of each map by an HTML comment line. The view of the plan file in VS Code shows both lines as text, so the person sees two lines of machinery around the map, and the opening line says that the Cases stand below it, which is false in the plan file.

## Recommend

- **Where the marker lines of the map go**
  - Recommended: (b) no marker lines in either file; a map opens at its first line, the bold words Map of the Cases, and ends before the first heading below it or at the end of the document, and a map of the old form is still recognised and rebuilt in the new form.
  - Answer: agreed, (b).
- **How the change is checked**
  - Recommended: (a) a test only, over the plan file and `spec.md`, the old form included.
  - Answer: agreed, (a).
- **What counts as an old map when its closing line is missing**
  - Recommended: (b) the opening line alone starts an old map, which ends at its closing line, or, with none, where a map of the new form ends.
  - Answer: agreed, (b).

## History

- 2026-11-28 created · raw/2026-11-28/1134/ledger.md#case-1092
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

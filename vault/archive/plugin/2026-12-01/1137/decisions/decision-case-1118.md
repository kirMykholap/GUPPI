---
type: decision
case: "1118"
status: archived
children: ["[[decision-case-1118.1]]", "[[decision-case-1118.2]]", "[[decision-case-1118.3]]"]
origin: raw/2026-11-30/1355/ledger.md#case-1118
sprint: plugin
created: 2026-11-30
tags: [harness, hooks, prespec, session, workflow, render]
---

## Problem

The frame of `ask-guppi` sets that the archive is searched by slug alone, but no hook keeps a Glob or a Grep of the agent off `vault/archive/`, so twice at `/pre-spec` its search took in the archive, once printing the lines of an archived ledger.

## Recommend

- **How the archive is kept out of the searches of ask-guppi**
  - Recommended: (a) a hook on both Glob and Grep.
  - Answer: agreed, (a).
- **Which agents the guard covers**
  - Recommended: (a) `ask-guppi` only.
  - Answer: agreed, (a).
- **What the hook does with a Grep over a folder that holds the archive**
  - Recommended: (a) add an exclusion of the archive, and let the search run.
  - Answer: agreed, (a).
- **Which Glob passes the guard**
  - Recommended: (a) any Glob whose last part is one whole file name with no wildcard.
  - Answer: agreed, (a).
- **Which page holds the guard**
  - Recommended: (a) `rule-ask`.
  - Answer: agreed, (a).
- **How the guard is checked**
  - Recommended: (a) the unit test alone.
  - Answer: agreed, (a).

## History

- 2026-11-30 created · raw/2026-11-30/1355/ledger.md#case-1118
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

---
type: decision
case: "1098"
status: archived
children: ["[[decision-case-1098.1]]", "[[decision-case-1098.2]]", "[[decision-case-1098.3]]", "[[decision-case-1098.4]]", "[[decision-case-1098.5]]", "[[decision-case-1098.6]]", "[[decision-case-1098.7]]", "[[decision-case-1098.8]]"]
origin: raw/2026-11-28/1722/ledger.md#case-1098
sprint: plugin
created: 2026-11-28
tags: [sprint, git, plugin, ci, harness, render, session, workflow, schema]
---

## Problem

GUPPI's shipped texts name its own main branch, `main`, as a fixed word, so a project whose setup sets another name finds six passed checks false and cannot keep that name.

## Recommend

- **How the shipped texts stop breaking under another name**
  - Recommended: (a) reword the six checks once, in GUPPI, by the key `main_branch`.
  - Answer: agreed, (a).
- **Which other shipped texts are reworded**
  - Recommended: (a) the three sentences too, of `rule-default-mode`, `rule-skill-hi` and `rule-guppi-config`; `rule-skill-setup` stays.
  - Answer: agreed, (a).
- **How the check of the step outside a git repository is read again**
  - Recommended: (a) the lasting check reads the texts at this Retro, and a new one-time check of the sprint page reads the saved log of the earlier trial.
  - Answer: agreed, (a).
- **A guard against a new fixed `main`**
  - Recommended: (b) a test over the shipped pages, with a new Estimate, and the example lesson of `rule-lessons-schema` reworded.
  - Answer: agreed, (b).

## History

- 2026-11-28 created · raw/2026-11-28/1722/ledger.md#case-1098
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

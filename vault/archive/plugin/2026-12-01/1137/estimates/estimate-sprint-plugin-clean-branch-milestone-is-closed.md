---
type: estimate
kind: QA
status: archived
target: "[[entity-sprint-plugin]]"
purpose: Whether the sprint page holds no milestone The clean branch and Closed holds its line; read once
method: "by hand, at the Retro of the session that sets this Criterion: the update of entity-sprint-plugin in the Spec read against the Criterion, recorded in the estimate line"
origin: raw/2026-11-30/1355/ledger.md#case-1119
sprint: plugin
created: 2026-11-30
tags: [sprint, workflow]
once: true
---

## Criterion

When:
Someone reads the `## Milestones` and the `## Closed` of `entity-sprint-plugin` in the Spec, at the Retro of the session that ratified this Criterion.

Then:
`## Milestones` holds no milestone The clean branch, and the milestone The plugin is its first milestone.
**＋** `## Closed` holds, after the lines it held, a line for the clean branch that CI writes on a tag `prod-x.y.z`.
**－** The milestone The plugin, the `## Backlog` and the Purpose of `entity-sprint-plugin` stay as they were.

## Result

2026-11-30, by hand at Retro: the update of entity-sprint-plugin of Case 1119 in vault/raw/2026-11-30/1355/spec.md against vault/wiki/entities/entity-sprint-plugin.md: its first replace takes the heading ### The clean branch, its item line and the blank lines up to ### The plugin, all as the page holds them (lines 20 to 24), and leaves ### The plugin, so The plugin is the first milestone; its second replace keeps the last line of ## Closed, the README line of case 1075, and adds after it the line "The clean branch: CI writes a clean version of the project, with no case references and no session data, to the branch prod on a tag of the form prod-x.y.z, read on the tag prod-0.3.0 (case 1119)"; no replace touches the items of The plugin, ## Backlog or ## Purpose

## History

- 2026-11-30 created · [[decision-case-1119]]
- 2026-11-30 status: pending → passed · raw/2026-11-30/1355/ledger.md#L16
- 2026-12-01 status: passed → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

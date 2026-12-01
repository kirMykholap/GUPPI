---
type: entity
kind: MOC
purpose: The sprint as a kind — a unit of work over the project with a Definition of done and milestones; its children the sprints, one Leaf per id
status: built
parent: "[[entity-guppi]]"
children: []
estimates: ["[[estimate-sprint-keeps-one-live-page]]"]
rules: ["[[rule-sprint]]", "[[rule-sprint-close]]"]
origin: raw/2026-09-18/1252/ledger.md#case-241
sprint: migration
created: 2026-09-18
tags: [sprint, workflow]
core: true
---

## Purpose

The sprint as a kind. A sprint is a unit of work over the project: its Estimates are its Definition of done, read before its close, and one that has not passed by then goes to the archive with the sprint page, its status kept in the record of the close, as `rule-sprint-close` sets it (case 632.3); its `## Milestones` the Slices in order, its `## Backlog` the items without a turn. Each sprint is a Leaf under this page, `entity-sprint-<id>`, one live at a time; `guppi sprint` renders `vault/wiki/sprint.md` from the live one, and `rule-sprint` is its guard. Its Estimate is a measure over all sprints, which no single sprint owns: at most one sprint page is live, and each other one stands in the archive (as set in case 959).

## History

- 2026-09-18 created · [[decision-case-241]]
- 2026-09-22 updated: the sprint as a kind is a part of entity-guppi (case 306.2) · [[decision-case-306.2]]
- 2026-09-22 rules: [rule-sprint] · cascade
- 2026-10-03 rules: [rule-sprint, rule-sprint-close] · cascade
- 2026-10-04 updated: the Estimates are the Definition of done read before the close; one not passed is archived with the sprint page (case 632.3) · [[decision-case-632.3]]
- 2026-10-10 child entity-sprint-migration archived · cleanup
- 2026-10-10 child entity-sprint-plugin added · [[decision-case-756.1]]
- 2026-10-13 updated: ships in the clean version (case 804) · [[decision-case-804.5]]
- 2026-10-14 updated: the slug of rule-sprint-close stands outside the bracket of its pointer · [[decision-case-809]]
- 2026-10-31 estimate estimate-sprint-keeps-one-live-page added · [[decision-case-959]]
- 2026-10-31 updated: the sprint as a kind gets its Estimate over all sprints · [[decision-case-959]]
- 2026-10-31 status: draft → built · cascade
- 2026-12-01 child entity-sprint-plugin archived · cleanup

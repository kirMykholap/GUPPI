---
type: estimate
kind: QA
status: archived
target: "[[entity-sprint-plugin]]"
purpose: Whether the sprint page says that an Estimate, a one-off one too, is done when it passes, and that a failed one-off reading is not done; read once
method: "by hand, at the Retro of the session that sets this method: the Purpose of vault/wiki/entities/entity-sprint-plugin.md read against the Criterion, in the estimate line"
checked: 2026-11-28
origin: raw/2026-11-25/0605/ledger.md#case-1046
sprint: plugin
created: 2026-11-25
tags: [sprint, workflow]
once: true
---

## Criterion

When:
Someone reads the Purpose of `entity-sprint-plugin` after the librarian's run of session 2026-11-25/0816, which wrote there when a one-off Estimate is done.

Then:
An Estimate of the page is done when it passes, one with `once: true` too.
**＋** A one-off Estimate whose reading failed is not done, and it is worked on until one reading passes.
**－** A failed reading of a one-off Estimate is not called done or kept as its record of done.

## Result

2026-11-28, Retro of session 1134, the Purpose of vault/wiki/entities/entity-sprint-plugin.md as the librarian's run of session 2026-11-25/0816 wrote it: "Done when every Estimate of this page passes, a one-off Estimate, which carries `once: true`, by one reading that passes, a failed one worked on until a reading passes"; no sentence of it calls a failed reading of a one-off Estimate done

## History

- 2026-11-25 created · [[decision-case-1046]]
- 2026-11-25 updated: the Criterion replaced whole — a one-off Estimate is done when one reading passes · [[decision-case-1057.1]]
- 2026-11-28 updated: the When of the Criterion names the run it waits for, its Then kept word for word, and the method read at the Retro of this session, so that the reading is taken before the close · [[decision-case-1095.5]]
- 2026-11-28 status: pending → passed · raw/2026-11-28/1134/ledger.md#L21
- 2026-12-01 status: passed → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

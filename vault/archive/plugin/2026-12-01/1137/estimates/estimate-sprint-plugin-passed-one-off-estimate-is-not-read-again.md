---
type: estimate
kind: QA
status: archived
target: "[[entity-sprint-plugin]]"
purpose: Whether the form of a Case, case-guppi, pre-spec and the schema of an Estimate say that a passed one-off Estimate gets no update from a later Case and is no missed Estimate, while a pending or failed one is updated as before; read once
method: "by hand, at the Retro of the session that sets this method: vault/wiki/case-schema.md, .claude/agents/case-guppi.md, .claude/skills/pre-spec/SKILL.md and vault/wiki/estimates/schema.yaml read against the Criterion, the sentences found in the estimate line"
checked: 2026-11-28
origin: raw/2026-11-25/2003/ledger.md#case-1063.1
sprint: plugin
created: 2026-11-25
tags: [sprint, workflow]
once: true
---

## Criterion

When:
The agent reads `vault/wiki/case-schema.md`, `.claude/agents/case-guppi.md`, `.claude/skills/pre-spec/SKILL.md` and `vault/wiki/estimates/schema.yaml` after the render of `rule-case-protocol`, `rule-case-build`, `rule-prespec` and `rule-estimates-schema`.

Then:
`vault/wiki/case-schema.md` says that a later Case gives a passed Estimate with `once: true` no `update` and does not set it `pending`.
**＋** `vault/wiki/case-schema.md` says that an Estimate with `once: true` that is `pending` or `failed` is updated as any other, and that a Case that needs the same state checked again creates a new one-off Estimate.
**＋** `.claude/agents/case-guppi.md` says that a passed Estimate with `once: true` that the Case does not name is no contradiction.
**＋** `.claude/skills/pre-spec/SKILL.md` says that a passed Estimate with `once: true` that the Case does not name is no finding.
**＋** `vault/wiki/estimates/schema.yaml` says, in the description of the field `once`, that a passed one-off Estimate is not read again.
**＋** The `## Backlog` of `entity-sprint-plugin` no longer asks whether a passed one-off Estimate is read again.
**－** In `vault/wiki/case-schema.md`, `.claude/agents/case-guppi.md` and `.claude/skills/pre-spec/SKILL.md`, an Estimate without `once` whose Criterion speaks of what a Case changes still gets an `update` from that Case.

## Result

2026-11-28, Retro of session 1134: vault/wiki/case-schema.md says "A one-off Estimate, one with `once: true`, that has passed is not read again: a later Case that changes what it checked gives it no `update` and does not set it `pending`, and `/pre-spec` does not report it as missed; one that is `pending` or `failed` is updated as any other, and a Case that needs the same state checked again creates a new one-off Estimate", and keeps that an Estimate whose Criterion speaks of the change is named and updated; .claude/agents/case-guppi.md says "A one-off Estimate, one with `once: true`, that has passed is no such Estimate: your Case gives it no `update`"; .claude/skills/pre-spec/SKILL.md says one that does is a finding "but for a one-off Estimate, one with `once: true`, that has passed, which a Case gives no `update`"; vault/wiki/estimates/schema.yaml says in its text on `once` "Once it has passed it is not read again"; the `## Backlog` of entity-sprint-plugin holds three items, none on whether a passed one-off Estimate is read again

## History

- 2026-11-26 created · [[decision-case-1063.1]]
- 2026-11-28 updated: the Criterion written back word for word and the method read at the Retro of this session, so that the reading is taken before the close · [[decision-case-1095.6]]
- 2026-11-28 status: pending → passed · raw/2026-11-28/1134/ledger.md#L22
- 2026-12-01 status: passed → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

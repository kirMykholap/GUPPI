---
type: estimate
kind: QA
status: pending
target: "[[entity-sprint-plugin]]"
purpose: Whether the check of a pull request from another account has left the sprint plugin, kept only as a Backlog line of its page
method: "by hand, after the librarian's run of this session: the live entity-sprint-plugin and vault/wiki/estimates/ read against the Criterion"
origin: raw/2026-11-28/1722/ledger.md#case-1096
sprint: plugin
created: 2026-11-28
tags: [sprint, github]
once: true
---

## Criterion

When:
Someone reads `entity-sprint-plugin` and `vault/wiki/estimates/` after the librarian's run of the session that applies this change.

Then:
`entity-sprint-plugin` does not list `estimate-sprint-plugin-pull-requests-reviewed-on-github` in `estimates`.
**＋** The sentence of the Purpose of `entity-sprint-plugin` that opens with "Done when" does not name a pull request from another account.
**－** The rest of the Purpose of `entity-sprint-plugin` is not judged for a pull request from another account.
**＋** A Backlog line of `entity-sprint-plugin` keeps the check of a pull request from another account as later work.
**＋** `estimate-sprint-plugin-pull-requests-reviewed-on-github` stands `archived`.

## History

- 2026-11-28 created · [[decision-case-1096]]

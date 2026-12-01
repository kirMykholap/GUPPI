---
type: estimate
kind: QA
status: archived
target: "[[entity-sprint-plugin]]"
purpose: Whether the librarian's agent file names the main branch by {{main_branch}}, and the Purposes of rule-page-generation and rule-vault-layout and the rows Librarian and Work Mode of the glossary by words
method: "by hand, at the Retro of the session that sets this method: a Grep of the pages and the files the Criterion names for main and for {{main_branch}}, read against the Criterion, recorded in the estimate line"
checked: 2026-11-28
origin: raw/2026-11-26/1515/ledger.md#case-1070.5
sprint: plugin
created: 2026-11-26
tags: [sprint, git, harness]
once: true
---

## Criterion

When:
After the librarian's run that rendered `.claude/agents/librarian-guppi.md` from `rule-documentation` with `{{main_branch}}` and wrote `vault/wiki/glossary.md` from `entity-glossary`, someone reads the `## Render` of `rule-documentation`, the `## Purpose` of `rule-page-generation` and `rule-vault-layout`, the rows Librarian and Work Mode of `entity-glossary`, and the files `.claude/agents/librarian-guppi.md` and `vault/wiki/glossary.md`.

Then:
The `## Render` of `rule-documentation` names the main branch as `{{main_branch}}` where it says what a merge into a branch writes, and `.claude/agents/librarian-guppi.md` writes there the value of `main_branch` that the `## Render` of `rule-guppi-config` sets.
**＋** The `## Purpose` of `rule-page-generation` and of `rule-vault-layout` names the main branch in words, not as `main`, where it says what a merge into a branch writes.
**＋** The rows Librarian and Work Mode of `entity-glossary` and of `vault/wiki/glossary.md` name the main branch in words, not as `main`.

## Result

2026-11-28, Retro of session 1134, the same script: the `## Render` of rule-documentation 0 hits and `{{main_branch}}` once, in "a merge of `{{main_branch}}` into a branch writes"; .claude/agents/librarian-guppi.md writes there `main`, the value guppi.toml sets; the `## Purpose` of rule-page-generation and of rule-vault-layout 0 hits, both reading "a merge of the main branch into a branch writes"; the rows Librarian and Work Mode of entity-glossary and of vault/wiki/glossary.md say "the main branch"

## History

- 2026-11-26 created · [[decision-case-1070.5]]
- 2026-11-28 updated: the When of the Criterion names the run it waits for, its Then kept word for word, and the method read at the Retro of this session, so that the reading is taken before the close · [[decision-case-1095.4]]
- 2026-11-28 status: pending → passed · raw/2026-11-28/1134/ledger.md#L20
- 2026-12-01 status: passed → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

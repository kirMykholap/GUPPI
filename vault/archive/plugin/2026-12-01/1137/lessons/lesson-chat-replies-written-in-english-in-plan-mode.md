---
type: lesson
kind: error
root_cause: the language of a chat reply is set only in `CLAUDE.md` and `rule-guppi-config`, and no check reads it; after a run of tool calls whose output and vault text are English, the agent wrote the reply in the language of what it had just read
status: archived
origin: raw/2026-11-28/2034/ledger.md#L5
sprint: plugin
created: 2026-11-28
tags: [session, orchestration]
---

## Trigger

in session 2026-11-28/2034 the two Plan Mode replies that closed C1 `· work` and put C3 off were written in English, and the person asked why the agent went on in English

## Root cause

the language of a chat reply is set only in `CLAUDE.md` and `rule-guppi-config`, and no check reads it; after a run of tool calls whose output and vault text are English, the agent wrote the reply in the language of what it had just read

## History

- 2026-11-28 created · raw/2026-11-28/2034/ledger.md#L5
- 2026-12-01 status: new → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

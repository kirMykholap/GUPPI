---
type: lesson
kind: error
root_cause: ask-guppi took a glob whose ** matches the archive as well, over a path that holds vault/archive/, instead of a path limited to vault/wiki/ or vault/raw/
status: archived
insight: "[[insight-ask-guppi-search-reaches-the-archive]]"
origin: raw/2026-11-29/1943/ledger.md#L17
sprint: plugin
created: 2026-11-29
tags: [prespec]
---

## Trigger

at /pre-spec of session 2026-11-29 1943, ask-guppi reported that its Grep over vault/ with glob **/2026-11-2*/**/ledger.md printed lines of vault/archive/plugin/2026-11-27/2214/raw/ledger.md, a search of the archive by meaning that its agent file forbids; no finding rested on it

## Root cause

ask-guppi took a glob whose ** matches the archive as well, over a path that holds vault/archive/, instead of a path limited to vault/wiki/ or vault/raw/

## History

- 2026-11-30 created · raw/2026-11-29/1943/ledger.md#L17
- 2026-11-30 updated: clustered under insight-ask-guppi-search-reaches-the-archive (synthesis) · raw/2026-11-30/1154/ledger.md#L16
- 2026-11-30 archived · insight actioned
- 2026-11-30 archived · cleanup

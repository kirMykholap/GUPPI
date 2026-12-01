---
type: insight
pattern: ask-guppi, at /pre-spec, runs a Glob or a Grep whose ** over vault/ also matches vault/archive/, by a fragment of a slug or a path pattern, though its frame answers the archive by slug alone, and nothing but the agent's own judgment keeps such a search off the archive
status: archived
children: ["[[lesson-prespec-ask-guppi-glob-reached-the-archive]]", "[[lesson-ask-searches-the-archive-by-a-fragment-of-a-slug]]"]
severity: 0
addressed_by: "[[decision-case-1118.1]]"
origin: raw/2026-11-30/1154/ledger.md#L16
sprint: plugin
created: 2026-11-30
tags: [prespec, harness]
---

## Pattern

Two lessons of /pre-spec show ask-guppi searching vault/archive/ through a pattern over vault/ whose ** reaches the archive: in session 2026-11-29 1943 a Grep over vault/ with the glob **/2026-11-2*/**/ledger.md printed lines of an archived ledger, and in session 2026-11-30 1154 the Globs vault/**/*output-it-did-not-run* and vault/**/*another-cases-line* covered the archive by a fragment of a slug to judge that two new slugs were free. Its frame answers the archive by slug alone, and no hook refuses a search whose path or glob takes in vault/archive/.

## Proposal

A suggestion, not a decision: a PreToolUse guard for ask-guppi that refuses a Glob or a Grep whose path holds vault/archive/ and whose pattern is not a whole slug, or a frame line that sets the paths of a free-slug check to vault/wiki/ and vault/raw/ with an exact slug for the archive.

## History

- 2026-11-30 created · raw/2026-11-30/1154/ledger.md#L16
- 2026-11-30 updated: actioned: the hook grepguard refuses a Glob of ask-guppi that reaches vault/archive/ by less than one whole file name and a Grep inside the archive, and leaves the archive out of a Grep over a folder that holds it (case 1118.1) · [[decision-case-1118.1]]
- 2026-12-01 status: actioned → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

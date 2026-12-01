---
type: rule
kind: Leaf
purpose: Prevents a working session from going on after a compaction without the texts /hi loads, the Frontier and the Spec in its context
status: built
enforcement: hook
implementation_ref: [.guppi/guppi/recall.py, .guppi/guppi/cli.py, .guppi/tests/test_recall.py, .claude/settings.json]
parent: "[[rule-session-start]]"
estimates: ["[[estimate-compact-recall-reloads]]"]
origin: raw/2026-09-21/0019/ledger.md#case-287
sprint: migration
created: 2026-09-21
tags: [session, hooks, harness]
core: true
---

## Purpose

Prevents a working session from going on after a compaction without the texts `/hi` loads, the Frontier and the Spec in its context. `/hi` loads the session's texts once, through the `@` lines of its skill; a compaction keeps `CLAUDE.md` and a capped part of the skill's body, and the rest survives only in the summary. This hook fires on `SessionStart` with `source: compact` and prints what to read back: the paths of the files `/hi` imports, the session's `frontier.md` and its Spec, and the Frontier's text itself. Paths, not texts: a hook's stdout over 10,000 characters is saved to a file and the agent gets a preview (case 287).

## History

- 2026-09-21 created · [[decision-case-287]]
- 2026-09-21 estimate estimate-compact-recall-reloads added · [[decision-case-287]]
- 2026-09-22 status: draft → built · cascade
- 2026-09-29 status: built → draft · cascade
- 2026-10-02 updated: the purpose names the texts /hi loads, no longer the Case schema (case 595.4) · [[decision-case-595.4]]
- 2026-10-03 status: draft → built · cascade
- 2026-10-13 updated: ships in the clean version (case 804) · [[decision-case-804.5]]
- 2026-10-15 reworded: `uv run guppi` → `uv run --project .guppi guppi` · [[decision-case-819.1]]
- 2026-10-15 reworded: `guppi/` → `.guppi/guppi/` · [[decision-case-819.1]]
- 2026-10-15 reworded: `tests/` → `.guppi/tests/` · [[decision-case-819.1]]
- 2026-10-30 updated: ## How it works left the Leaf, its mechanism in the docstring of .guppi/guppi/recall.py · [[decision-case-942.1]]
- 2026-11-28 status: built → draft · cascade
- 2026-11-30 status: draft → built · cascade

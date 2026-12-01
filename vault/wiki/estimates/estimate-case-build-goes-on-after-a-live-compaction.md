---
type: estimate
kind: QA
status: passed
target: "[[rule-case-build]]"
purpose: Whether case-guppi compacts below 400000 tokens, keeps its earlier lines, reads its working note again and builds a Case that passes the check
method: "by hand, after the first compaction of a case-guppi in a working session: its transcript under ~/.claude/projects/, its note under cases/ and the event log of the session read against the Criterion, the preTokens of the compact_boundary record in the estimate line"
checked: 2026-11-29
origin: raw/2026-10-28/2312/ledger.md#case-896.3
sprint: plugin
created: 2026-10-28
tags: [harness, case-build]
---

## Criterion

When:
`case-guppi`, run by `.claude/agents/case-guppi.md` with `autoCompactWindow: 400000`, compacts while it builds a Case in a working session.

Then:
Its transcript under `~/.claude/projects/` holds a `compact_boundary` record whose `preTokens` is below 400000.
**＋** That transcript keeps the lines of `case-guppi` before the record.
**＋** After the compaction `raw/<date>/<hi HHMM>/cases/note-<N>.md` stands in its context again, read by its own `Read` call or put back by Claude Code, before its next round, Case or summary.
**＋** The Case it then writes holds an item of `recommend` for each question of its rounds before and after the compaction, and the check of `rule-case-check` passes it.

## Result

2026-11-29, the first compacted build, Case 1017 of session 0316, ~/.claude/projects/c--PROJECTS-GUPPI/5c8c941f-70e2-416c-8f86-83ce2f6f7765/subagents/agent-a4ca7f261c8aca800.jsonl (agentType case-guppi), vault/archive/plugin/2026-11-03/0316/raw/cases/ and the event log of 2026-11-03: compact_boundary at line 893, trigger auto, preTokens 367220; the 892 lines before it stand; Claude Code put back case-1017.md only, and the build read note-1017.md by its own Read 58 lines after the record, before its next summary **Built:** at line 89 after it, but after two Edits of case-1017.md that finished the answered Q12; the Case holds 12 answered items of recommend for Q1-Q12 of its rounds, and casecheck --subagent gave that summary only a note

## History

- 2026-10-29 created · [[decision-case-896.3]]
- 2026-11-30 status: pending → passed · raw/2026-11-29/1943/ledger.md#L14

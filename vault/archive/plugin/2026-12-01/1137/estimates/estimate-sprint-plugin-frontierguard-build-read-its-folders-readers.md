---
type: estimate
kind: QA
status: archived
target: "[[entity-sprint-plugin]]"
purpose: Whether a case-guppi build of the sprint plugin that adds a file outside vault/wiki/ makes and names in context each search and reading for the folders of the new file that rule-case-build sets, the root .gitignore included; passes once
method: "by hand, after a case-guppi build of the sprint plugin whose Case adds a file outside vault/wiki/: its agent transcript under ~/.claude/projects/ searched by a Grep with lines of context for each search and reading of the Criterion, and its case file read for the list of them in its context; the transcript, the case file and the result in the estimate line"
checked: 2026-11-29
origin: raw/2026-11-03/1825/ledger.md#case-1019.3
sprint: plugin
created: 2026-11-03
tags: [sprint, case-build]
once: true
---

## Criterion

When:
The agent transcript under `~/.claude/projects/` of a `case-guppi` build of the sprint `plugin` whose Case adds a file outside `vault/wiki/`, and its case file, are read against this Criterion.

Then:
That build searched `.guppi/guppi/`, `.claude/` and `vault/wiki/rules/` for the path of each folder that holds the new file, the root left out.
**＋** It searched `.guppi/guppi/` and `.guppi/tests/` for the calls that walk a folder, such as `os.walk`, `rglob`, `glob` and `iterdir`.
**＋** It read each ignore file of git in each folder from the folder of the new file up to the root of the repository, the root `.gitignore` included.
**＋** It read each reader that takes every file of such a folder.
**＋** Each reader that the new file makes wrong entered the Case, or its `context` names it and says why it stands.
**＋** That `context` names each of those searches, with its pattern, its paths and each file or count it printed, and each ignore file and reader it read, with whether the new file makes it wrong.
**－** Once one such reading passes, this Estimate is not read again.

## Result

2026-11-29, the build of Case 1103 (agent-a80e6fc2d15baf4ba.jsonl of session 50a282c2) and vault/archive/plugin/2026-11-28/2135/raw/cases/case-1103.md, for the new plugin/case-study.md; the build of Case 1076 (session 0947) did not count, since its context says it read only tree_files of 77 walk hits over .guppi/: 1103 grepped plugin/|\bplugin\b over .guppi/guppi/ (4 files), .claude/ (1 file) and vault/wiki/rules/ (18 files), the root left out; it grepped os.walk|rglob|.glob(|iterdir over .guppi/guppi/ (15 files) and .guppi/tests/ (16 files), plus a Grep over .guppi for a walk that names plugin; it ran a Glob for plugin/.gitignore and read the root .gitignore; it read NAMED_IN of casecheck.py and changed_files of shellwrite.py, the one reader of every file, and its context names each search with pattern, paths and count, and says why no reader is made wrong

## History

- 2026-11-03 created · [[decision-case-1019.3]]
- 2026-11-03 status: pending → passed · raw/2026-11-03/1825/ledger.md#L14
- 2026-11-04 updated: failed by the person's decision: the root .gitignore is an ignore file of a folder that holds the new files, and the build did not read it · [[decision-case-1025.1]]
- 2026-11-25 updated: the Criterion replaced whole — a fresh build read, since the build of Case 1012 cannot pass · [[decision-case-1057.4]]
- 2026-11-30 status: pending → passed · raw/2026-11-29/1943/ledger.md#L15
- 2026-12-01 status: passed → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

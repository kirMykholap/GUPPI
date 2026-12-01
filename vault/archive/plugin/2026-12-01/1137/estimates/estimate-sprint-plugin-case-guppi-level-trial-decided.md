---
type: estimate
kind: Research
status: archived
target: "[[entity-sprint-plugin]]"
purpose: What the levels of the dispatch of case-guppi saved in time and tokens per Case, whether the builds got worse, and whether the person keeps them
method: "by hand, in the session that closes the sprint plugin: the output of guppi agents over the transcripts of the Criterion and the findings of ask-guppi in those transcripts read against the Criterion, the numbers and the person's answer in the estimate line"
checked: 2026-12-01
origin: raw/2026-11-04/0807/ledger.md#case-1029.4
sprint: plugin
created: 2026-11-04
tags: [sprint, workflow]
once: true
---

## Criterion

When:
The session that closes the sprint `plugin` runs `uv run --project .guppi guppi agents <transcript>` of `.guppi/guppi/agents.py` over `~/.claude/projects/c--PROJECTS-GUPPI/f7321efe-eca6-49ea-9ba1-c44aec197fd9.jsonl`, over the main transcripts under `~/.claude/projects/C--PROJECTS-guppi-trial-0358-*/`, and over the transcript of each session of the sprint after it.

Then:
Determine how much time and how many tokens per Case the levels of `rule-orchestration` saved against those transcripts.
**＋** Determine whether the findings of `.claude/agents/ask-guppi.md` and the changes the person asked per Case grew.
**＋** The person answers whether the levels stay, go, or stay on trial, and whether the setup Case and the opening Case need the full build and the audit.
**－** The session that closes the sprint carries out no such answer: a Case of a later session does.

## Result

2026-12-01, Work Mode of session 1137: `guppi agents` over f7321efe (0807), the six trial transcripts under ~/.claude/projects/C--PROJECTS-guppi-trial-0358-*/ and the 22 sessions of plugin after 0807 (68550048 to f12ca718). case-guppi per Case: before the levels 8 Cases, mean 11.3 M call tokens, 692 s, 4.0 runs; trial setup and opening Cases 6, 4.3 M, 380 s, 4.2 runs; after, high 37 Cases 11.6 M, 774 s, 3.6 runs; medium 19, 5.8 M, 504 s, 3.5 runs; low 22, 2.3 M, 246 s, 3.6 runs; all 78 after about 7.6 M and 559 s, so about a third fewer tokens and a fifth fewer seconds per Case, the saving from low and medium alone. Findings of ask-guppi in the longest answer of each pre-spec run: 15 for 8 Cases before (1.9 per Case), 143 for 78 Cases after (1.8 per Case), 25 for 6 trial Cases (4.2); none found not closed at confirmation. The builds did not get worse. No setup Case or opening Case was built under the levels. The person's answer: the levels stay, and the setup Case and the opening Case keep low with the full pre-spec audit; a Case of a later session carries this out.

## History

- 2026-11-20 created · [[decision-case-1029.4]]
- 2026-12-01 status: pending → passed · raw/2026-12-01/1137/ledger.md#L2
- 2026-12-01 status: passed → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

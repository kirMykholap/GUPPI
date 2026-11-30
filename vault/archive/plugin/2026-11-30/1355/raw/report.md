The librarian run for session 2026-11-30 1355 is done and committed as 6ee11fa5 (`docs(vault): librarian, 2026-11-30`). `guppi check` printed no line and exited 0, and the tree is clean after the commit.

Pages created:
- decisions: 6 (`decision-case-1118`, `decision-case-1118.1`, `decision-case-1118.2`, `decision-case-1118.3`, `decision-case-1119`, `decision-case-1120`)
- estimates: 2 (`estimate-ask-keeps-its-searches-off-the-archive`, `estimate-sprint-plugin-clean-branch-milestone-is-closed`, both `passed`)

Pages updated:
- rules: 4 (`rule-ask`, `rule-hook-registry`, `rule-orchestration`, `rule-skill-hi`)
- estimates: 4 (`estimate-search-leaves-out-decisions-by-the-grep-hook`, `estimate-search-leaves-out-decisions-refuses-ask-guppi` and `estimate-orchestration-marks-the-frontier-by-signs` each got a new Criterion and then `passed`; `estimate-sprint-plugin-readings-due-taken-before-the-close` is `passed`)
- insights: 1 (`insight-ask-guppi-search-reaches-the-archive`, `open → actioned`, `addressed_by` `[[decision-case-1118.1]]`)
- entities: 1 (`entity-sprint-plugin`)

Entries marked incomplete or failed:
- None in the 1355 yaml. All 15 entries and 6 decision records carry `applied` (21 marks), and `unparsed: []`.
- The 0009 yaml, which `guppi materialize` also named, still holds `incomplete: [criterion]` on its line-5 entry (`estimate-clean-branch-copy-passes-its-lint`, `superseded_by: ['1112']`). That mark comes from its own earlier run.

Pages archived:
- `generate` archived 2 lessons by the cascade of the actioned Insight, and `guppi cleanup` printed `2 page(s) moved` to `vault/archive/plugin/2026-11-30/1355/lessons/`. The two lessons are `lesson-ask-searches-the-archive-by-a-fragment-of-a-slug` and `lesson-prespec-ask-guppi-glob-reached-the-archive`.
- `guppi archive` printed no line and exited 0. It moved no unit and named none as kept: all units under `vault/raw/` (0009, 1154 and 1355) are dated today, and the date limit skips them.

Ledger read for the `Work` line: `vault/raw/2026-11-30/1355/ledger.md` has 17 lines.
- The yaml holds 15 entries, for lines 1 to 12, 14, 15 and 17.
- Lines 13 and 16 are folded into the `create` entries of lines 3 and 7.
- So every ledger line is accounted for, and no ledger line is left unapplied.

Index check and synthesis:
- Index check: there is no `create` entry other than an Estimate, so I ran no index Grep for it.
- Synthesis: `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 80 lines, and `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 21 lines. The yaml holds no `lesson` entry, so I compared none.
- I opened no page under `vault/wiki/` to settle a duplicate, a root cause or a script error.
- The output of the lessons Grep was too long to show and was saved to a file; I counted its lines there.

Handoff instructions:
1. The ledger holds each decision line of 1118.1, 1118.2 and 1120 once, and each page was applied once (`log.md`).
2. The Insight is `actioned`, and its two lessons went to the archive (see above).
3. After `render`, `.claude/settings.json` holds `{ "matcher": "Grep|Glob",` (line 45), and `guppi check` is clean.
4. After `guppi sprint`, `vault/wiki/sprint.md` holds only the milestone `### [ ] The plugin`, and `## Closed` ends with the line for the clean branch.

The handoff asked for no repair.

Flags raised:
- Stale defer: `rule-work-mode` is "put off in 31 sessions" in `vault/wiki/backlog.md`. Backlog has 12 items, down from 13, because the Insight is now `actioned`.
- Handoff observation: the Glob guard has had no live trial. The new matcher only reached `.claude/settings.json` at this run's render, so the first `/pre-spec` after it is its first live run.
- Handoff observation: `grepguard.py` imports `cleanup.py`, which imports `generate` and `materialize`, so the hook loads those modules on every call.
- No line on stderr from `generate`, `cleanup`, `render`, `sprint`, `backlog`, `glossary` or `archive`.
- No unticked Spec line held `guppi sprint-close --apply`, so no close ran. No `- [ ]` line is left in the 1355 Spec.
- No hook refused any of my calls.
- Reads the frame says the job does not need: none.

Readings due: 12 Estimates are `pending` and none `failed`. Next session lists:
- Cases: C1 (`/merge-main`) and C2 (`/sprint-close`), each in a session of its own.
- Work: none.
- Ask the person: none.

Lint total: 0. `guppi check` printed no line and exited 0.

Files:
- c:\PROJECTS\GUPPI\vault\wiki\brief.md
- c:\PROJECTS\GUPPI\vault\raw\2026-11-30\1355\materialize.yaml

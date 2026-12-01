The librarian run for session 0009 (2026-11-30) is done and committed as 185629ca `docs(vault): librarian, 2026-11-30`. After the commit the tree is clean, and `guppi check` printed no line, exit 0.

**Pages created**
- decisions 4: `decision-case-1109`, `decision-case-1110`, `decision-case-1111`, `decision-case-1112`. `decision-case-1110` is marked superseded by 1112, and `guppi cleanup` moved it to `vault/archive/plugin/2026-11-30/0009/decisions/`.
- estimates 2: `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit` (passed by ledger line 10) and `estimate-clean-branch-copy-passes-its-lint` (pending).
- insights 1: `insight-case-build-claims-the-output-of-a-run-it-did-not-make`, written by the synthesis.
- lessons 1: `lesson-case-build-foresees-the-output-of-a-command-it-did-not-run`.

**Pages updated**
- rules 2:
  - `rule-skill-sprint-open`.
  - `rule-clean-branch`. The cascade also moved it `built → draft`, because of its new pending Estimate.
- estimates 2:
  - `estimate-plan-mode-verified`: only its `method` changed; its status stays `passed`.
  - `estimate-orchestration-signs-items-taken-together`: only a History line; its status stays `pending`.
- lessons 1: `lesson-case-build-context-claims-a-run-it-did-not-make`, now `clustered`. The new lesson was also set `clustered` in the same run.

**Entries marked incomplete or failed**
- Ledger line 5 (Case 1110, the `create` of `estimate-clean-branch-copy-passes-its-lint`) carries `incomplete: [criterion]`. Case 1112 supersedes it, so it was not applied. The page was written from line 9, with its Criterion.
- No entry carries `failed`.

**Pages archived**
- `guppi archive` moved `raw/2026-11-29/1943` to `archive/plugin/2026-11-29/1943/raw`, with no line on stderr.
- It kept 0009, because that is the session of this run.
- It printed nothing about any other folder. The folders that stay under `vault/raw/` hold only an `event_log.md`, so they are not units.

**Flags raised**
- The incomplete entry on ledger line 5, above.
- Stale defer: `rule-work-mode` has been put off in 31 sessions (`backlog.md`).
- Handoff observation: the first run of the lint test under Case 1110 printed three lines. Case 1112 settled that fork.
- Handoff observation: `/pre-spec` found the first `method` of Case 1110 at odds with `rule-estimates-schema`. It was fixed before the person ratified the Case.
- Handoff note: nobody checked whether `git add -A` in Case 1109 also takes up `.claude/settings.local.json`.
- No `failed`, `near` or `unparsed` entries, no failed Estimate, no MOC candidate.
- I made no read that the frame says my job does not need.
- One hook refused a call. A Bash command that named `frontier.md` was refused by `frontierguard`. I read the file with Read instead, as the refusal says.
- No script stderr lines: `generate`, `cleanup`, `render`, `sprint`, `backlog`, `glossary` and `archive` printed nothing on stderr.

**Lint total:** 0 lines (`guppi check`, exit 0).

**Index check:** the yaml holds no `create` entry other than an Estimate, so no index Grep of a category was compared for a create.

**Synthesis**
- The Grep `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 81 lines. The harness saved that output to a file because it was too long, and I read the file.
- The Grep `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 19 lines.
- I opened `vault/wiki/lessons/lesson-case-build-context-claims-a-run-it-did-not-make.md` because its index line did not settle whether it shares the new lesson's root cause. Outcome: clustered. It has the same cause (case-guppi states a run's output without the run and without marking it as not run), and its status was `new`.
- No Insight had that pattern, so I appended a `create` of the new Insight plus two lesson `update`s to the yaml, each marked `librarian: synthesis`. The lesson entry carries no `addressed_by`, so the Insight is born `open`. `backlog.md` lists it with severity 2.

**Ledger read:** one read of `vault/raw/2026-11-30/0009/ledger.md`. It has 11 lines. The yaml holds records for lines 1–9 and 11; line 10, the reading, is folded into the entry of line 2, so every line is accounted for. Lines 3–5 (Case 1110) are superseded and were not applied.

**Handoff instructions**
- Only Case 1112 was applied to its three pages, and Case 1110 is marked superseded.
- The Frontier line C4 already closed with `case 1112`.
- `estimate-plan-mode-verified` took only its `method`, and `estimate-orchestration-signs-items-taken-together` only a History line.
- `guppi render` wrote the new text of `rule-skill-sprint-open` into `.claude/skills/sprint-open/SKILL.md`.
- No instruction asked for a repair of an entry.

Files:
- c:\PROJECTS\GUPPI\vault\wiki\brief.md
- c:\PROJECTS\GUPPI\vault\raw\2026-11-30\0009\materialize.yaml
- c:\PROJECTS\GUPPI\vault\wiki\insights\insight-case-build-claims-the-output-of-a-run-it-did-not-make.md

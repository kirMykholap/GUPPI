Librarian, 2026-11-28 (session 2135). I committed the run as 7beca574 `docs(vault): librarian, 2026-11-28` and the tree is clean after the commit. `guppi check` exits 1 with 2 lint lines, the same two the handoff says were red before the work.

Pages created per category:
- decisions 3: `decision-case-1101`, `decision-case-1102`, `decision-case-1103`
- estimates 1: `estimate-guppi-repository-readme-names-the-approach-and-its-sources`
- lessons 2: `lesson-orchestration-frontier-closer-edited-at-the-tail-alone`, `lesson-orchestration-batch-showing-copies-the-fence-of-the-wrong-case`. The synthesis then set both to `clustered`.

Pages updated per category:
- rules 2: `rule-frontier-hook`; `rule-ratification`, which then went `built → draft` by the cascade and lost `deferred_by: decision-case-907`.
- estimates 2: `estimate-frontier-hook-refuses-a-shell-command-on-the-frontier`, by its entry and then L7 `pending → passed`; `estimate-ratification-case-id-carries-the-sprint`.
- entities 1: `entity-guppi-repository`. Its `code_ref` gains `plugin/case-study.md`, and it went `built → draft` by the cascade.
- insights 2: `insight-orchestration-frontier-closer-leaves-the-box-open` and `insight-orchestration-writes-from-its-own-reading`. Each got a child and went `actioned → open`.
- decisions 1: `decision-case-907` was superseded by case 1102.

Entries marked incomplete or failed: none. All 13 entries and the 3 decision records carry `applied`, and `unparsed: []`.

Pages archived:
- `guppi cleanup` moved 1 page: `decision-case-907`, to `vault/archive/plugin/2026-11-29/2135/decisions/`.
- `guppi archive` moved 4 units: `raw/2026-11-28/0041`, `1134`, `1722` and `2034`, each to `archive/plugin/2026-11-28/<HHMM>/raw`. It kept `2135`, since the session of the run is never moved.
- No method of a `pending` Estimate names the archive step, so no archive output went into Readings due.

Flags raised:
- Failed Estimates: `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` and `estimate-sprint-plugin-retro-loads-in-the-cli`.
- Stale defer: `rule-work-mode` has been put off in 31 sessions.
- Handoff note: `case-guppi` of Case 1103 took facts about superpowers and `mattpocock/skills` from WebFetch, and `ask-guppi` did not check them.
- One read outside the frame: the `status` line of `vault/archive/plugin/2026-11-28/1722/estimates/estimate-sprint-plugin-pull-requests-reviewed-on-github.md`. The Readings due line of `estimate-sprint-plugin-review-check-left-the-sprint` needed it, and the handoff did not ask for it.
- No incomplete, failed, near or unparsed entry; no MOC candidate; no contradiction.
- No command printed a line on stderr: not generate, cleanup, render, sprint, backlog, glossary or archive. Generate's lines all went to stdout.

Lint total: 2 lines, both `unread: failed`, on the two failed Estimates above.

Other parts the frame sends to the report:
- **Index check:** the one `create` is an Estimate, which has no index, so I ran no category Grep for it.
- **Synthesis Greps:** `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 78 lines. `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 19 lines.
- **First page opened for the synthesis:** `insight-orchestration-frontier-closer-leaves-the-box-open`, to judge whether it shares a root cause with L8. Outcome: clustered. It is the same cause, an Edit whose `old_string` holds only the line's tail. The Insight was `actioned` and the lesson carries no `addressed_by`, so I set it `open`.
- **Second page opened for the synthesis:** `insight-orchestration-writes-from-its-own-reading`, for the same question on L9. Outcome: clustered. It is the same cause, a ratification line written from something other than the `case-guppi` summary. I set it from `actioned` to `open`.
- **Ledger read:** one read of `vault/raw/2026-11-28/2135/ledger.md`. It has 9 lines, and the yaml accounts for all 9.
- **Handoff instructions:**
  - Case 1102 retired the `rule-ratification` defer, and `backlog.md` dropped that item. It now holds 7 items: 5 of the earlier ones plus the 2 reopened Insights.
  - After render, `vault/wiki/ratification.md` holds no `PLAIN_SPRINTS` (`grep -c` printed 0).
  - `plugin/case-study.md` is in the `code_ref` of `entity-guppi-repository`.
  - The two lessons carry `tags: [orchestration]`.
- **Hooks:** none refused a call.

The new brief is `c:\PROJECTS\GUPPI\vault\wiki\brief.md`, and the yaml with the 4 synthesis entries is `c:\PROJECTS\GUPPI\vault\raw\2026-11-28\2135\materialize.yaml`.

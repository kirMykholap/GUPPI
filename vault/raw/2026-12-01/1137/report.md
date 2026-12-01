Librarian report for 2026-12-01, session 1137, the close of the sprint `plugin`. The vault is committed as `027fc238 docs(vault): librarian, 2026-12-01`, and the tree is clean after the commit.

Pages created (generate)
- decisions 1: `decision-case-1126`
- lessons 1: `lesson-hi-close-line-admitted-only-at-the-assembly`

Pages updated (generate)
- entities 1: `entity-sprint-plugin` got the History line of case 1126, then the cascade set it `draft → built`.
- estimates 6: the readings of ledger lines 2 to 7, all `passed`.
- rules 1: the cascade set `rule-sprint-close` `draft → built`.
- generate printed 10 pages written or changed for 1137 and 0 for 0033.

Entries marked incomplete or failed
- None. Every entry and the one decision record carry `applied`. `unparsed: []`.

Ledger read (`wc -l`, once)
- 8 lines, and the yaml holds 8 entries for lines 1 to 8. No line is left out.

Index check and synthesis
- One `create` entry, the lesson.
- I ran the Grep `^(root_cause|deferred_by):` over `vault/wiki/lessons/`. It printed 80 lines, saved by the harness to a file, which I read.
- I ran the Grep `^(pattern|deferred_by):` over `vault/wiki/insights/`. It printed 21 lines.
- I opened `vault/wiki/lessons/lesson-sprint-close-line-stands-beside-open-work.md` because its index line did not settle "same or near". It is not the same page and not the same root cause: in the old lesson the close line is taken onto the Frontier too early, like any other item; in the new one it is never admitted after the assembly of `/hi`. Outcome: I added `near: lesson-sprint-close-line-stands-beside-open-work` to the entry, with no merge and no cluster.
- No Insight shares the cause. The lesson stays `new`, and the synthesis added no entry.

Handoff instructions
- Before the close line ran, I checked that the three Estimates stood `passed` after generate: `estimate-sprint-plugin-case-guppi-level-trial-decided`, `estimate-sprint-plugin-close-steps-run-from-the-line` and `estimate-sprint-close-takes-the-readings-in-groups`. They did.
- The handoff asked for no repair.

Close of the sprint
- The close line `guppi sprint-close --sprint plugin --apply` with ten `--carry` flags exited 0.
- It printed `plugin: 856 page(s) marked archived; cleanup: 856 page(s) moved`.
- By category: decisions 762, estimates 27, lessons 46, insights 20, entities 1 (`entity-sprint-plugin`).
- The 46 lessons include `lesson-hi-close-line-admitted-only-at-the-assembly`, the lesson created in this run, and its near page.
- Ten Estimates were carried into the next sprint.
- `decision-case-1053.2`, `decision-case-1080` and `decision-case-1108` stay live.

Pages and units archived
- The close moved `raw/2026-12-01/0033` to `archive/plugin/2026-12-01/0033/raw`.
- It moved 32 event logs, from `raw/2026-10-09` to `raw/2026-11-30`, to `archive/plugin/<date>/event_log.md`.
- `guppi archive` printed nothing: it moved no unit and kept none with a reason. `raw/2026-12-01/1137`, the session of this run, stays.

Flags
- `near` on the lesson entry (above).
- The stderr of both `guppi sprint-close --apply` and `guppi cleanup` printed `cleanup: decisions/decision-case-1053.2: parent decision-case-1053 is archived; the page stays, decide it`.
- Generate left one box unticked: the `stop: read` box of `estimate-sprint-plugin-case-guppi-level-trial-decided` in `vault/raw/2026-12-01/1137/spec.md` (lines 18 and 92). Its reading stands `passed` and the Estimate is archived. The brief lists it under Work.
- Handoff note: the title line of the plan and of `spec.md` reads "the refusals of /merge-main". The session was the close of `plugin`.
- Read beyond the frame: my Grep of `spec.md` for the close line also printed lines 41 and 73, the `context` and `when` of Case 1126. Step 2 needed that Grep to find the close line.
- No hook refused a call.

Lint total
- `guppi check` printed nothing and exited 0, before and after the brief.

Brief
- `c:\PROJECTS\GUPPI\vault\wiki\brief.md` was rewritten in full.
- Readings due holds the 10 carried `pending` Estimates. Each waits for an event not seen yet, so none stands under Work.
- Next session, Cases: open the next sprint, the levels Case for `rule-orchestration`, the question of the close-line lesson, the `note:` of `guppi prespec --check`, and `decision-case-1053.2`.
- Next session, Work: the one unticked `stop:` box.
- Next session, Ask the person: none.

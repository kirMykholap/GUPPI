Librarian run for session 2026-11-29/1943 is done and committed as 2c182f71. After the commit the working tree is clean.

**Pages created**
- decisions: 3 (`decision-case-1106`, `decision-case-1107`, `decision-case-1108`)
- estimates: 1 (`estimate-sprint-plugin-readings-due-taken-before-the-close`)
- lessons: 1 (`lesson-prespec-ask-guppi-glob-reached-the-archive`)

**Pages updated**
- estimates: 13
  - Six readings went `pending → passed`, from ledger lines 11–16. Two of them, the setup and retro Estimates, also took the `change` of Case 1106.
  - Seven Estimates were deferred by Case 1108. Each now holds `deferred_by: ["[[decision-case-1108]]"]`.
- entities: 1 (`entity-sprint-plugin`, which gained the new Estimate).
- rules: 3. `rule-ask`, `rule-case-build` and `rule-compact-recall` went `draft → built` by the cascade.

**Entries marked incomplete or failed:** none. No entry carries `near`, `merged` or `librarian`, and `unparsed: []`. The 7 `defer` entries carry `exists: true`. There are 20 `applied` marks: the 17 entries and the 3 decision records.

**Index check:** the only `create` that is not an Estimate is the lesson. I ran the Grep `^(root_cause|deferred_by):` over `vault/wiki/lessons/`, and it printed 81 lines. None names the same or a near root cause, so the entry is unchanged.

**Synthesis:** the lessons Grep printed 81 lines, and `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 19 lines. To settle the closest line, I opened `vault/wiki/insights/insight-ask-guppi-reads-a-decision-outside-its-frame.md`.
- Its cause is reading a Decision page for a reason the frame does not name.
- The new lesson's cause is a glob whose `**` reaches `vault/archive/`.
- Outcome: not clustered. The lesson stays `new`, and no synthesis entries were added.

**Ledger read:** I read `vault/raw/2026-11-29/1943/ledger.md` once, by `wc -l` and a preview of each line. It has 17 lines, and the yaml accounts for all 17.

**Handoff instructions:** all three checked out, and nothing in them asked for a repair.
- Cases 1106 and 1107: each decision line stands once in the ledger.
- Case 1108: all 7 Estimates gained `deferred_by`, and `backlog.md` lists them. It went from 7 items to 14.
- Case 1106: its `update` lines carried only a `change`, and both Estimates passed on the Criterion they hold.

**Archive:** `guppi archive` moved `raw/2026-11-29/0238` to `archive/plugin/2026-11-29/0238/raw`. It kept 1943, the session of this run. No Estimate's `method` names the archive step, so no Readings due line gained archive output.

**Flags raised (also in the brief)**
- Stale defer: `rule-work-mode` has been put off in 31 sessions (`backlog.md`).
- Contradiction in the trial project `C:\PROJECTS\guppi-master-1943`: a fresh install shows a lint finding on `estimate-plan-mode-names-its-estimates` (from the handoff).
- From the handoff, about the trial project:
  - `master` holds no commit, so every commit went onto the sprint branch.
  - Its `guppi check` printed that `ship --check` was skipped.
  - The trial session wrote a lesson of its own, `lesson-case-build-context-states-a-rule-without-its-exception`.
- From the handoff: `ask-guppi` read the body of Case 1108 under `## Deferred`, which its instruction excluded.
- From the handoff: the reading of `estimate-case-build-goes-on-after-a-live-compaction` carries a caveat.
- A read my frame says the job does not need: lines 28–38 and 172–184 of `vault/raw/2026-11-29/1943/spec.md`. They include ticked lines this run did not tick. I read them for the context of the unticked `guppi sprint` lines, for the `Work` list of Next session. The handoff did not ask for this read.

**Other steps**
- No step printed anything on stderr: materialize, generate, cleanup, render, sprint, backlog, glossary, archive.
- No unticked Spec line holds `guppi sprint-close --apply`, so no sprint close ran.
- No hook refused a call.
- The commit message is dated 2026-11-30, the day of the run. The earlier librarian commits used the session date, so this one breaks that pattern.

**Lint total:** `guppi check` printed no line and exited 0, both before the brief and at the close.

The brief is `c:\PROJECTS\GUPPI\vault\wiki\brief.md`, and the yaml is `c:\PROJECTS\GUPPI\vault\raw\2026-11-29\1943\materialize.yaml`.

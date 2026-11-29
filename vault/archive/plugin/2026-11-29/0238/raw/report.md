Librarian report, 2026-11-29, session 0238. The run finished and is committed as `0c7bca8e docs(vault): librarian, 2026-11-29`. After the commit, `git status` shows a clean tree.

**Pages created and updated, by category** (`git status`, `log.md`)
- Created: decisions 2 (`decision-case-1104`, `decision-case-1105`); lessons 1 (`lesson-case-build-kept-a-method-whose-event-had-come`).
- Updated: estimates 4.
  - `estimate-ratification-case-id-carries-the-sprint` went `pending → passed` (L1).
  - `estimate-guppi-repository-readme-names-the-approach-and-its-sources` went `pending → passed` (L4).
  - `estimate-sprint-plugin-retro-loads-in-the-cli` went `failed → pending` by case 1104.
  - `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` went `failed → pending` by case 1105.
- Updated: entities 1 (`entity-guppi-repository`, `draft → built` by the cascade); rules 1 (`rule-ratification`, `draft → built` by the cascade).
- `guppi generate` printed 9 pages written or changed for 0238 and 0 for 2135.

**Entries marked incomplete or failed**
- None. All 5 entries and the 2 decision records carry `applied`. No entry carries `exists`, `near`, `merged` or `librarian`, and `unparsed: []`.

**Ledger read (for the Work line)**
- `wc -l` gives 5 lines for `vault/raw/2026-11-29/0238/ledger.md`. The yaml accounts for lines 1 to 5, so no line falls outside it.

**Index check and synthesis**
- Index check: the one `create` other than an Estimate is the lesson. I ran Grep `^(root_cause|deferred_by):` over `vault/wiki/lessons/`, which printed 80 lines. No line has the same root cause or a near one, so the yaml was not edited.
- Synthesis: the same lessons Grep (80 lines), and Grep `^(pattern|deferred_by):` over `vault/wiki/insights/`, which printed 19 lines.
- `lesson-case-build-kept-a-method-whose-event-had-come` joined nothing and stays `new`. The index lines settled it, so no page was opened to decide.
- The lessons Grep output was too long to show, so the harness saved it to a file. I read that file.

**Handoff instructions**
1. Both updated Estimates:
   - Each keeps its old `failed` Result in `## Result` and its `status: pending → failed` line in History.
   - Each gains the line `updated: the Criterion replaced whole …` with the link to its Decision.
   - `checked` is unchanged, 2026-11-28 on both pages.
   - Neither History nor `log.md` holds a line `status: failed → pending`.
2. After `generate`, `guppi check` printed nothing and exited 0, so neither `unread: failed` line remains.
3. The L5 lesson joined no Insight.

**Pages archived**
- `guppi archive` moved `raw/2026-11-28/2135` to `archive/plugin/2026-11-28/2135/raw`.
- It kept 0238, because that is the session of this run.
- `vault/raw/2026-10-14/1907` has no `ledger.md`, so `archive.py` does not count it as a unit.
- No `pending` Estimate's `method` names the archive step, so no archive output was added to Readings due.

**Flags raised**
- Stale defer: `rule-work-mode`, put off in 31 sessions (`backlog.md`).
- Handoff note: `case-guppi` of Case 1103 took the authorship of superpowers and the contents of `mattpocock/skills` from WebFetch. No one checked those two facts against their sources.
- Hook `shellwrite`: after `guppi archive` moved the 2135 folder, the hook turned the CRLF line endings of `vault/archive/plugin/2026-11-28/2135/raw/report.md` into LF.
- No line on stderr from any of `generate`, `cleanup`, `render`, `sprint`, `backlog`, `glossary` or `archive`. No unticked Spec line holds `guppi sprint-close --apply`, so no close ran.
- No hook refused a call. I made no read that the frame says my job does not need.

**Lint total**
- `guppi check`: 0 findings, exit 0, both before and after writing the brief.

**Brief**
- `c:\PROJECTS\GUPPI\vault\wiki\brief.md` is rewritten.
- Readings due lists 18 `pending` Estimates and 0 `failed`.
- Next session:
  - Cases: the 2 lines of `## For the next session` of the handoff.
  - Work: none.
  - Ask the person: none.

Librarian run of 2026-12-01 for session 0033 (`vault/raw/2026-12-01/0033/handoff.md`) is done. All 14 ledger entries were applied; none failed, and no step printed anything on stderr. It is committed as `22714ccd docs(vault): librarian, 2026-12-01` and the tree is clean after the commit.

**Pages created**
- decisions 6: `decision-case-1123`, `decision-case-1124`, `decision-case-1124.1`, `decision-case-1124.2`, `decision-case-1124.3`, `decision-case-1124.4`
- estimates 1: `estimate-skill-merge-main-takes-the-base-from-github` (`pending`)
- lessons 1: `lesson-sprint-close-line-stands-beside-open-work` (`new`)

**Pages updated**
- rules 4: `rule-skill-merge-main` (two entries, cases 1123 and 1124.4), `rule-skill-hi`, `rule-skill-sprint-close`, `rule-skill-sprint-open`
- estimates 4:
  - `estimate-hi-writes-frontier`, `estimate-skill-sprint-close-leads-the-closing-session` and `estimate-skill-sprint-open-merges-the-closed-sprint-branch` each got a new Criterion and were then set `passed` by ledger lines 11 to 13.
  - `estimate-skill-merge-main-joins-a-conflicted-page` got a new Criterion and stays `pending`.

**Entries marked incomplete or failed:** none. No entry is marked `exists`, `near`, `librarian` or `merged`, and `unparsed: []`.

**Pages archived**
- `guppi cleanup` moved 0 pages.
- `guppi archive` moved 1 unit: `raw/2026-11-30/2346` to `archive/plugin/2026-11-30/2346/raw`.
- It printed no kept unit. `raw/2026-12-01/0033` stays because it is the session of this run.

**Ledger read:** I read `vault/raw/2026-12-01/0033/ledger.md` once for the Work line. It has 14 lines, and the yaml covers lines 1 to 14, so no line is left unapplied.

**Index check:** the one `create` entry is an Estimate, which has no index, so I ran no category Grep for it.

**Synthesis**
- Greps: `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 79 lines (the output was saved to a file and I read it); `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 20 lines.
- `lesson-sprint-close-line-stands-beside-open-work` joined nothing. No index line names the same root cause, so it stays `new`.
- I opened no page under `vault/wiki/` to decide this.

**Handoff instructions** (all checked, none refused)
1. Both `rule-skill-merge-main` updates were applied. The rendered `.claude/skills/merge-main/SKILL.md` holds step 3 of 1123 (`per_page=100`, `git merge-base --independent`, the stop at 300 files, the Bash sentence) and the 1124.4 wording "commit of `main` on GitHub into the branch". Each is found once by `grep -cF`.
2. `.claude/skills/sprint-close/SKILL.md` holds the Bash sentence of 1124.2 once.
3. After `guppi sprint`, the milestone The plugin of `vault/wiki/sprint.md` holds only the close line, and the file was unchanged.

**Flags raised**
- Stale defer: `rule-work-mode` is "put off in 31 sessions" in `vault/wiki/backlog.md`.
- The handoff says a `guppi prespec --check` note claimed 1124.4 dropped the Criterion line that starts "When the branch is `main`…" from `estimate-skill-merge-main-joins-a-conflicted-page`. The Criterion this run wrote onto the page does hold a line that starts that way (`grep -cF`: 1). The handoff's question about `rule-skill-merge-main` stays in Next session `Cases`.
- I flagged two observations from the handoff:
  - The walk of step 3 is limited to 100 commits.
  - The close line C1 was put off.
- Next session `Cases` holds the two lines of the handoff's "For the next session": the close of `plugin` by `/sprint-close`, and the question on the refusals in `rule-skill-merge-main`. `Work` and `Ask the person` hold none.
- Reads this frame says the job does not need: none.

**Lint total:** `guppi check` printed no line, exit 0, both before the brief and at the close.

The brief is rewritten at `c:\PROJECTS\GUPPI\vault\wiki\brief.md`.

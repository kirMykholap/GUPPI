Librarian report, session 2346 (2026-11-30). Commit: 149c0830 `docs(vault): librarian, 2026-11-30`. After the commit `git status --short` printed nothing, so the tree is clean.

**Pages created, by category**
- decisions: 5
  - `decision-case-1121`: `cleanup` moved it to `vault/archive/plugin/2026-12-01/2346/decisions/` in the same run, since it is superseded.
  - `decision-case-1122`, `decision-case-1122.1`, `decision-case-1122.2`, `decision-case-1122.3`.
- estimates: 2. `estimate-sprint-plugin-branch-holds-the-merge-of-main` and `estimate-sprint-plugin-merge-line-is-closed`, both `passed`.
- lessons: 1. `lesson-merge-main-base-from-stale-origin-main`, status `new`.

**Pages updated, by category**
- entities: 1. `entity-sprint-plugin`: the merge line moved from the milestone The plugin to `## Closed`, and two Estimates were added.
- rules: 1. `rule-skill-merge-main`.
- estimates: 1. `estimate-skill-merge-main-joins-a-conflicted-page`: its Criterion is replaced whole. Its status stands `pending`, as it stood before the run.

**Entries marked incomplete or failed:** none in `vault/raw/2026-11-30/2346/materialize.yaml`.
- After `generate`, 11 records carry `applied`.
- The entry of ledger line 1 (case 1121) carries `superseded_by: ['1122.1', '1122.2']` and no `applied`, as the handoff directs.
- No entry carries `exists`, `near`, `librarian` or `merged`.

**Pages archived**
- `cleanup` moved 1 page: `decision-case-1121`.
- `guppi archive` moved 3 units: `raw/2026-11-30/0009`, `raw/2026-11-30/1154` and `raw/2026-11-30/1355`, each to `archive/plugin/2026-11-30/<HHMM>/raw`.
- It named no unit as kept. `raw/2026-11-30/2346`, the session of this run, stays.

**Ledger read (the one read for the Work line):** `vault/raw/2026-11-30/2346/ledger.md` has 9 lines.
- Lines 1–6 and 9 have entries.
- Lines 7 and 8 are folded into the `create` entries of lines 2 and 4.
- `unparsed: []`.

**Index check:** one `create` other than an Estimate, the lesson of line 9.
- Grep `^(root_cause|deferred_by):` over `vault/wiki/lessons/`: 77 lines. Its output was saved to a file because it was long, and I read that file.
- No index line has the same cause or a close one, so the entry was not changed.

**Synthesis**
- The same lessons Grep printed 77 lines. `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 21 lines.
- `lesson-merge-main-base-from-stale-origin-main` joined nothing: no index line of either Grep names a merge base taken from a stale `origin/main`.
- No entries were added to the yaml.

**Pages opened for the first three reasons:** none.

**Hook refusal:** the `frontierguard` hook refused a Bash command of mine that named `frontier.md`. I read `vault/raw/2026-11-30/2346/frontier.md` with the Read tool instead, as the refusal says.

**Flags raised (also in the brief)**
- No `generate`, `cleanup`, `render`, `sprint`, `backlog`, `glossary` or `archive` command printed anything on stderr.
- Failed Estimates, MOC candidates, contradictions: none.
- Stale defer: `vault/wiki/backlog.md` gives `rule-work-mode` "put off in 31 sessions".
- Handoff observations carried into the brief: the stale local `origin/main` base at step 3 of `/merge-main`, `gh api` failing in PowerShell, and the three `note:` lines of `guppi prespec --check`.
- Next session, Cases: the close of `plugin`, and the fix of the cause of the new lesson.
- Next session, Work: only ledger line 1 (superseded, not applied).
- Next session, Ask the person: none.
- Reads this frame says the job does not need: none.

**Handoff checks:** all four hold.
1. Case 1121 is retired, and `entity-sprint-plugin` took only the update of 1122.2.
2. `vault/wiki/sprint.md` has one line under The plugin and the merge line under `## Closed`.
3. Step 4 of `.claude/skills/merge-main/SKILL.md` holds the item on the two one-off Estimates and the item on no file changed on both sides.
4. The Criterion of `estimate-skill-merge-main-joins-a-conflicted-page` is replaced, and the page stands `pending`.

**Lint total:** `guppi check` printed no line, exit 0, both before the brief and at the close.

The brief is at c:\PROJECTS\GUPPI\vault\wiki\brief.md.

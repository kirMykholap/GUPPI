Librarian, 2026-11-28, session 0041. The run finished and is committed as `16191d6f docs(vault): librarian, 2026-11-28`. The tree is clean after the commit, and no file the render wrote stands modified or untracked.

**Pages created per category:** decisions 2 (`decision-case-1090`, `decision-case-1091`), lessons 1 (`lesson-ci-tests-write-windows-paths-by-hand`, status `new`).

**Pages updated per category:**
- estimates 4: `estimate-spec-write-readers-take-the-cases-file`, `estimate-clean-branch-prod-commits-only-a-tested-copy` (L4 `failed`, then L5 `passed`), `estimate-spec-capture-appends` and `estimate-work-mode-runs-the-style-check-before-a-stop`. All four are now `passed`.
- rules 4: `rule-clean-branch` and `rule-event-log` got one History line each from the `update` entries of cases 1090 and 1091. The cascade set `rule-clean-branch`, `rule-spec-capture` and `rule-work-mode` `draft → built`.
- `guppi sprint` wrote the milestone The clean branch as `### [x]`.

**Entries incomplete or failed:** none. All 8 entries and both decision records carry `applied`. `unparsed: []`.

**Pages archived:**
- `guppi cleanup`: 0 pages moved.
- `guppi archive` moved one unit, `raw/2026-11-27/2214`, to `vault/archive/plugin/2026-11-27/2214/raw`.
- Units kept: `raw/2026-11-28/0041`, because it is the session of the run. `raw/2026-10-14/1907` stays too: it holds no `ledger.md`, so `archive.py` does not count it as a unit, and the script printed no line for it.

**Index check:** the yaml holds no `create` entry, so no Grep ran for it. No entry was merged and none was marked `near`.

**Synthesis:**
- Greps: `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 75 lines; `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 19 lines.
- `lesson-ci-tests-write-windows-paths-by-hand` shares its root cause with no index line, so it stays `new`. No synthesis entry was added.
- I opened no page under `vault/wiki/` for the index check, the synthesis or a script error.

**Ledger read (case 349):** I read `vault/raw/2026-11-28/0041/ledger.md` once. It has 8 lines (`wc -l`), and the yaml has one entry for each of lines 1 to 8, so the yaml accounts for every line.

**Harness-saved output:** the lessons Grep output was too long to show, so the harness saved it to `C:\Users\kir\.claude\projects\c--PROJECTS-GUPPI\1118623f-1ce5-4584-b265-f4355281dea9\tool-results\toolu_01BfTGwwnftbCkDQ1hr8xVkc.txt`, and I read that file.

**Handoff instructions:**
- (1) Done. The last reading (L5, `passed`) stands on `estimate-clean-branch-prod-commits-only-a-tested-copy`. `rule-clean-branch` cascaded to `built` and the milestone ticked.
- (2) Done. Cases 1090 and 1091 each wrote one History line, and no other field changed.
- (3) Done. The stale sentence of the 2214 brief on `entity-link-graph` and `lesson-ledger-reading-writes-a-bare-wikilink` is not carried into the new brief.
- (4) Not carried out. The handoff asked me to judge whether `cases/note-1089.md` moves with the session folder. My frame lets me decide only whether a `create` is a duplicate, so I flagged it and put it under Cases in Next session.

**Flags raised:**
- `note-1089.md`, as above.
- The handoff says `case-1089.md` was left empty, but the cases folder holds no `case-1089.md`.
- Four handoff observations are listed in the brief:
  - Linux-only failures could still stand in code that the clean copy leaves out.
  - The warnings of `claude plugin validate` were not read.
  - The milestone item named `estimate-sprint-plugin-ci-writes-a-clean-branch`, while the run was read by `estimate-clean-branch-prod-commits-only-a-tested-copy`.
  - The person switched back into Plan Mode once during Work Mode.
- None of generate, cleanup, render, sprint, backlog, glossary or archive printed a line on stderr. No hook refused a call.
- I made no read that my frame says my job does not need.

**Brief (`c:\PROJECTS\GUPPI\vault\wiki\brief.md`):**
- Readings due: 26 Estimates, 0 `failed`, 26 `pending`.
- Next session, Cases: the Linux runner for `checks.yml`, the six readable Estimates of `entity-sprint-plugin`, and `note-1089.md`.
- Next session, Work: none.
- Next session, Ask the person: `estimate-spec-write-shows-the-boxes-in-the-plan-file`.

**Lint:** `guppi check` exit 0, total 0 lines.

Librarian run for 2026-11-28, session 1722, is committed as c8a5f1cc (`docs(vault): librarian, 2026-11-28`). The tree is clean after the commit. `guppi check` exits 1 with 2 lint lines, both on the two Estimates that failed.

**Materialize.** It wrote `vault/raw/2026-11-28/1722/materialize.yaml` with 45 entries and extended the yamls of 0041 and 1134 with 0 entries. Exit 0.

**Ledger read (the one read).** `ledger.md` has 45 lines. The yaml has 42 records, for lines 1–41 and 45. Lines 42, 43 and 44 are folded into the creates of lines 22, 30 and 32, so every ledger line is accounted for. `unparsed: []`.

**Pages created:**
- decisions: 17
- estimates: 5 (`estimate-sprint-plugin-review-check-left-the-sprint`, `estimate-sprint-plugin-git-init-step-read-from-the-earlier-trial`, `estimate-clean-branch-pages-name-no-fixed-main-branch`, `estimate-retro-skill-approves-its-commands`, `estimate-work-mode-skill-approves-its-commands`)
- lessons: 1 (`lesson-frontier-brief-line-of-a-sprint-item-closed-kept`)

**Pages updated:**
- entities: 2 (`entity-sprint-plugin`, `entity-glossary`)
- rules: 14 (13 by their entries; `rule-github-repository` went `draft → built` by the cascade)
- estimates: 12 (8 by update entries, 4 by readings only: L1, L2, L14, L15)
- 1 estimate deleted by Case 1096: `estimate-sprint-plugin-pull-requests-reviewed-on-github`

**Entries marked incomplete or failed:** none. One entry is marked `near` (the lesson, see below).

**Index check.** The five `create` entries are Estimates, which have no index, so no Grep was run for them.
- For the lesson entry I ran the Grep `^(root_cause|deferred_by):` over `vault/wiki/lessons/`: 76 lines. No lesson has the same cause.
- Page opened: `vault/wiki/lessons/lesson-hi-brief-line-judged-apart-from-a-broad-milestone-line.md`. The reason: its index line did not settle same or near. The outcome: not the same cause, but close, so I added `near: lesson-hi-brief-line-judged-apart-from-a-broad-milestone-line` to the entry.

**Synthesis.**
- Greps: `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 76 lines; `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 19 lines.
- The lesson shares its root cause with no lesson or Insight, so nothing was clustered and it stays `new`.

**Generate.** It changed 52 pages for 1722, with no line on stderr. No unticked Spec line holds `guppi sprint-close --apply`, so no sprint close ran.

**Handoff instructions:**
- The entries ran in ledger order. `entity-sprint-plugin` lists 23 Estimates: the `set` of Case 1096, then the slug added by the create of 1098.7.
- No live Estimate stands `pending` with `deferred_by`. The only cascade change was `rule-github-repository`, caused by its L1 reading passing.
- The ten reworded pages each hold one History line with `the main branch by its setting`.
- After render, `pytest .guppi/tests/test_ship.py -k fixed_main` printed 2 passed, 83 deselected.
- The renders the handoff names were all written: the two SKILL.md files, the four `schema.yaml` files, and the glossary rows.

**Archive.** Pages archived: 1. `guppi cleanup` moved `estimate-sprint-plugin-pull-requests-reviewed-on-github` to `vault/archive/plugin/2026-11-28/1722/estimates/`. `guppi archive` printed nothing and moved no unit (3541 files before and after). Units kept and why:
- 2026-11-28/0041 and 2026-11-28/1134 are dated the day of the run.
- 2026-11-28/1722 is the session of the run.
- 2026-10-14/1907 holds no `ledger.md`, so it is no unit.

**Flags raised:**
- The lesson entry is marked `near` (above).
- Two Estimates failed: `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` and `estimate-sprint-plugin-retro-loads-in-the-cli`.
- Lint (`guppi check`, exit 1) printed `unread: failed` for both of them.
- Four handoff observations went into the brief's Flags: the VS Code preamble behaviour, the Node.js 20 deprecation warnings, the local tags `prod-1` and `prod-2`, and the unticked map boxes of the Spec.
- No hook refused a call. The handoff asked for no repair. I made no read that the frame says my job does not need.

**Lint total:** 2.

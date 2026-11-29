Librarian report: 2026-11-28, session 1134. The run is committed as c48a2d85 ("docs(vault): librarian, 2026-11-28"). After the commit, `git status --short` printed nothing: no rendered file is modified or untracked.

**Pages created** (from `git status` and `log.md`)
- decisions: 12 (`decision-case-1092`, `1093`, `1094`, `1094.1`, `1094.2`, `1095`, `1095.1` to `1095.6`)
- estimates: 3 (`estimate-spec-write-map-has-no-marker-lines`, `estimate-orchestration-names-the-working-note-of-case-guppi`, `estimate-github-repository-checks-run-the-tests-on-linux`)

**Pages updated**
- estimates: 8 (`estimate-spec-write-shows-the-boxes-in-the-plan-file`, `estimate-clean-branch-prod-commits-only-a-tested-copy`, and the six of Case 1095)
- rules: 4
  - `rule-spec-write`, `rule-orchestration` and `rule-github-repository` by their entries.
  - `rule-clean-branch` by the cascade, `built → draft`. The cascade also set `rule-spec-write` `draft → built`.
- Rendered files: `guppi render` wrote `vault/wiki/orchestration.md`, and `guppi sprint` wrote `vault/wiki/sprint.md`.

**Entries marked incomplete or failed:** none. No entry carries `exists`, `near`, `librarian` or `merged`, and `unparsed: []`.

**Pages archived:** none. `guppi archive` printed no line on stdout or stderr, exited 0, and moved nothing.
- `raw/2026-11-28/0041` was kept because it is dated the day of the run, and archive looks only at earlier dates.
- `raw/2026-11-28/1134` was kept as the session of the run.
- `raw/2026-10-14/1907` holds no `ledger.md`, so it is not a unit.

**Ledger read (case 349):** one read of `vault/raw/2026-11-28/1134/ledger.md`, by `wc -l` and the line heads. It has 22 lines and every line is accounted for:
- the yaml holds 20 entries, for lines 1 to 14 and 17 to 22;
- lines 15 and 16 are folded into the creates of lines 3 and 5.

**Index check:** all three `create` entries are Estimates, so no Grep of a category was run. Nothing was merged and nothing marked `near`.

**Synthesis:** the yaml holds no `lesson` entry, so nothing was clustered. For the brief I ran:
- `^(root_cause|deferred_by):` over `vault/wiki/lessons/`: 76 lines;
- `^(pattern|deferred_by):` over `vault/wiki/insights/`: 19 lines.

**Pages opened for an index, synthesis or error reason:** none.

**Handoff instructions** (all carried out; none asked for a repair):
1. The `old` text of each `replace` pair stood once on its page before `generate`. After it, each new sentence stands once, and `vault/wiki/orchestration.md` was rendered.
2. Case 1094.2 set `estimate-clean-branch-prod-commits-only-a-tested-copy` from `passed` to `pending` and dropped its line about `checks.yml`. The cascade set `rule-clean-branch` from `built` to `draft`, and the milestone The clean branch of `sprint.md` is open again.
3. In `log.md`, the six `update` lines of Case 1095 come before the six `pending → passed` lines of L17 to L22, in ledger order.

**Flags raised**
- `rule-clean-branch` went back to `draft` by the cascade, so the milestone The clean branch is open again. `sprint.md` now writes The plugin as one line, `— 2 items`.
- Handoff note: the task of `test_spec.py` in Case 1092 asks for a plan with no Cases file. The test written takes a plan file with no Cases file that holds its own Case.
- Handoff note: the `Stop` check of `rule-case-check` refused the showing of 1092 once; `case-guppi` wrote the file again with no change of contract.
- Handoff note: `/sprint-close` was put off, because the ledger holds decision lines other than a `defer`. `/merge-main` built no Case.
- Handoff observations:
  - whether the suite passes on Linux is not known until the first run of `test-linux`;
  - the maps of past `spec.md` files keep the old form until they are rebuilt.
- Readings that wait for an event not yet seen:
  - `estimate-github-repository-checks-run-the-tests-on-linux` waits for a push of a branch other than `prod`; `plugin` is ahead 5 of `origin/plugin`.
  - `estimate-clean-branch-prod-commits-only-a-tested-copy` waits for a run of `prod.yml` whose step `guppi ship` exits 0.
  - Both stay in Readings due alone, so the brief proposes no defer.
- No script printed a line on stderr: generate, cleanup, render, sprint, backlog, glossary and archive all stayed silent.
- No hook refused a call. I made no read that the frame says my job does not need.

**Lint total:** `guppi check` exited 0 and printed no line, before the brief and again before the commit.

The brief is at c:\PROJECTS\GUPPI\vault\wiki\brief.md, and the yaml at c:\PROJECTS\GUPPI\vault\raw\2026-11-28\1134\materialize.yaml.

Librarian report, 2026-11-30, session 1154 (commit e221062d, `docs(vault): librarian, 2026-11-30`)

All six steps ran and the vault is committed. Every command exited 0 and printed nothing on stderr. `guppi check` printed no line both times it ran.

Pages created, by category (`git status`, `log.md`):
- decisions 5: `decision-case-1113` to `decision-case-1117`.
- estimates 2: `estimate-case-build-marks-an-output-it-did-not-run` and `estimate-case-check-refuses-a-fence-with-another-cases-line`. Both are `passed` from their folded Retro readings, ledger lines 14 and 15.
- insights 1: `insight-ask-guppi-search-reaches-the-archive`, made by the synthesis. It is `open`, severity 2.
- lessons 1: `lesson-ask-searches-the-archive-by-a-fragment-of-a-slug`, now `clustered`.

Pages updated, by category:
- rules 4: `rule-skill-sprint-open`, `rule-case-build` and `rule-case-check`. `rule-clean-branch` went `draft → built` by the cascade.
- estimates 2: `estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit` and `estimate-clean-branch-copy-passes-its-lint`.
- insights 3, all set `actioned`, each with its `addressed_by`:
  - `insight-case-build-claims-the-output-of-a-run-it-did-not-make` (`decision-case-1115`)
  - `insight-orchestration-frontier-closer-leaves-the-box-open` (`decision-case-1116`)
  - `insight-orchestration-writes-from-its-own-reading` (`decision-case-1117`)
- lessons 1: `lesson-prespec-ask-guppi-glob-reached-the-archive`, now `clustered`.

Entries marked incomplete or failed: none. No entry in `vault/raw/2026-11-30/1154/materialize.yaml` carries `failed`, `exists`, `incomplete`, `near` or `merged`, and `unparsed` is `[]`. After generate there are 22 `applied` marks: 14 entries, 3 synthesis entries and 5 decision records.

Pages archived:
- `generate` archived 4 lessons by the cascade of the actioned Insights. `guppi cleanup` printed `4 page(s) moved` to `vault/archive/plugin/2026-11-30/1154/lessons/`:
  - `lesson-case-build-context-claims-a-run-it-did-not-make`
  - `lesson-case-build-foresees-the-output-of-a-command-it-did-not-run`
  - `lesson-orchestration-batch-showing-copies-the-fence-of-the-wrong-case`
  - `lesson-orchestration-frontier-closer-edited-at-the-tail-alone`
- `guppi archive` moved no unit and printed nothing on stdout or stderr. It kept two units:
  - 0009, because it is dated on the day of the run, and only earlier units are looked at (module docstring of `.guppi/guppi/archive.py`).
  - 1154, because it is the session of the run.

Index check: there is no `create` entry other than an Estimate, so no index Grep was run.

Synthesis:
- Greps run: `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 83 lines. `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 20 lines.
- The 83-line output was saved to a file by the harness, and I read it there.
- Outcome: `lesson-ask-searches-the-archive-by-a-fragment-of-a-slug` shares its root cause with `lesson-prespec-ask-guppi-glob-reached-the-archive`, which had no Insight. I added three entries marked `librarian: synthesis`:
  - a `create` of `insight-ask-guppi-search-reaches-the-archive`;
  - an `update` setting `lesson-prespec-ask-guppi-glob-reached-the-archive` to `clustered`;
  - an `update` setting the new lesson to `clustered`.
  The lesson entry carries no `addressed_by`, so the Insight is born `open`.

Pages opened:
- `vault/wiki/lessons/lesson-prespec-ask-guppi-glob-reached-the-archive.md`, to check whether this lesson shares its root cause with another. I read its Root cause and Trigger, and that it is `status: new` with no Insight. Outcome: clustered.

Ledger read: one `wc -l` of `vault/raw/2026-11-30/1154/ledger.md`, for the `Work` line. It has 16 lines. The yaml holds entries for lines 1 to 13 and 16, and lines 14 and 15 are folded, so every line is accounted for.

Handoff instructions:
- "Apply each page once": the 1154 ledger holds each decision line once (lines 2 to 11), not twice as the handoff says. Each page was applied once.
- Check that lint finds the `addressed_by` of the 1116 Insight: the page holds `addressed_by: "[[decision-case-1116]]"`, and `guppi check` printed no line.
- The handoff asked for no repair of an entry and no read outside this frame.

Flags raised (also in the brief):
- **Contradiction:** `guppi sprint` now marks the milestone "The clean branch" `[x]` in `vault/wiki/sprint.md`. The cause is that `rule-clean-branch` went `built` and `estimate-sprint-plugin-ci-writes-a-clean-branch` has been `passed` since its Result of 2026-11-03. The sprint page still says the owner's push of `plugin` and a `prod-x.y.z` tag is what remains, and the handoff says the milestone waits for that push.
- **Stale defer:** `backlog.md` shows `rule-work-mode` "put off in 31 sessions".
- **Handoff observation:** `guppi caseid --next --session` takes the eight-character session id, not the time.
- **Handoff observation:** `ask-guppi` did not check whether `decision-case-1080` bears on the branch line of Case 1113.
- **Next session, Cases:** the two lines of `## For the next session` (the push and CI reading for The clean branch; a guard for `ask-guppi` Globs over the archive).
- **Next session, Work and Ask the person:** none. All 13 `pending` readings are excluded from them: 7 have `deferred_by`, 3 target the live sprint page, 1 names the close of a sprint, and 2 wait for an event this run did not see.

Lint total: 0 lines (`guppi check`).

Files:
- c:\PROJECTS\GUPPI\vault\wiki\brief.md
- c:\PROJECTS\GUPPI\vault\raw\2026-11-30\1154\materialize.yaml

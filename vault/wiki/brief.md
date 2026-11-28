# Brief — 2026-11-28, librarian of session 2034

## Where things stand

- Session 2034 of the sprint `plugin`, 2026-11-28. Case ratified: 1100 (L2, L3), a Cases line of the brief or added by the person that names an item of a later milestone of the sprint takes the source `sprint`; ratified again after `/pre-spec` on four findings of `ask-guppi` (handoff).
- No code file and no test changed; the Spec holds only page, render and reading lines. `guppi test` 2098 passed, 6 skipped, 2 deselected; `guppi style` clean (handoff).
- Readings: L1 `estimate-clean-branch-pages-name-no-fixed-main-branch` passed at `/hi`; L4 `estimate-hi-writes-frontier` passed at Retro. Lesson L5 `lesson-chat-replies-written-in-english-in-plan-mode` (handoff, yaml).
- `guppi materialize` printed `written with 5 entries` for `vault/raw/2026-11-28/2034/materialize.yaml` and `extended with 0 entries` for the yamls of 0041, 1134 and 1722. The ledger has 5 lines (`wc -l`); the `entries` list holds 5 records, lines 1 to 5, so every line is accounted for; `unparsed: []`. 1 record under `decisions` (case 1100).
- Entries by kind: 2 `update`, 2 `estimate`, 1 `lesson`; no `create` but the lesson. After `generate`, the yaml holds 6 `applied` marks: the 5 entries and the decision record (`grep`). None carries `failed`, `exists`, `incomplete`, `near`, `librarian` or `merged`.
- Index check: the one new page is the lesson; the Grep `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 76 lines; no lesson names the language of a chat reply, so the entry stays as it is, with no `near`.
- Handoff instructions: (1) the cascade set `rule-clean-branch` `draft → built` after L1 (`log.md`), and `guppi sprint` ticked the milestone The clean branch (`### [x] The clean branch`); The plugin is now the open milestone, with its two items as lines: the merge of `main` into `plugin` by `/merge-main` and the close of `plugin` by `/sprint-close` (`git diff` of `sprint.md`). (2) After `render`, `.claude/skills/hi/SKILL.md` holds both new texts of the two `replace` items of `rule-skill-hi`, each once (`grep -c`: 1 and 1). (3) The `update` of `estimate-hi-writes-frontier` replaced its Criterion and set its `method`; L4 then set it `pending → passed` (`log.md`). (4) The lesson page carries `tags: [session, orchestration]`.
- `guppi generate` printed 6 pages written or changed for 2034 and 0 for 0041, 1134 and 1722, no line on stderr. It ticked the four task lines of Case 1100 in the 2034 Spec and the two `read` lines of `estimate-clean-branch-pages-name-no-fixed-main-branch` in the 1722 Spec (lines 114, 789) (`git diff`). No unticked Spec line holds `guppi sprint-close --apply`.
- Pages created (`git status`, `log.md`): decisions 1 (`decision-case-1100`); lessons 1 (`lesson-chat-replies-written-in-english-in-plan-mode`).
- Pages updated (`git status`, `log.md`): rules 2 (`rule-skill-hi` by its entry and then `draft → built` by the cascade; `rule-clean-branch` `draft → built` by the cascade); estimates 2 (`estimate-hi-writes-frontier` by its entry and L4; `estimate-clean-branch-pages-name-no-fixed-main-branch` by L1).
- `guppi cleanup` printed `0 page(s) moved`. `guppi render` printed nothing and wrote `.claude/skills/hi/SKILL.md`; `guppi render --check` exit 0. `guppi sprint` rewrote `sprint.md`; `guppi backlog` and `guppi glossary` left their files unchanged (`git status`); `backlog.md` holds 6 items. None of cleanup, render, sprint, backlog and glossary printed a line on stderr.

Synthesis. Greps: `^(root_cause|deferred_by):` over `vault/wiki/lessons/` printed 76 lines; `^(pattern|deferred_by):` over `vault/wiki/insights/` printed 19 lines.
- `lesson-chat-replies-written-in-english-in-plan-mode` — none: the nearest index line, `insight-orchestration-acknowledging-reply-keeps-headings-in-english`, is an English heading in a code span copied as a literal; this lesson is a whole reply written in the language of the tool output just read, with no check of the reply's language; it stays `new`.

## Readings due

18 Estimates: 2 `failed`, 16 `pending` (Grep of `^status: (pending|failed)` over `vault/wiki/estimates/`). Unticked `read` lines: `vault/raw/2026-11-28/1722/spec.md` lines 56 and 215 (`estimate-sprint-plugin-review-check-left-the-sprint`); no other Spec under `vault/raw/` holds an unticked line (`grep`).

- `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` — `entity-sprint-plugin` (draft) — failed: session 2026-11-28/1755 of `C:\PROJECTS\guppi-master-test`, the setup Case took `master`, then the person renamed the branch to `main` after `ask-guppi` found six shipped Estimates naming `main`. Method: by hand, after the librarian's run of the session that sets this method, an install from a copy of `guppi ship --allow-draft` in a project made by `git init -b master`, that session taken to its librarian's run. This run ran no `guppi ship` and no install.
- `estimate-sprint-plugin-retro-loads-in-the-cli` — `entity-sprint-plugin` (draft) — failed: in the CLI, `/retro` loaded with placeholders for its Tests and Style lines and no `exit code: <n>`; the agent ran the commands itself. Method: by hand, after a call of `/retro` by the agent at the end of `/work` in the CLI, its transcript.
- `estimate-sprint-plugin-review-check-left-the-sprint` — `entity-sprint-plugin` (draft) — `read` lines 56 and 215 of the 1722 Spec — method: by hand, after the librarian's run of this session, the live `entity-sprint-plugin` and `vault/wiki/estimates/`. This run: the `estimates` of `entity-sprint-plugin` hold 23 links, `estimate-sprint-plugin-pull-requests-reviewed-on-github` not among them (the page names it only in a History line of 2026-10-10); the sentence that opens with "Done when" reads "every Estimate of this page passes … the close steps run from the close line, the README describes the project, CI writes the clean branch, and the clean branch installs as a plugin"; the `## Backlog` line "The check of a pull request from another account: …" stands; no file of that slug under `vault/wiki/estimates/`, and one at `vault/archive/plugin/2026-11-28/1722/estimates/estimate-sprint-plugin-pull-requests-reviewed-on-github.md` (`find`).
- `estimate-sprint-plugin-case-guppi-level-trial-decided` — `entity-sprint-plugin` (draft) — method: by hand, in the session that closes the sprint `plugin`, the output of `guppi agents` and the findings of `ask-guppi`, the person's answer.
- `estimate-sprint-plugin-close-steps-run-from-the-line` — `entity-sprint-plugin` (draft) — method: by hand, at the end of Work Mode of the session that closes `entity-sprint-plugin`.
- `estimate-sprint-plugin-frontierguard-build-read-its-folders-readers` — `entity-sprint-plugin` (draft) — method: by hand, after a `case-guppi` build of the sprint `plugin` whose Case adds a file outside `vault/wiki/`, its agent transcript and case file.
- `estimate-orchestration-acknowledging-reply-opens-with-stop-after-prespec` — `rule-orchestration` (draft) — method: by hand, after an acknowledging reply after `/pre-spec` that waits for the person's word, its transcript. The handoff says Case 1100 was ratified again after `/pre-spec`; it names no such reply.
- `estimate-orchestration-signs-items-taken-together` — `rule-orchestration` (draft) — method: by hand, after the first batch taken up together in Plan Mode in which a summary carries a line Other Case naming a Case of the session.
- `estimate-compact-recall-reloads` — `rule-compact-recall` (draft) — method: `pytest test_recall.py`; by hand, after the first compaction in Plan Mode of a later session with a Cases file beside its plan file.
- `estimate-carry-over-writes` — `rule-carry-over` (draft) — method: `guppi render --check`; by hand, after a `/carry` of a session whose `frontier.md` holds an open line of the source `stop`.
- `estimate-ask-query-before-a-create` — `rule-ask` (draft) — method: by hand, after the first build of `case-guppi` whose Case proposes a create without a ref. Case 1100 holds two `update` lines and no create.
- `estimate-case-build-runs-the-vault-query-first` — `rule-case-build` (draft) — method: by hand, after the first build whose Case proposes a create without a ref.
- `estimate-case-build-goes-on-after-a-live-compaction` — `rule-case-build` (draft) — method: by hand, after the first compaction of a `case-guppi` in a working session. The handoff names none.
- `estimate-case-build-keeps-the-old-form-until-the-writer-is-live` — `rule-case-build` (draft) — method: by hand, after the first Case built under the Render that names a test over a live file and changes a reader in code and the text or the writer it reads.
- `estimate-case-build-offers-a-page-for-code-no-page-covers` — `rule-case-build` (draft) — method: by hand, at the Retro of the session whose Render asks `context` for why the page was chosen; by hand, after a session in which `case-guppi` settles a page for code that no page covers.
- `estimate-skill-merge-main-joins-a-conflicted-page` — `rule-skill-merge-main` (draft) — method: by hand, after the first `/merge-main` whose merge of `main` leaves a conflicted page.
- `estimate-skill-pr-review-takes-a-pull-request-whole` — `rule-skill-pr-review` (draft) — method: by hand, after the first pull request from another account merged by `/pr-review` after the close of `plugin`.
- `estimate-sprint-close-takes-the-readings-in-groups` — `rule-sprint-close` (draft) — method: by hand, after the Work Mode of a session that closed a sprint, its closing Case and ledger.

`guppi archive` printed no line on stdout or stderr, exit 0, and moved nothing (3541 files under `vault/archive/` before and after). `raw/2026-11-28/0041`, `1134` and `1722` are dated the day of the run, so they are not looked at; `raw/2026-11-28/2034` is the session of the run (`.guppi/guppi/archive.py`, `ls`). No `pending` Estimate's `method` names the archive step.

## Flags

- No entry `incomplete`, `failed`, `near` or `unparsed`.
- Failed Estimates: `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` and `estimate-sprint-plugin-retro-loads-in-the-cli` (L14, L15 of session 1722).
- Lint (`guppi check`, exit 1): `estimates/estimate-sprint-plugin-retro-loads-in-the-cli: unread: failed`; `estimates/estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main: unread: failed`.
- No MOC candidate, no stale defer and no contradiction printed by `guppi check`, `guppi backlog` or this run.
- Cascade: `rule-clean-branch` and `rule-skill-hi` went `draft → built` (`log.md`).
- Hook refusal in this run: `frontierguard` refused a Bash call of the librarian that named `vault/wiki/estimates/estimate-hi-writes-frontier.md`, with the message that the command names `frontier.md`; the slug of that Estimate ends in `frontier`, so its path holds the text `frontier.md`. The read was made by Grep instead.
- Handoff observation: in this session `/work` and `/retro` loaded with the output of their `!` commands in the VS Code extension (Tests, Lint, Style, Ledger each ending with its exit code).
- Handoff observation: `guppi prespec --check` printed three `note:` lines on Case 1100 at each run (atomicity of `given`, and two Criterion lines "not carried"); `ask-guppi` found both Criterion lines carried word for word with words added.
- Handoff observation: C3 (the close of `plugin`) was closed `[-] … · sprint · defer` with its source changed by hand from `brief` to `sprint` before the render of Case 1100; `guppi prespec --check` printed no finding on that line.

## Next session

Cases
- The close of `plugin` by `/sprint-close`, in a session of its own; before it, if the person wants them read, a new trial on `master` in the CLI for the two failed sprint Estimates `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` and `estimate-sprint-plugin-retro-loads-in-the-cli`, from a copy of `guppi ship --allow-draft` (handoff, For the next session, Debt).
- A defect of the hook `frontierguard`: it refuses a Bash command that names the path of a page whose slug ends in `frontier`, such as `vault/wiki/estimates/estimate-hi-writes-frontier.md`, as if it named `frontier.md` (this run).

Work
- none

Ask the person
- none

## Readings at the close

- `uv run --project .guppi guppi test`: exit 0, 2098 passed, 6 skipped, 2 deselected.
- `uv run --project .guppi guppi check`: exit 1, 2 lines (`unread: failed` on the two failed sprint Estimates).
- Live pages (`find vault/wiki/<category> -name "*.md"`): decisions 734, rules 90, entities 5, estimates 412, lessons 78, insights 19; 11 files at the root of `vault/wiki/`. Files under `vault/archive/` (`find -name "*.md"`): 3541 before and after `guppi archive`.

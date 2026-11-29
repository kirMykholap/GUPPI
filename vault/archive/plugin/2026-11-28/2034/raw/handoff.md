# Handoff — 2026-11-28, a closer for a Frontier line that names an item of a later sprint milestone

## Notes from memory

- The person picked (a) at the round of Case 1100 and (a) again at `/pre-spec`, which widened the rule from a line of the brief to any Cases line, the person's own included, that names an item of a later milestone.
- After the first ratification of Case 1100 and before any render, the agent put C3 (the close of `plugin` by `/sprint-close`) off as `[-] … · sprint · defer`, its source changed by hand from `brief` to `sprint`, as Case 1100 sets it; `guppi prespec --check` printed no finding on that line. The `context` of Case 1100 records it. Under the Render that stands until this run, that line would have taken the source `brief`.
- C1, the milestone item The clean branch, was closed `· work` with no Case: of the 23 Estimates of `rule-clean-branch`, 22 stood `passed` and the last, `estimate-clean-branch-pages-name-no-fixed-main-branch`, passed at `/hi` (L1).

## Direct instructions to the librarian

- Check first that the cascade sets `rule-clean-branch` `draft → built` after L1, and that `guppi sprint` then ticks the milestone The clean branch, which makes The plugin the current milestone.
- The two `replace` items of `rule-skill-hi` in Case 1100: each `old` occurs once in the page (`no page opened (case 729);` and `An item of the sprint's milestone is a line of its own`). After `render`, `.claude/skills/hi/SKILL.md` should hold both new texts.
- The `update` of `estimate-hi-writes-frontier` replaces its Criterion whole and sets its `method`; L4 reads it `passed` on the Retro part of that `method`.
- The lesson of L5 names the language of a chat reply; `tags.md` holds no tag for language, so the line carries `session` and `orchestration`.

## What actually got done

- Cases ratified: 1100 (L2, L3), ratified again after `/pre-spec` on four findings of `ask-guppi`, all confirmed closed.
- No code file and no test changed; the Spec holds only page, render and reading lines.
- `uv run --project .guppi guppi test`: 2098 passed, 6 skipped, 2 deselected, at baseline, after the tasks and at Retro. `uv run --project .guppi guppi style`: clean.
- Readings: L1 `estimate-clean-branch-pages-name-no-fixed-main-branch` passed (at `/hi`, `pytest .guppi/tests/test_ship.py -k fixed_main`: 2 passed); L4 `estimate-hi-writes-frontier` passed (the Render in the Spec at Retro).
- Lessons: L5 `lesson-chat-replies-written-in-english-in-plan-mode`.

## Debt

- No box is debt; no patch.
- 4 boxes wait for the librarian (the two `update` lines, the `render` line and the `read` line of `estimate-hi-writes-frontier`).
- `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` and `estimate-sprint-plugin-retro-loads-in-the-cli` (failed): a new trial on `master` in the CLI from a copy of `guppi ship --allow-draft`, before or at the close of `plugin`.
- The other `pending` Estimates the brief lists wait for the events their `method` names, unchanged by this session.

## Observations

- `uv run --project .guppi guppi check` was red before the work (Baseline of `work.md`): `unread: failed` on `estimate-sprint-plugin-retro-loads-in-the-cli` and `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main`.
- In this session `/work` and `/retro` loaded with the output of their `!` commands in the VS Code extension (Tests, Lint, Style, Ledger each ending with its exit code).
- `guppi prespec --check` printed three `note:` lines on Case 1100 at each run (atomicity of `given`, and two Criterion lines "not carried"); `ask-guppi` found both Criterion lines carried word for word with words added.

## For the next session

- The close of `plugin` by `/sprint-close`, in a session of its own; before it, if the person wants them read, a new trial on `master` in the CLI for the two failed sprint Estimates.

## Ask the person

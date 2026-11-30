# Handoff — 2026-11-30, the merge of main into plugin

## Notes from memory

- The person took up C1 and accepted each recommended answer with one word: the fix of the `/pre-spec` finding (the merge line moves to `## Closed`, and `rule-skill-merge-main` makes every merge Case do the same) and 1122.Q1 (the rule makes every merge Case create two one-off Estimates of the sprint page).
- The person agreed to put C2, the close of `plugin`, off to a session of its own, as the sprint page sets it.
- Case 1121 was ratified first, with only a `change` on the sprint page. `/pre-spec` showed that the merge line is a note and would stay open, and Case 1122 replaced 1121 whole.

## Direct instructions to the librarian

- Case 1121 is superseded by Case 1122: its one decision line (ledger line 1) is retired by `{supersedes:case 1121}` on lines 2 and 3, so `entity-sprint-plugin` takes the `update` of 1122.2 alone.
- Check the two `replace` of 1122.2 on `entity-sprint-plugin`: the first `old` spans two lines of `### The plugin` (lines 22–23 of the page) and keeps the tail `— `/sprint-close`, a session of its own` of the close line; the second `old` is the end of the last line of `## Closed` (line 39). After `guppi sprint`, `vault/wiki/sprint.md` should hold one line under the milestone The plugin and the merge line under `## Closed`.
- Check the two `replace` of 1122.3 on `rule-skill-merge-main`: the second `old` stands after `   - ` on its line (line 42 of the page), and its `new` opens a second list item with that indent; after `render`, `.claude/skills/merge-main/SKILL.md` step 4 should hold the two one-off Estimates and the line on no file changed on both sides.
- The Criterion of `estimate-skill-merge-main-joins-a-conflicted-page` is replaced whole by 1122.3 and the page set `pending`.

## What actually got done

- Cases ratified: 1122 (1122.1, 1122.2, 1122.3).
- No code file and no test changed. Work Mode ran `git fetch origin` and `git merge --no-ff --no-commit ab99ab9d424c23400de8090faacd70f6e6d79b73`; `git diff --cached --name-only` printed nothing, and the merge was committed with the message that names case 1122.
- `uv run --project .guppi guppi test`: 2143 passed, 6 skipped, 2 deselected, at the baseline, after the last task and at Retro. `uv run --project .guppi guppi style`: clean.
- Readings: ledger lines 7 and 8, `estimate-sprint-plugin-branch-holds-the-merge-of-main` and `estimate-sprint-plugin-merge-line-is-closed`, both `passed`. Lesson: ledger line 9, `lesson-merge-main-base-from-stale-origin-main`.

## Debt

- No box is debt.
- 9 boxes wait for the librarian: the page lines of 1122.1, 1122.2 and 1122.3, the `guppi sprint` line, the `guppi render` line and the `read` lines of the two new Estimates.
- `estimate-skill-merge-main-joins-a-conflicted-page` — waits for the first `/merge-main` whose merge of `main` leaves a conflicted page.

## Observations

- `main` on GitHub was the merge of PR #1 from `plugin` itself, with no file changed over the branch tip `973ea837`, so the merge added only a merge commit. Step 3 of `/merge-main` took its base from the stale local `origin/main` (`a8ec5d49`) and listed 300 files on both sides (the API cap); `merge.md` records the true base from the parents of the commit of `main`.
- In PowerShell, `gh api repos/{owner}/{repo}/...` fails: the braces are parsed as a script block. The commands of `/merge-main` ran in Bash.
- The three `note:` lines of `guppi prespec --check` on the final plan: two old lines of the Criterion of `estimate-skill-merge-main-joins-a-conflicted-page` not carried, which 1122.3 left out on purpose, and a `then` line of 1122.3 that shares most words with 1122.1, the general term beside its instance.

## For the next session

- The close of `plugin` by `/sprint-close`, in a session of its own.
- The fix of the cause of `lesson-merge-main-base-from-stale-origin-main`: step 3 of `rule-skill-merge-main` could take `<base>` from the parents of the commit of `main` on GitHub instead of the local `origin/main`.

## Ask the person

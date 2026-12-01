# Handoff — 2026-12-01, the merge base of /merge-main and the close of a sprint last

## Notes from memory

- The person picked the brief's fix of `/merge-main` first and asked what the problem was; after hearing it, took each recommended answer of both rounds ("Ок").
- Case 1124 came from the person's own doubt in this session: the merge of `main` had run as a milestone item before new work landed on the branch, and the close line stood on the Frontier beside other work. The person wants the close last, and the merge inside the close.
- 1124.2 keeps the merge Case the one Case of its session: when the branch lacks `main`, `/sprint-close` starts `/merge-main` and the close itself waits for a later session. One more session at the end of a sprint, only when `main` moved.
- After the pre-spec rebuild, `guppi prespec --check` printed a new `note:` that 1124.4 no longer carries the Criterion line of `estimate-skill-merge-main-joins-a-conflicted-page` that starts "When the branch is `main`, when the first heading of `vault/wiki/sprint.md` mark…" (the refusals of `/merge-main`). `ask-guppi` had judged 1124.4's dropped lines carried before that rebuild and was not asked again. Not checked whether the rule page still promises it with no check.

## Direct instructions to the librarian

- Cases 1123 and 1124.4 both update `rule-skill-merge-main`; their replace anchors are different sentences (`ask-guppi` and `case-guppi` both said so). Apply both and check the rendered `.claude/skills/merge-main/SKILL.md` holds step 3 of 1123 (the walk over GitHub's commits, the stop at 300 files, the Bash sentence) and the "commit of `main` on GitHub" wording of 1124.4.
- Case 1124.2 adds a Bash sentence to step 1 of `rule-skill-sprint-close` that matches the one 1123 adds to `/merge-main`.
- After `guppi sprint`, the milestone The plugin of `vault/wiki/sprint.md` should still hold only the close line; no Case of this session changed `entity-sprint-plugin`.

## What actually got done

- Cases ratified: 1123; 1124 (1124.1, 1124.2, 1124.3, 1124.4). Both were built again on the findings of `/pre-spec` and ratified again.
- No code file and no test changed. The one task of Work Mode was the by-hand walk of the new step 3 in Bash: `gh api` printed `ab99ab9d424c23400de8090faacd70f6e6d79b73` as `main`; of 100 listed commits all 100 are held by HEAD; `git merge-base --independent` printed one base, `ab99ab9d424c23400de8090faacd70f6e6d79b73`.
- `guppi test`: 2143 passed, 6 skipped, 2 deselected, before and after the work. `guppi style`: clean.
- Readings: ledger lines 11, 12, 13 (`estimate-hi-writes-frontier`, `estimate-skill-sprint-close-leads-the-closing-session`, `estimate-skill-sprint-open-merges-the-closed-sprint-branch`), all `passed` on the Render in the Spec. Lesson: line 14, `lesson-sprint-close-line-stands-beside-open-work`, addressed by 1124.1.

## Debt

- No box is debt. The page, render and `read` lines of the Spec wait for the librarian.
- `estimate-skill-merge-main-takes-the-base-from-github` — waits for the next `/merge-main`.
- `estimate-skill-merge-main-joins-a-conflicted-page` — waits for the first `/merge-main` whose merge of `main` leaves a conflicted page.

## Observations

- The frontier line of the sprint close (C1) was put off `· sprint · defer`: `/sprint-close` refuses a session that ratified another Case.
- The new walk of step 3 listed 100 commits and all were held, so the page limit of 100 never bit here; a `main` more than 100 commits past the last held one would stop the step with no kept commit.

## For the next session

- The close of `plugin` by `/sprint-close`, in a session of its own. Under 1124.2 its step 1 now checks the branch against `main` on GitHub; the branch holds `ab99ab9d` today, so no merge is due unless `main` moves.
- Whether `rule-skill-merge-main` still promises the refusals of `/merge-main` (on the main branch, on a closed sprint) that the replaced Criterion of `estimate-skill-merge-main-joins-a-conflicted-page` no longer carries; if so, a Case puts that line back.

## Ask the person

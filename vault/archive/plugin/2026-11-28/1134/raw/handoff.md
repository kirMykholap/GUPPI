# Handoff — 2026-11-28, the map of the plan file and the Cases before the close of plugin

## Notes from memory

- The person answered the Ask line of `estimate-spec-write-shows-the-boxes-in-the-plan-file` with "yes, on the whole fine", and added that the opening and the closing tags of the map stood visible in the plan file in VS Code; that remark became the item of Case 1092, which the person asked to discuss rather than defer.
- The person accepted every recommended answer of every round (Cases 1092, 1093, 1094) with "Ок".
- The person took up the close of the sprint in this session; `/sprint-close` cannot run in a session whose ledger holds a decision line other than a `defer`, so its line was put off. The person then took up the merge of `main`: the branch already holds `main` of GitHub (`git merge-base --is-ancestor` exit 0), so `/merge-main` builds no Case and the line closed as work.
- `/pre-spec`: `ask-guppi` raised five findings (1092: the map found over the whole `spec.md` and not one document at a time, and a map with no heading below it running over `---`; 1094.1: the comment of `checks.yml`; 1095.2: `sprint.md` outside the exclusions; 1095.5: a librarian's run with no session). All five went back to their Cases, which were built again, and `ask-guppi` confirmed each closed. The `Stop` check of `rule-case-check` refused the showing of 1092 after that rebuild once, as its file differed from the stored text; its `case-guppi` wrote the file again with no change of contract and it was shown again.
- The task of `.guppi/tests/test_spec.py` in Case 1092 asks to "append a plan with no Cases file before a later approval and find its map kept whole". A document with a map and no Case loses its map at its own rebuild, as it did before this Case, since `with_map` writes no map for a text with no Case. The test written takes a plan file with no Cases file that holds its Case itself, and finds its map unchanged after the later approval; the edge of a map with no heading below it is tested in `test_ratified.py`, on a text built by hand.

## Direct instructions to the librarian

- `rule-spec-write` (Case 1092) and `rule-orchestration` (Case 1093) get `replace` pairs whose `old` text must stand on the page as written; `rule-orchestration` then renders `vault/wiki/orchestration.md`.
- Case 1094.2 replaces the Criterion of `estimate-clean-branch-prod-commits-only-a-tested-copy`, which stood `passed`, and sets it `pending`; check the cascade of `rule-clean-branch`, which stood `built`.
- Case 1095 gives six Estimates of `entity-sprint-plugin` a new `method` and Criterion, and this session's Retro read all six; check that each reading applies after its `update` in ledger order.

## What actually got done

- Cases ratified: 1092, 1093, 1094 (1094.1, 1094.2), 1095 (1095.1 to 1095.6).
- Code: `.guppi/guppi/ratified.py` — `case_map` writes no `MAP_OPEN` and no `MAP_CLOSE`; `map_spans` with `map_in`, `ends_map` and `cut_spans` finds each map one document at a time, by its head line `MAP_WORDS` or an old `MAP_OPEN` line, and ends it at an old `MAP_CLOSE`, a heading, a `---` line or an `APPROVED` stamp; `without_map`, `without_maps` and `rebuild_spec_maps` use it; the docstring says it. `.github/workflows/checks.yml` — the job `test-linux` on `ubuntu-latest`, and its comment.
- Tests: `.guppi/tests/test_ratified.py` (`map_lines` by `map_spans`, the old asserts moved to the head line, five new `map` tests) and `.guppi/tests/test_spec.py` (two tests moved off the marker lines, three new `map` tests).
- `uv run --project .guppi guppi test`: 2082 passed, 6 skipped, 2 deselected. `uv run --project .guppi guppi style`: clean, after `ruff format` of the three Python files it first named.
- The maps of this session's plan file and `spec.md`, rebuilt by the hook after the code change, hold no marker line.
- Readings: L1 `estimate-spec-write-shows-the-boxes-in-the-plan-file` passed at `/hi`; at Retro `estimate-spec-write-map-has-no-marker-lines`, `estimate-orchestration-names-the-working-note-of-case-guppi` and the six Estimates of Case 1095 passed. No lesson.

## Debt

- No box of code, test or command is unticked.
- 25 boxes wait for the librarian: the page lines of the four Cases, the render line of 1093 and the `read` lines.
- `estimate-github-repository-checks-run-the-tests-on-linux` — waits for a push of a branch other than `prod` to GitHub, by the owner, and the run of `checks.yml` on it.
- `estimate-clean-branch-prod-commits-only-a-tested-copy` — waits for a run of `.github/workflows/prod.yml` whose step `guppi ship` exits 0.

## Observations

- Whether the full suite passes on Linux is still not known: the first run of `test-linux` comes with the owner's next push. A red there is a lesson and a Case of a later session; `test-linux` blocks no merge.
- The maps of past `spec.md` files keep the old form until a ticker of the librarian's run rebuilds them; the code reads both forms.

## For the next session

- The close of `plugin` by `/sprint-close`, in a session of its own; the branch already holds `main` of GitHub, so no `/merge-main` session is needed before it unless `main` moves.
- Push `plugin` to GitHub before or at the close, so that the first run of `test-linux` gives the reading of `estimate-github-repository-checks-run-the-tests-on-linux`.

## Ask the person

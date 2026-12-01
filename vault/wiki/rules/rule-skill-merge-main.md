---
type: rule
kind: Leaf
purpose: Prevents a sprint branch from reaching main with a conflict its author did not settle, or with a joined text the person did not sign
status: draft
enforcement: render
governs: .claude/skills/merge-main/SKILL.md
render_mode: full
parent: "[[rule-plan-mode]]"
estimates: ["[[estimate-skill-merge-main-joins-a-conflicted-page]]", "[[estimate-skill-merge-main-takes-the-base-from-github]]"]
origin: raw/2026-10-12/2349/ledger.md#case-790
sprint: plugin
created: 2026-10-12
tags: [git, workflow, sprint, harness]
---

## Purpose

Prevents a sprint branch from reaching `main` with a conflict its author did not settle, or with a joined text the person did not sign. Others clone the project and run a sprint on their own branch, and each branch carries its own copy of `vault/`. When a branch and `main` changed one page, git stops on a conflict, and the author of the branch settles it (case 790). The author runs `/merge-main` in a session of its own while the sprint page is live: by hand at any time during the sprint, or from `/sprint-close`, which starts it after the last work of the sprint when the branch does not hold `main` (case 1124.4). The ledger then takes the lines of the merge Case, and the close settles each check that the merge Case set `pending`. Files that a command writes are written again rather than joined, and git keeps both sides of `log.md` and `tags.md`, which only gain lines. Every other conflicted file takes a joined text that the person signs in the merge Case and Work Mode writes. These are what a merge of `main` writes into `vault/wiki/` besides the script ([[rule-page-generation]], [[rule-vault-layout]]). The close archives what it archived before ([[rule-sprint-close]]). The pull request follows the close: for the owner's sprint the opening Case of the next sprint opens and merges it ([[rule-skill-sprint-open]]), and the owner reviews the pull request of another person by `/pr-review`.

## Render

<!-- rule-skill-merge-main -->
---
name: merge-main
description: "Merge main into the branch of the open sprint as one merge Case. Run it when the person types /merge-main at any time during the sprint, or when /sprint-close starts it because the branch does not hold main."
---

This session merges the commit of `main` on GitHub into the branch of the open sprint, so that the pull request of the closed sprint reaches `main` with no conflict. The person may run it at any time during the sprint, and `/sprint-close` starts it after the last work of the sprint when the branch does not hold `main`, so the close always finds `main` merged (case 1124.4). The merge Case is the one Case of this session (case 790). Run each command of this skill in the Bash tool: `gh api` fills `{owner}` and `{repo}` from the repository, while PowerShell reads the braces as a script block (as set in case 1123).

1. When `/hi` printed `main` under `Branch:`, or the first heading of `vault/wiki/sprint.md` marks the last sprint closed, build no Case and merge nothing: tell the person that `/merge-main` runs on the branch of an open sprint, before its close.
2. Until the merge Case is ratified, only read: write nothing into the tree or into `.git`, so run no `git fetch` (`rule-default-mode`). `gh api repos/{owner}/{repo}/commits/main --jq .sha` prints `<hash>`, the commit of `main` on GitHub. When `git merge-base --is-ancestor <hash> HEAD` exits 0, the branch already holds `main`: build no Case, and tell the person so.
3. `gh api "repos/{owner}/{repo}/commits?sha=<hash>&per_page=100" --jq '.[].sha'` lists the latest commits of `main` on GitHub, up to 100; the local `origin/main` is not read, since no fetch keeps it up to date (as set in case 1123). Keep each listed commit for which `git merge-base --is-ancestor <commit> HEAD` exits 0, and run `git merge-base --independent` on the kept commits: the one commit it prints is `<base>`, the last commit of `main` that the branch holds. When no listed commit is kept, or `git merge-base --independent` prints more than one commit, write that output into `raw/<date>/<hi HHMM>/merge.md`, build no Case, and tell the person. `gh api repos/{owner}/{repo}/compare/<base>...<hash> --jq '.files[].filename'` names each file that `main` changed since, and `git diff --name-only <base> HEAD` each file that the branch changed. Write the output of these commands, as they printed it, into `raw/<date>/<hi HHMM>/merge.md`. When the compare names 300 files, the most that GitHub lists, the list may be cut: write that into `merge.md`, build no Case, and tell the person (as set in case 1123). Under it, for each file that both lists name and that the terms below do not settle by a command or by git, write its text on this branch by `git show HEAD:<path>` and on `main` by `gh api "repos/{owner}/{repo}/contents/<path>?ref=<hash>" -H "Accept: application/vnd.github.raw"`.
4. Dispatch `case-guppi` for the merge Case as `vault/wiki/orchestration.md` sets it, with the path of that file in the prompt and these terms:
   - its first tasks run `git fetch origin` and `git merge --no-ff --no-commit <hash>`, so that Work Mode merges the commit this session read, and its last task runs `git commit -m "merge: main <hash> into <branch> — case N"`;
   - each file that a command writes — a file that a live rule page names in `governs`, `vault/wiki/glossary.md`, `vault/wiki/sprint.md`, `vault/wiki/backlog.md` and `vault/wiki/brief.md` — takes the text of `main` by `git checkout --theirs -- <path>` when git leaves it in conflict; the tasks `uv run --project .guppi guppi render`, `uv run --project .guppi guppi glossary`, `uv run --project .guppi guppi sprint` and `uv run --project .guppi guppi backlog` write them again, and the librarian of the session writes `brief.md` again;
   - `vault/wiki/log.md` and `vault/wiki/tags.md` are joined by git itself, by their `merge=union` lines in `.gitattributes`, which keep the lines of both sides; no task writes them;
   - for each other file that both sides changed, a page or code, the Case shows its text on the branch and on `main` from `merge.md`, and holds one task that writes the joined text into the file, the text as a sub-point; the person signs or corrects that text, and Work Mode writes it into the file itself, whether or not git left the file in conflict;
   - after the tasks that settle these files, one task runs `git add` on each of their paths, so that no path stands unmerged before the commit;
   - its decision lines are an `update` of the live sprint page `entity-sprint-<id>` that takes a merge line out of its milestone where one stands, adds a line for the merge to `## Closed` and names the merge and `<hash>` in its `change`, and an `update` with only a `change` of each joined page under `vault/wiki/`;
   - each Estimate whose Criterion speaks of a joined text, but for a one-off Estimate, one with `once: true`, that has passed and is not read again (as set in case 1063.3), is set `pending` by a sub-case of its own: its `when` and `then` are that Criterion as the page holds it, and its one decision line is an `update` of the Estimate with `set: {status: pending}`, so that each sub-case holds one promise;
   - it creates two one-off Estimates of the live sprint page, each with `once: true`: one whose `method` reads, at the end of Work Mode of its session, the output of `git diff --cached --name-only` before the commit, the parents of the merge commit and `git merge-base --is-ancestor <hash> HEAD`, and one whose `method` reads the `update` of the sprint page in the Spec at the Retro of its session;
   - with no file that both sides changed, the `update` of the sprint page and these two Estimates are its decision lines;
   - the merge Case archives nothing: what goes to the archive is what `/sprint-close` moves.
5. The person ratifies the merge Case as any other. Work Mode runs its tasks, and the full test run of `/work` runs over the merged code. The librarian writes the Decision page, the History lines and the statuses set `pending`, and no other text of a joined page. The joined texts of the conflicted pages, and the lines of `log.md` and `tags.md` that git joins, are what a merge of `main` writes into `vault/wiki/` besides the script.
6. The pull request into `main` follows `/sprint-close`, so that it holds the whole closed sprint. For the owner's sprint, the opening Case of the next sprint opens and merges it, as `.claude/skills/sprint-open/SKILL.md` sets it. Another person runs `git push` and `gh pr create --base main` after the close, and the owner reviews it by `/pr-review`.
<!-- /rule-skill-merge-main -->

## History

- 2026-10-13 created · [[decision-case-790]]
- 2026-10-13 estimate estimate-skill-merge-main-joins-a-conflicted-page added · [[decision-case-790]]
- 2026-10-13 updated: ships in the clean version (case 804) · [[decision-case-804.5]]
- 2026-10-15 reworded: `uv run guppi` → `uv run --project .guppi guppi` · [[decision-case-819.1]]
- 2026-10-15 updated: core taken off while the page is draft; a Case gives it back once it is built · [[decision-case-822.8]]
- 2026-11-26 updated: a merge Case sets no passed one-off Estimate pending · [[decision-case-1063.3]]
- 2026-12-01 updated: a merge Case moves the merge line of the sprint page to Closed and creates two one-off Estimates of the sprint page that check the merge in its session · [[decision-case-1122.3]]
- 2026-12-01 updated: step 3 takes the base from the commits of main on GitHub, not the local origin/main, stops on a cut file list, and the commands run in Bash · [[decision-case-1123]]
- 2026-12-01 estimate estimate-skill-merge-main-takes-the-base-from-github added · [[decision-case-1123]]
- 2026-12-01 updated: /merge-main runs at any time during the sprint and from /sprint-close; the merge Case takes a merge line out of the milestone only where one stands · [[decision-case-1124.4]]

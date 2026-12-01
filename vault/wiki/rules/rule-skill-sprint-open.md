---
type: rule
kind: Leaf
purpose: Prevents the next sprint from opening without a goal, a Definition of done, a first milestone, its close line and a look at the backlog, while the text that asks for them stays out of the sessions that open no sprint
status: built
enforcement: render
implementation_ref: [.guppi/guppi/sprint.py, .guppi/tests/test_sprint.py, .claude/settings.json]
governs: .claude/skills/sprint-open/SKILL.md
render_mode: full
parent: "[[rule-session-start]]"
estimates: ["[[estimate-skill-sprint-open-asks-the-opening-questions]]", "[[estimate-skill-sprint-open-starts-at-hi]]", "[[estimate-skill-sprint-open-merges-the-closed-sprint-branch]]", "[[estimate-skill-sprint-open-refuses-a-taken-sprint-id]]", "[[estimate-skill-sprint-open-asks-the-goal-as-an-open-question]]", "[[estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit]]"]
origin: raw/2026-10-08/2352/ledger.md#case-743.6
sprint: migration
created: 2026-10-08
tags: [sprint, workflow, harness]
core: true
---

## Purpose

Prevents the next sprint from opening without a goal, a Definition of done, a first milestone, its close line and a look at the backlog, while the text that asks for them stays out of the sessions that open no sprint. The skill sets what the opening Case asks, apart from `orchestration.md`, which every session loads (until case 743 nothing set it, and the steps of the turn of a sprint stood in `orchestration.md`). The skill loads only in the session that opens a sprint: the `UserPromptSubmit` hook `guppi sprint --hi` tells the agent at `/hi` to start it when `vault/wiki/sprint.md` marks the last sprint closed, as [[rule-sprint]] sets it (case 743.5), and the person may type it too. The sprint is built from the person's own account of the work, asked before anything else, and the main agent proposes the id from it (as set in case 1018.1). The backlog is not gone through: the opening Case says how many items it holds and asks whether to take any (case 743.6). The close line it writes starts [[rule-skill-sprint-close]] in the session that closes the sprint.

## Render

<!-- rule-skill-sprint-open -->
---
name: sprint-open
description: "Open the next sprint. Run it when the hook on /hi says that no sprint is open, or when the person types /sprint-open."
---

No sprint is open: the first heading of `vault/wiki/sprint.md` marks the last sprint closed. This session opens the next one. The ledger hook refuses each decision line but a `defer` until a `create` of a page `entity-sprint-<id>` stands, so the opening Case is the first Case the session ratifies, but for the setup Case of `rule-morph`: while `guppi.toml` holds `setup_done = false`, `/setup` builds that Case first, the ledger hook writes its lines, and the reply that acknowledges it asks the person the open question on what the sprint is to build, which this skill then takes as answered and does not ask again (as set in case 1017.6). It also refuses that `create` when a live or archived sprint page already holds the id: ask the person for another id, and send the opening Case back to its `case-guppi` to be built again under it (case 788.1).

1. Assemble no Frontier yet: the opening Case comes first, and no other item of the session is taken up before the person ratifies it (case 769.1).
2. Ask the person first, in one plain question with no options, what they want to build in this sprint, how they see it and what should happen; where the reply that acknowledges the setup Case of `rule-morph` asked that question in this session, take the person's answer to it and do not ask it again (as set in case 1018.1). Right after the answer, propose in one plain question an id of the sprint worded from the answer, which the person confirms or replaces with another; the id names the page `entity-sprint-<id>`, the branch of the sprint and every Case id of the sprint, starts with the GitHub name of its author that `gh api user --jq .login` prints, such as `kir-plugin`, and holds lower-case letters, digits and hyphens and no dot (as set in case 1018.1). Then dispatch `case-guppi` at once for the line `open the next sprint` of the brief, as `vault/wiki/orchestration.md` sets it, with the Case id `<id>-1`, the id of the sprint and the person's answer to the first question word for word, and write into the prompt of the call that the opening Case builds the sprint from that answer and asks the person, in its rounds, only what the answer leaves open (case 788.3, as set in case 1018.1):
   - its goal in one sentence, the `purpose` and the `## Purpose` of the page, which the opening Case words from the person's answer alone and puts to the person in no question of its rounds, since the person corrects it at the showing of the Case; no word of it comes from the vault or from the description of the project that `CLAUDE.md` holds (as set in case 1018.2);
   - its Definition of done, one Estimate per condition, which the page lists in `estimates`;
   - the first milestone and its items, under `## Milestones`;
   - whether to take any item of `vault/wiki/backlog.md` into the sprint: the Case says how many items the file holds, and goes through no item the person does not name.
3. Write into the same prompt that the opening Case writes, as the last item of the last milestone of the page, the line ``- the close of `<id>` — `/sprint-close`, a session of its own``, so that the session that closes the sprint starts `/sprint-close` from the close line. The opening Case writes no line for the merge of `{{main_branch}}` into the branch of the sprint: `/sprint-close` starts `/merge-main`, where the project holds `.claude/skills/merge-main/SKILL.md`, when the branch does not hold `{{main_branch}}` after the last work of the sprint (as set in case 1124.3).
4. The main branch of this project is `{{main_branch}}`, but in a session that ratified the setup Case of `rule-morph` it is the name that the `update` of `rule-guppi-config` of that Case sets, since `guppi.toml` and this skill take that name only at the librarian's run of the session; where this step names `{{main_branch}}`, it means the main branch so found. Write into the same prompt that name, the branch that `/hi` printed under `Branch:`, where that branch is `{{main_branch}}` whether it holds a commit, which it does when `git rev-parse --verify --quiet HEAD` prints a hash, and whether the person is the owner of the repository: the login that `gh api user --jq .login` prints is the one that `gh repo view --json owner --jq .owner.login` prints. When the branch is not `{{main_branch}}`, the closed sprint ran on it, and the opening Case holds as its first task lines, in this order, `<id>` the id of the new sprint:
   - for the owner, one task line that opens with `stop:` and runs `git push -u origin <branch>`, `gh pr create --base {{main_branch}} --fill`, `gh pr checks <branch> --watch` and `gh pr merge <branch> --merge`, which push the closed branch, open its pull request into `{{main_branch}}`, wait until its checks pass and merge it with a merge commit, never with `--admin`; then `git fetch origin`, `git switch {{main_branch}}`, `git merge --ff-only origin/{{main_branch}}`, `git switch -c <id>` and `git branch -d <branch>`, so that the local `{{main_branch}}` follows `origin/{{main_branch}}`; no Case reviews this pull request, since each change of the closed sprint was ratified in its own session;
   - for an author who is not the owner, one task line that opens with `stop:` and runs `git push -u origin <branch>` and, when `gh pr view <branch>` shows no open pull request, `gh pr create --base {{main_branch}} --fill`; then `git switch -c <id>` and `git branch -d <branch>`, so that the branch `<id>` starts from the closed branch and keeps its work until the owner merges the pull request, by `/pr-review` where the project holds `.claude/skills/pr-review/SKILL.md`.

   The Spec holds the opening Case first, so Work Mode runs them before any other task, and the rest of Work Mode runs on the branch `<id>`. Work Mode stops before the task line that opens with `stop:` and runs it after the person's word. The opening Case does not merge `{{main_branch}}` into the closed branch: `/sprint-close` closes no sprint whose branch does not hold `{{main_branch}}`, so `{{main_branch}}` was merged into it before the close (as set in case 789.1). A refusal of a `git` or `gh` command of these tasks, `gh pr checks --watch` on a red check and `gh pr merge` on a pull request that cannot be merged among them, is a stop on the sixth condition of `vault/wiki/where-to-stop.md`. When the branch is `{{main_branch}}`, the opening Case holds as its first task line one line that runs `git switch -c <id>`, and no merge or deletion task: Work Mode runs that line before any other task and the rest of the Spec on the branch `<id>`, and a refusal of it is a stop on the sixth condition of `vault/wiki/where-to-stop.md`; the line opens with no `stop:`, since git can undo a local branch (as set in case 1034.1). Where `{{main_branch}}` holds no commit yet, as in a project made by `git init`, that line first adds the line `.claude/settings.local.json` to `.git/info/exclude`, the local list of ignored files of the repository, which is never committed, then runs `git add -A` and `git commit -m "chore: first commit"` and then `git switch -c <id>`, so that the working tree as it stands, but the personal settings file of Claude Code, becomes the first commit of `{{main_branch}}`, `{{main_branch}}` exists as a branch and the branch `<id>` starts from that commit; the line still opens with no `stop:`, since git can undo a local commit too, and no task of the opening Case pushes `{{main_branch}}` to a remote (as set in cases 1109 and 1113). The opening Case puts no question on the merge or the branch to the person (case 775.1).
5. The skill decides none of the answers: the main agent asks the person what to build in the sprint and proposes the id, which the person confirms or corrects, and `case-guppi` puts each other question to the person, and the person ratifies the opening Case as any other. Before the reply that acknowledges it, assemble and write the Frontier as `/hi` sets it, the items of the first milestone of the opening Case among its Cases; that reply shows it, as `vault/wiki/orchestration.md` sets that reply (case 769.4).
<!-- /rule-skill-sprint-open -->

## History

- 2026-10-09 created · [[decision-case-743.6]]
- 2026-10-09 estimate estimate-skill-sprint-open-asks-the-opening-questions added · [[decision-case-743.6]]
- 2026-10-09 estimate estimate-skill-sprint-open-starts-at-hi added · [[decision-case-743.7]]
- 2026-10-09 updated: the parent is rule-session-start, as case 743.6 set it (case 746.1) · [[decision-case-746.1]]
- 2026-10-09 status: draft → built · cascade
- 2026-10-10 updated: the opening Case comes before any Frontier, and the reply that acknowledges it brings the Frontier (case 769.1) · [[decision-case-769.1]]
- 2026-10-10 deferred · [[decision-case-771]]
- 2026-10-11 defer by decision-case-771 superseded · [[decision-case-775.1]]
- 2026-10-11 updated: the opening Case of a sprint merges the closed sprint's branch into main by a fast-forward and moves the work to a branch named by the new sprint · [[decision-case-775.1]]
- 2026-10-11 estimate estimate-skill-sprint-open-merges-the-closed-sprint-branch added · [[decision-case-775.1]]
- 2026-10-13 updated: the ledger hook refuses the create of a sprint page whose id a live or archived sprint page holds, and the opening Case is built again under another id (case 788.1) · [[decision-case-788.1]]
- 2026-10-13 estimate estimate-skill-sprint-open-refuses-a-taken-sprint-id added · [[decision-case-788.1]]
- 2026-10-13 updated: the opening Case of a sprint pushes the closed sprint and opens its pull request into main; for the owner it merges it after its checks pass; the last milestone names /merge-main before the close · [[decision-case-789.1]]
- 2026-10-13 updated: the main agent asks the sprint id before the dispatch, and the opening Case is Case <id>-1 (case 788.3) · [[decision-case-788.3]]
- 2026-10-13 updated: ships in the clean version (case 804) · [[decision-case-804.5]]
- 2026-10-14 updated: each pointer stands in a bracket of its own, the link to rule-sprint outside it · [[decision-case-809]]
- 2026-10-15 reworded: `guppi/` → `.guppi/guppi/` · [[decision-case-819.1]]
- 2026-10-15 reworded: `tests/` → `.guppi/tests/` · [[decision-case-819.1]]
- 2026-10-29 updated: the opening Case writes the merge line of /merge-main and names /pr-review only where the skill stands in the project (case 897.1) · [[decision-case-897.1]]
- 2026-10-29 deferred · [[decision-case-910]]
- 2026-10-31 defer by decision-case-910 superseded · [[decision-case-952]]
- 2026-10-31 updated: the opening Case asks the goal of the sprint by options taken only from the description of the project and an option in the person's own words, which it recommends, and offers no goal made up from the vault · [[decision-case-952]]
- 2026-10-31 estimate estimate-skill-sprint-open-asks-the-goal-as-an-open-question added · [[decision-case-952]]
- 2026-11-03 updated: the setup Case comes before the opening Case, and its acknowledging reply asks what the sprint is to build · [[decision-case-1017.6]]
- 2026-11-03 updated: the opening asks the person first what to build in the sprint, the main agent proposes the id from the answer, and the opening Case is built from it · [[decision-case-1018.1]]
- 2026-11-03 status: built → draft · cascade
- 2026-11-03 status: draft → built · cascade
- 2026-11-20 updated: on main the opening Case makes the branch of the sprint by its first task, with no stop · [[decision-case-1034.1]]
- 2026-11-26 updated: the merge and branch tasks of the opening Case name the main branch by {{main_branch}}, or, in the session of the setup Case, by the name that Case sets, which goes into the prompt of the opening Case · [[decision-case-1070.4]]
- 2026-11-30 updated: on an unborn main branch the first task line of the opening Case makes the first commit before git switch -c · [[decision-case-1109]]
- 2026-11-30 estimate estimate-skill-sprint-open-gives-an-unborn-main-branch-a-first-commit added · [[decision-case-1109]]
- 2026-11-30 updated: the first commit on an unborn main branch adds .claude/settings.local.json to .git/info/exclude before git add -A · [[decision-case-1113]]
- 2026-12-01 updated: the opening Case writes no merge line; /sprint-close starts the merge of the main branch · [[decision-case-1124.3]]

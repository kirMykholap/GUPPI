---
type: estimate
kind: QA
status: passed
target: "[[rule-skill-sprint-open]]"
purpose: Whether /sprint-open has the opening Case write the close line last, with no /merge-main line, push the closed sprint's branch and open its pull request into the main branch after the person's word, merge it with a merge commit after its checks pass when the person is the owner, and move the work to a branch named by the new sprint, as the first tasks of Work Mode, with a stop on a refusal, and on the main branch make that branch by one first task with no stop
method: "by hand: the Render of rule-skill-sprint-open, in .claude/skills/sprint-open/SKILL.md or, before the render writes that file, in the Spec that changes it, read against the Criterion"
checked: 2026-12-01
origin: raw/2026-10-10/2350/ledger.md#case-775.1
sprint: plugin
created: 2026-10-10
tags: [sprint, git, workflow]
---

## Criterion

When:
The main agent starts `/sprint-open` of `.claude/skills/sprint-open/SKILL.md`, rendered from `rule-skill-sprint-open`, and dispatches `case-guppi` for the opening Case of the next sprint; Work Mode then runs the tasks of `raw/<date>/<hi HHMM>/spec.md`.

Then:
The prompt of the call names the branch that `/hi` printed under `Branch:` from `.claude/skills/hi/SKILL.md`, and whether the person is the owner of the repository: the login that `gh api user --jq .login` prints is the one that `gh repo view --json owner --jq .owner.login` prints.
**＋** In these lines `<main>` is the main branch, the name that the key `main_branch` of `guppi.toml` sets.
**＋** The opening Case writes the line ``- the close of `<id>` — `/sprint-close`, a session of its own`` as the last item of the last milestone of `entity-sprint-<id>`.
**＋** When that branch is not `<main>` and the person is the owner, the opening Case holds as its first tasks, in this order, one task that opens with `stop:` and runs `git push -u origin <branch>`, `gh pr create --base <main> --fill`, `gh pr checks <branch> --watch` and `gh pr merge <branch> --merge`; then `git fetch origin`, `git switch <main>`, `git merge --ff-only origin/<main>`, `git switch -c <id>` and `git branch -d <branch>`, `<id>` the id of the new sprint.
**＋** When that branch is not `<main>` and the person is not the owner, the opening Case holds as its first tasks one task that opens with `stop:` and runs `git push -u origin <branch>` and, when `gh pr view <branch>` shows no open pull request, `gh pr create --base <main> --fill`; then `git switch -c <id>` and `git branch -d <branch>`, so that the branch `<id>` starts from the closed branch and keeps its work until the owner merges it, by `/pr-review` where the project holds `.claude/skills/pr-review/SKILL.md`.
**＋** When that branch is `<main>`, the opening Case holds as its first task line one line that runs `git switch -c <id>`, which opens with no `stop:`.
**＋** Work Mode runs these tasks before any other task of the Spec, stops before the task that opens with `stop:`, on the fourth condition of `vault/wiki/where-to-stop.md`, runs it after the person's word, and runs the rest of the Spec on the branch `<id>`.
**－** The opening Case writes no line that names `/merge-main`: `/sprint-close` of `.claude/skills/sprint-close/SKILL.md` starts the merge of `<main>` into the branch when the branch does not hold it.
**－** The owner's pull request is merged only after its checks pass, with a merge commit and never with `--admin`, and no Case reviews it: each of its changes was ratified in its own session.
**－** The opening Case does not merge `<main>` into the closed branch.
**－** When a `git` or `gh` command of these tasks refuses, among them `gh pr checks --watch` on a red check and `gh pr merge` on a pull request that cannot be merged, the agent stops on the sixth condition of `vault/wiki/where-to-stop.md`, shows what stopped it, and goes on from where it stopped after the person's answer.
**－** When that branch is `<main>`, the opening Case holds no merge or deletion task.
**－** The opening Case puts no question on the merge or the branch to the person.

## Result

2026-12-01, Retro of session 0033, the Render of rule-skill-sprint-open (vault/wiki/rules/rule-skill-sprint-open.md with the replace pair of Case 1124.3 in vault/raw/2026-12-01/0033/spec.md, its old string found once by grep -cF) read against the Criterion: step 3 writes the close line last and, in place of the merge line, says the opening Case writes no line for the merge, /sprint-close starting /merge-main; step 4 still holds the owner's and the other author's task lines, the stop before the stop: task, no merge of the main branch into the closed branch, the stop on the sixth condition, one git switch -c task and no merge or deletion task on the main branch, and no question to the person

## History

- 2026-10-11 created · [[decision-case-775.1]]
- 2026-10-11 status: pending → passed · raw/2026-10-10/2350/ledger.md#L10
- 2026-10-13 updated: the Criterion replaced whole — the opening Case pushes the closed sprint and opens its pull request; the owner's is merged after its checks pass; /merge-main stands before the close line · [[decision-case-789.1]]
- 2026-10-13 status: pending → passed · raw/2026-10-12/2349/ledger.md#L54
- 2026-10-15 updated: the pointer of the method stands in a bracket at its end · [[decision-case-823.1]]
- 2026-10-17 updated: the method reads the Render where it lives, with no past moment · [[decision-case-875]]
- 2026-10-29 updated: the Criterion replaced whole — the /merge-main line only where the project holds that skill, and /pr-review named the same way · [[decision-case-897.1]]
- 2026-10-29 status: pending → passed · raw/2026-10-28/2312/ledger.md#L27
- 2026-11-20 updated: the Criterion replaced whole — on main the opening Case makes the branch of the sprint by its first task, with no stop · [[decision-case-1034.1]]
- 2026-11-20 status: pending → passed · raw/2026-11-04/0807/ledger.md#L55
- 2026-11-26 updated: the purpose names the main branch in words · [[decision-case-1070.6]]
- 2026-11-28 updated: the Criterion replaced whole — it names the main branch by its setting, not as main · [[decision-case-1098.4]]
- 2026-11-28 status: pending → passed · raw/2026-11-28/1722/ledger.md#L39
- 2026-12-01 updated: the Criterion replaced whole — the opening Case writes no /merge-main line · [[decision-case-1124.3]]
- 2026-12-01 status: pending → passed · raw/2026-12-01/0033/ledger.md#L13

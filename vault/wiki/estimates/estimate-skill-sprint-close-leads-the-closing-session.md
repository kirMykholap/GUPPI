---
type: estimate
kind: QA
status: passed
target: "[[rule-skill-sprint-close]]"
purpose: Whether /sprint-close runs its commands in Bash, stops when gh api fails, on a branch that does not hold the main branch on GitHub starts /merge-main in its session where the project holds that skill and leaves the close for a later session, stops in a session that ratified another Case, and otherwise puts off the other Cases lines, sorts the readings and has the closing Case built with the close line, while orchestration.md no longer holds the steps of the closing session
method: "by hand: the Render of rule-skill-sprint-close, in .claude/skills/sprint-close/SKILL.md or, before the render writes that file, in the Spec that changes it, and vault/wiki/orchestration.md read against the Criterion"
checked: 2026-12-01
origin: raw/2026-10-08/2352/ledger.md#case-743.8
sprint: migration
created: 2026-10-08
tags: [sprint, workflow, harness]
---

## Criterion

When:
The person takes up on the Frontier the line of the sprint that names `/sprint-close`, and the main agent starts the skill `/sprint-close` of `.claude/skills/sprint-close/SKILL.md`, rendered from `rule-skill-sprint-close`, on `PreToolUse Skill`, or the person types `/sprint-close` on `UserPromptSubmit`.

Then:
Writing nothing into `.git`, the main agent first runs, in the Bash tool as each command of the skill, `gh api repos/{owner}/{repo}/commits/<main> --jq .sha`, `<main>` the main branch, the name that the key `main_branch` of `guppi.toml` sets, which prints `<hash>`, and `git merge-base --is-ancestor <hash> HEAD`. When `gh api` fails, it shows the output, closes the close line `[-] … · sprint · defer`, and the skill stops.
**＋** When the second exits other than 0, the main agent closes the close line `[-] … · sprint · defer` and the skill stops; the close line stays on the sprint page for a later session.
**＋** In that case, where `.claude/skills/merge-main/SKILL.md` stands and the session's ledger holds no decision line other than a `defer`, the main agent starts `/merge-main` of that file in the same session, and its merge Case is the one Case of the session; otherwise it tells the person to bring the branch up to `<main>` first, in a session of its own.
**＋** When the branch holds `<main>` and the session's ledger holds a decision line other than a `defer`, the main agent closes the close line `[-] … · sprint · defer`, tells the person that the close needs a session of its own, and the skill stops.
**＋** Otherwise the main agent closes each other open line under `## Cases` of `frontier.md` by the closer of its source put off, the person's pick of the close line standing as the words that ratify each short-form defer, leaves the lines under `## Work` and `## Ask` open, and shows the Frontier.
**＋** It sorts the Estimates that stand `pending` or `failed` into groups by the kind of moment their `method` names and dispatches `case-guppi` for the closing Case with the groups in the prompt, and the closing Case names the groups in its `context`, holds one `by hand` task per moment that Work Mode sets up and one `read` line per Estimate, and holds the task line `uv run --project .guppi guppi sprint-close --sprint <id> --apply` with the person's choice for each Estimate still unread.
**＋** Work Mode takes each reading whose moment came and neither runs nor ticks the close line; the librarian runs it, as `.claude/agents/librarian-guppi.md` sets it.
**＋** `vault/wiki/orchestration.md` holds no paragraph on the closing session, names the two skills in one sentence, and counts the start of `/sprint-close` among the moments of a short-form defer.
**－** In a session where the close goes on, besides the closing Case the session ratifies only the Cases that prepare its readings.
**－** The closing Case holds no task line for the merge of the sprint's branch into `<main>`: the opening Case of the next sprint holds the merge, as `.claude/skills/sprint-open/SKILL.md` sets it.

## Result

2026-12-01, Retro of session 0033, the Render of rule-skill-sprint-close (vault/wiki/rules/rule-skill-sprint-close.md with the four replace pairs of Case 1124.2 in vault/raw/2026-12-01/0033/spec.md, each old string found once on the page by grep -cF) and vault/wiki/orchestration.md read against the Criterion: step 1 names the Bash tool; a gh api failure closes the close line as put off, starts no other skill and stops; a branch that does not hold the main branch closes the line as put off and starts /merge-main in the session where the skill stands and the ledger holds no decision line other than a defer, otherwise tells the person; the ledger check stops a session that ratified another Case; steps 2 to 4 put off the other Cases lines, leave Work and Ask open, sort the readings and dispatch the closing Case; orchestration.md names the two skills in one sentence and counts the start of /sprint-close among the moments of a short-form defer

## History

- 2026-10-09 created · [[decision-case-743.8]]
- 2026-10-09 status: pending → failed · raw/2026-10-08/2352/ledger.md#L38
- 2026-10-09 updated: sent back for a reading at the Retro of the session of case 746, the Criterion unchanged; the moment of the old method passed unread (case 746.3) · [[decision-case-746.3]]
- 2026-10-09 status: pending → passed · raw/2026-10-09/0200/ledger.md#L18
- 2026-10-11 updated: the Criterion replaced whole — the closing Case holds no merge line, the opening Case of the next sprint holds the merge · [[decision-case-775.2]]
- 2026-10-11 status: pending → passed · raw/2026-10-10/2350/ledger.md#L11
- 2026-10-13 updated: the Criterion replaced whole — /sprint-close refuses while the branch does not hold origin/main · [[decision-case-791]]
- 2026-10-13 status: pending → passed · raw/2026-10-12/2349/ledger.md#L56
- 2026-10-15 reworded: `uv run guppi` → `uv run --project .guppi guppi` · [[decision-case-819.1]]
- 2026-10-15 updated: the pointer of the method stands in a bracket at its end · [[decision-case-823.1]]
- 2026-10-17 updated: the method reads the Render where it lives and the closed sprint page, with no past moment · [[decision-case-875]]
- 2026-10-17 updated: the Criterion replaced whole — the step before the close said without the skill merge-main, and no line on the close line of a closed sprint of the repository of GUPPI; the method reads no archived sprint page · [[decision-case-880.16]]
- 2026-10-17 status: pending → passed · raw/2026-10-17/1805/ledger.md#L73
- 2026-11-26 updated: the purpose names the main branch in words · [[decision-case-1070.6]]
- 2026-11-28 updated: the Criterion replaced whole — it names the main branch by its setting, not as main · [[decision-case-1098.5]]
- 2026-11-28 status: pending → passed · raw/2026-11-28/1722/ledger.md#L40
- 2026-12-01 updated: the Criterion replaced whole — on a branch that does not hold the main branch, /sprint-close starts /merge-main and the close waits for a later session · [[decision-case-1124.2]]
- 2026-12-01 status: pending → passed · raw/2026-12-01/0033/ledger.md#L12

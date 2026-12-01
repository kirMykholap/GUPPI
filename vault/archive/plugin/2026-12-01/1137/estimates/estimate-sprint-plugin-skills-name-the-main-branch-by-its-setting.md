---
type: estimate
kind: QA
status: archived
target: "[[entity-sprint-plugin]]"
purpose: Whether the Renders of the skills that ship name the main branch by {{main_branch}}, or, in the session of a ratified setup Case, by the name that Case sets, which /sprint-open writes into the prompt of the opening Case, their files by the name that rule-guppi-config sets, and the Purposes of rule-git-context and rule-work-mode by words
method: "by hand, at the Retro of the session that sets this method: a Grep of the pages and the files the Criterion names for main and for {{main_branch}}, and the output of uv run --project .guppi guppi render --check, read against the Criterion, recorded in the estimate line"
checked: 2026-11-28
origin: raw/2026-11-26/1515/ledger.md#case-1070.4
sprint: plugin
created: 2026-11-26
tags: [sprint, git, harness]
once: true
---

## Criterion

When:
After the librarian's run that rendered the files of `rule-git-context`, `rule-skill-sprint-open`, `rule-skill-sprint-close`, `rule-work-mode` and `rule-where-to-stop` with `{{main_branch}}`, someone reads the `## Render` and the `## Purpose` of those rules, and the files that `guppi render` writes from them.

Then:
Each place where those Renders name the main branch of the project, in prose or in a `git` or `gh` command, writes `{{main_branch}}`.
**＋** The file each of them governs writes there the value of `main_branch` that the `## Render` of `rule-guppi-config` sets, and `uv run --project .guppi guppi render --check` exits 0.
**＋** Step 4 of the Render of `rule-skill-sprint-open` says that, in a session that ratified the setup Case of `rule-morph`, the main branch of that step is the name that the `update` of `rule-guppi-config` of that Case sets, and that the step writes that name into the prompt of the opening Case beside the branch of `Branch:`.
**＋** The paragraph of the Render of `rule-work-mode` on the branch and the fifth condition of `rule-where-to-stop` say that, where the Spec holds the setup Case of `rule-morph`, the main branch is the name that its `update` of `rule-guppi-config` sets.
**＋** The `## Purpose` of `rule-git-context` and of `rule-work-mode` names the main branch in words, not as `main`.
**－** The `gh` placeholders `{owner}` and `{repo}` of `rule-skill-sprint-close` stay as they are.

## Result

2026-11-28, Retro of session 1134, a script over the `## Render` of rule-git-context, rule-skill-sprint-open, rule-skill-sprint-close, rule-work-mode and rule-where-to-stop for the word main not in "main branch", "main agent", "/merge-main" or `{{main_branch}}`: 0 hits in each, `{{main_branch}}` 2, 15, 5, 5 and 1 times; the files they govern (.claude/skills/hi, sprint-open, sprint-close, work SKILL.md and vault/wiki/where-to-stop.md) write `main` there, the value of `main_branch = "main"` in guppi.toml; `uv run --project .guppi guppi render --check` exit 0, no line; step 4 of sprint-open says that in a session that ratified the setup Case of rule-morph the main branch is the name its update of rule-guppi-config sets, and writes that name into the same prompt beside the branch of `Branch:`; the paragraph of /work on the branch and the fifth condition of where-to-stop say the same of a Spec with the setup Case; the Purposes of rule-git-context and rule-work-mode: 0 hits; `{owner}/{repo}` stands once in rule-skill-sprint-close and in its SKILL.md

## History

- 2026-11-26 created · [[decision-case-1070.4]]
- 2026-11-28 updated: the When of the Criterion names the render it waits for, its Then kept word for word, and the method read at the Retro of this session, so that the reading is taken before the close · [[decision-case-1095.3]]
- 2026-11-28 status: pending → passed · raw/2026-11-28/1134/ledger.md#L19
- 2026-12-01 status: passed → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

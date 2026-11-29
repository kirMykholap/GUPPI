---
type: estimate
kind: QA
status: pending
target: "[[entity-sprint-plugin]]"
purpose: Whether /retro, called by the agent at the end of /work in the Claude Code CLI, loads whatever guppi test and guppi style find, its lines Tests and Style each ending with the line that names the exit code
method: "by hand, after the librarian's run of the session that sets this method and a later call of /retro by the agent at the end of /work in the Claude Code CLI, in the repository of GUPPI or in a project installed from a copy that uv run --project .guppi guppi ship --allow-draft wrote after that run, its .claude/skills/retro/SKILL.md holding the allowed-tools line of its three commands: the transcript of that session under ~/.claude/projects/ read against the Criterion, the skill loaded and its lines Tests and Style each ending with the line exit code: <n>, recorded in the estimate line with the transcript named"
checked: 2026-11-28
origin: raw/2026-11-26/2333/ledger.md#case-1072.2
sprint: plugin
created: 2026-11-26
tags: [sprint, session, harness]
once: true
---

## Criterion

When:
In the Claude Code CLI, after the librarian's run of the session that last replaced this Criterion, the agent calls `/retro` of `.claude/skills/retro/SKILL.md` on `PreToolUse Skill` at the end of `/work`, in the repository of GUPPI or in a project installed from a copy that `uv run --project .guppi guppi ship --allow-draft` wrote after that run.

Then:
The skill loads, whatever `uv run --project .guppi guppi test` and `uv run --project .guppi guppi style` find.
**＋** Its lines Tests and Style each come back with the output of its command and a last line `exit code: <n>`, and the agent takes each failing test and each style finding from them.
**－** A call of a `.claude/skills/retro/SKILL.md` whose frontmatter holds no `allowed-tools` line of its three commands is no reading of this check.

## Result

2026-11-28, the same transcript, the Skill call of retro by the agent at the end of /work, entrypoint cli: the skill loaded, but its lines Tests and Style came back as the placeholders "[output of command 1, uv run --project .guppi guppi test --exit-zero]" and "[output of command 2, …]" under a preamble "Run these 3 commands first, exactly as written", with no output of the commands and no line exit code: <n>; the agent ran the commands itself by a Bash call

## History

- 2026-11-27 created · [[decision-case-1072.2]]
- 2026-11-28 status: pending → failed · raw/2026-11-28/1722/ledger.md#L15
- 2026-11-29 updated: the Criterion replaced whole — the reading takes a call after the allowed-tools line of /retro, in a project whose skill holds that line; the method set again with the same limits · [[decision-case-1104]]

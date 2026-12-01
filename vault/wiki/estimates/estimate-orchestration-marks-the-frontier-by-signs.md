---
type: estimate
kind: QA
status: passed
target: "[[rule-orchestration]]"
purpose: "Whether each line of the Frontier that a reply of the main agent shows stands with the sign of its kind after its box — C, W, A, a stop line, a closed line and the folded closed lines — and the line Backlog: N items with 📦 before its first word, the first reply of /hi included, while frontier.md holds no sign"
method: "by hand at Retro of the session that changes it: the new Render of rule-orchestration and the update of rule-skill-hi in the Spec, read against the Criterion, recorded in the estimate line"
checked: 2026-11-30
origin: guppi
sprint: guppi
created: 2026-12-01
tags: [session, workflow]
core: true
---

## Criterion

When:
The main agent shows the lines of `raw/<date>/<hi HHMM>/frontier.md` as a checklist in a reply, with `vault/wiki/orchestration.md` rendered from `rule-orchestration` and `.claude/skills/hi/SKILL.md` rendered from `rule-skill-hi`.

Then:
Each line stands with the sign of its kind after its box: 🧩 for a `C` line, 🔧 for a `W` line, ❓ for an `A` line.
**＋** An `A` line of the source `stop` takes ⛔ in place of ❓.
**＋** A closed line takes ✅, and so does the line that folds the closed lines.
**＋** The line `Backlog: N items`, which has no box, stands with 📦 before its first word, in each such reply and in the first reply of `/hi`.
**＋** The id and the rest of each line follow the sign as `frontier.md` holds them.
**－** `raw/<date>/<hi HHMM>/frontier.md` holds no sign, the line `Backlog: N items` included, so `FRONTIER_LINE` of `.guppi/guppi/generate.py` reads the id of each line as before.
**－** But for the signs, the first reply of `/hi` shows its Frontier in the form `rule-skill-hi` sets.

## Result

2026-11-30, passed in the repository of GUPPI.

## History

- 2026-12-01 shipped with GUPPI

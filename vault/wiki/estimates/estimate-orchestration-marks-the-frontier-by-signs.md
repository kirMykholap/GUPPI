---
type: estimate
kind: QA
status: passed
target: "[[rule-orchestration]]"
purpose: "Whether each line of the Frontier that a reply of the main agent shows stands with the sign of its kind after its box — C, W, A, a stop line, a closed line and the folded closed lines — and the line Backlog: N items with 📦 before its first word, the first reply of /hi included, while frontier.md holds no sign"
method: "by hand at Retro of the session that changes it: the new Render of rule-orchestration and the update of rule-skill-hi in the Spec, read against the Criterion, recorded in the estimate line"
checked: 2026-11-30
origin: raw/2026-11-27/0947/ledger.md#case-1078.3
sprint: plugin
created: 2026-11-27
tags: [session, workflow]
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

2026-11-30, by hand at Retro: the update of rule-orchestration and of rule-skill-hi of Case 1120 in vault/raw/2026-11-30/1355/spec.md against its Criterion there: the replace of rule-orchestration keeps the sentence of the signs (🧩 C, 🔧 W and the fold of open W lines, ❓ A, ⛔ an A line of the source stop, ✅ a closed line and the fold of closed lines, the id and the rest after the sign, frontier.md with no sign since the scripts read the first word after the box as the id), its old text standing at the end of vault/wiki/orchestration.md, and adds that the line Backlog: N items stands with 📦 before its first word in each such reply and in the first reply of /hi while frontier.md holds it with no sign; the replace of rule-skill-hi turns "the line `Backlog: N items` last;", which .claude/skills/hi/SKILL.md holds, into the same with the sign orchestration.md sets before its first word, the rest of the first reply's form left as rule-skill-hi sets it

## History

- 2026-11-27 created · [[decision-case-1078.3]]
- 2026-11-27 status: pending → passed · raw/2026-11-27/0947/ledger.md#L32
- 2026-11-30 updated: the Criterion replaced whole — the line Backlog: N items takes 📦 before its first word; the method also reads the update of rule-skill-hi in the Spec · [[decision-case-1120]]
- 2026-11-30 status: pending → passed · raw/2026-11-30/1355/ledger.md#L17

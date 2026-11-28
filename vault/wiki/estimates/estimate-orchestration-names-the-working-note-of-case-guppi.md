---
type: estimate
kind: QA
status: passed
target: "[[rule-orchestration]]"
purpose: Whether the main agent knows from orchestration.md that case-guppi keeps a working note beside each Case, also with no Case, takes it for no stray file that goes to the archive with its session folder, and asks nobody where it goes
method: by hand, at the Retro of the session that changes it, the new Render of rule-orchestration in the Spec read against the Criterion, recorded in the estimate line
origin: guppi
sprint: guppi
created: 2026-11-28
tags: [session, harness]
core: true
---

## Criterion

When:
With `vault/wiki/orchestration.md` rendered from `rule-orchestration`, the main agent meets a file `raw/<date>/<hi HHMM>/cases/note-<N>.md` that `case-guppi` wrote, in Plan Mode, in Work Mode, or as it writes `handoff.md` by the skill of `rule-handoff` at Retro.

Then:
The main agent holds from `vault/wiki/orchestration.md` that `case-guppi` keeps the working note that `rule-case-build` sets beside the file of the Case it builds, also when it answers with no Case.
**＋** The main agent takes the note for no file of a Case and for no stray file: the note stays where `case-guppi` wrote it and goes to the archive with its session folder, as `rule-raw-archive` sets it.
**＋** The main agent asks the librarian and the person nothing on where the note goes, in `handoff.md` or in the chat.
**－** The main agent does not move, empty or delete the note.

## Result

2026-11-28, passed in the repository of GUPPI.

## History

- 2026-11-28 shipped with GUPPI

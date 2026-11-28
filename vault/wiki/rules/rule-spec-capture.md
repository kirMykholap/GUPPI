---
type: rule
kind: Leaf
purpose: Prevents an approved Spec from existing only in Claude Code's plan file, outside the repository
status: built
enforcement: hook
implementation_ref: [.guppi/guppi/spec.py, .claude/settings.json]
parent: "[[rule-plan-mode]]"
estimates: ["[[estimate-spec-capture-appends]]", "[[estimate-spec-capture-offers-the-fork]]"]
origin: raw/2026-09-09/ledger.md#case-20
sprint: migration
created: 2026-09-09
tags: [session, hooks, harness, workflow]
core: true
---

## Purpose

Prevents an approved Spec from existing only in Claude Code's plan file, outside the
repository. The ledger's decision lines are routing only; their content is the Spec, and
page `origin` fields point at both. A Spec copied by hand is copied late, partially, or
not at all.

The file has three writers: the hook `guppi spec` on `PostToolUse` of `ExitPlanMode`, which appends the approved plan, its title line and the map of its Cases, and then the Cases file beside the plan file, to `raw/<hi date>/<hi HHMM>/spec.md` once, stamped, and rebuilds the map of the new document from its Cases, and, where the Claude Code CLI withholds that approval, on `UserPromptSubmit` when the person types `/approve-spec`, as `uv run --project .guppi guppi spec --typed`, which blocks the prompt while the session is in Plan Mode, before `/pre-spec` or while the check of the plan finds a finding — by the judgment of `gate` of `.guppi/guppi/prespec.py`, the same function the hook of `rule-prespec-hook` runs at `ExitPlanMode` — and with no plan file or no `/hi` of the session, and otherwise appends the plan file of the session in the same way and gives the agent the same line, the skill of `rule-skill-approve-spec` telling the agent to follow it; the `Stop` hook of `rule-spec-write`, which, once the file stands, writes each Case ratified after the approval — its sections replaced, or placed — removes a superseded Case, and writes a Case the reply shows in the short form under `## Deferred` (cases 421.1, 441, 542); and Work Mode, which ticks the boxes of the `tasks` blocks. Beside these three, the map at the head of each approved document of the file that holds one is rebuilt from the Cases of that document by the `Stop` hook of `rule-spec-write` when it writes, places or removes a Case or a defer there, by the hook `uv run --project .guppi guppi ratified --boxes` of the same rule after each edit of the file by the agent, and by the scripts of the librarian's run that tick a line of the file (as set in cases 1085.2 and 1085.3). Having written the Spec, the hook prints the fork as `hookSpecificOutput.additionalContext`, the one shape in which the stdout of a `PostToolUse` hook reaches the agent (case 255),
into the context — `/work`, Work Mode on the Spec, or `/carry` to conserve it — naming the session folder and the Spec file; it blocks nothing: the agent asks the person by `AskUserQuestion` with the two options, the person picks, and the agent calls the skill picked (cases 190.5, 479.1). When the approved plan names the `spec.md` of a conserved Spec — a folder under `vault/raw/` that holds `carry.md` — the hook prints in place of the fork a line that names that folder and tells the agent to call `/box` with it and to ask the person nothing: the person took that Spec at the Frontier, as `rule-spec-box` sets it (case 591). The mechanism lives in the docstring of `.guppi/guppi/spec.py` (case 200.4).

## History

- 2026-09-09 created · raw/2026-09-09/ledger.md#case-20
- 2026-09-10 status: draft → built · cascade
- 2026-09-11 updated: spec.md has two writers: the hook at ExitPlanMode and the agent at Retro under ## Retro · [[decision-case-57]]
- 2026-09-11 status: built → draft · cascade
- 2026-09-12 updated: Work Mode is the third writer of spec.md, ticking boxes only (case 59.3) · [[decision-case-59.3]]
- 2026-09-12 updated: the Deferred heading, written at the close of Plan Mode and at Retro (case 59.5) · [[decision-case-59.5]]
- 2026-09-12 status: draft → built · cascade
- 2026-09-12 updated: the Spec lands in the session's folder raw/<hi date>/<hi HHMM>/ (case 73.2) · [[decision-case-73.2]]
- 2026-09-12 status: built → draft · cascade
- 2026-09-14 status: draft → built · cascade
- 2026-09-16 updated: after writing the Spec the hook prints the fork — Work Mode or /carry — naming the session folder and the Spec file (case 190.5) · [[decision-case-190.5]]
- 2026-09-16 estimate estimate-spec-capture-offers-the-fork added · [[decision-case-190.5]]
- 2026-09-16 status: built → draft · cascade
- 2026-09-16 updated: How it works dropped, its facts and the fork of 190.5 in Purpose; supersedes 196.4 (case 200.4) · [[decision-case-200.4]]
- 2026-09-16 status: draft → built · cascade
- 2026-09-20 updated: the fork line goes to the agent as additionalContext, not as plain stdout (case 255) · [[decision-case-255]]
- 2026-09-20 status: built → draft · cascade
- 2026-09-20 status: draft → built · cascade
- 2026-09-26 updated: the writers of spec.md: the Stop hook of rule-spec-write writes a Case ratified after the approval, removes a superseded one and writes a defer at Retro (case 441.6) · [[decision-case-441.6]]
- 2026-09-26 status: built → draft · cascade
- 2026-09-27 status: draft → built · cascade
- 2026-09-28 updated: the fork is asked by AskUserQuestion with the two options /work and /carry, and the agent calls the skill picked (case 479.1) · [[decision-case-479.1]]
- 2026-09-28 status: built → draft · cascade
- 2026-09-28 status: draft → built · cascade
- 2026-09-30 updated: the Stop hook of rule-spec-write writes a defer-only Case under ## Deferred with no Retro moment; Retro puts nothing off (case 542) · [[decision-case-542]]
- 2026-10-02 updated: a plan that names a conserved Spec gets a line that leads to /box in place of the fork (case 591.3) · [[decision-case-591.3]]
- 2026-10-02 status: built → draft · cascade
- 2026-10-03 status: draft → built · cascade
- 2026-10-13 updated: ships in the clean version (case 804) · [[decision-case-804.5]]
- 2026-10-14 updated: the slug of rule-spec-box stands outside the bracket of its pointer · [[decision-case-809]]
- 2026-10-15 reworded: `guppi/` → `.guppi/guppi/` · [[decision-case-819.1]]
- 2026-10-17 updated: the Spec hook writes under ## Deferred only a Case the reply shows in the short form · [[decision-case-879.1]]
- 2026-10-29 deferred · [[decision-case-909]]
- 2026-10-30 defer by decision-case-909 superseded · [[decision-case-934]]
- 2026-10-30 deferred · [[decision-case-934]]
- 2026-10-31 defer by decision-case-934 superseded · [[decision-case-953]]
- 2026-10-31 updated: the deferred test of the approval of a long plan taken up and run by hand · [[decision-case-953]]
- 2026-11-01 updated: the Spec capture takes the plan file when the person types /approve-spec · [[decision-case-987.1]]
- 2026-11-27 updated: the maps of spec.md are rebuilt by the hooks of rule-spec-write and the scripts that tick it · [[decision-case-1085.1]]
- 2026-11-28 updated: the approval writes the map of the plan and then the Cases file beside it into spec.md · [[decision-case-1087.12]]
- 2026-11-28 status: built → draft · cascade
- 2026-11-28 status: draft → built · cascade

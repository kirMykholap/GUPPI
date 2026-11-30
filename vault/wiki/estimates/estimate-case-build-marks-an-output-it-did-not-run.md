---
type: estimate
kind: QA
status: passed
target: "[[rule-case-build]]"
purpose: Whether case-guppi states what a command or a test prints or how many items a selection takes only with the run behind it or a plain mark that it was not run, takes a count of a list only from the Glob or the Grep that printed it, and gives a task that runs such a command first in Work Mode where the Case rests on it
method: "by hand at Retro of the session that changes it: the new Render of rule-case-build in the Spec, read against the Criterion, recorded in the estimate line"
origin: raw/2026-11-30/1154/ledger.md#case-1115
sprint: plugin
created: 2026-11-30
tags: [session, workflow, harness, case-build]
---

## Criterion

When:
`case-guppi`, with `.claude/agents/case-guppi.md` rendered from `rule-case-build`, builds a Case and states in a round, in `context` or in a text a task writes what a command or a test prints over a state, how many items a selection takes, or how many of the pages or items that a list on a page names are live.

Then:
A claim of what a command or a test prints over a state, or of how many items a selection takes, names the run whose output `case-guppi` read over the same state, such as a reading in the brief or a line of a ledger.
**＋** Otherwise that claim says in plain words that the output was not run, and names what it rests on.
**＋** A count of the pages or items that a list on a page names, such as how many of them are live, names the Glob or the Grep of its own build that printed it.
**＋** Where a task of the Case or its `then` rests on an output that was not run, a task line of the Case runs that command in Work Mode before the first task that rests on it.
**＋** An output of that run that differs from the Case stops Work Mode on the first condition of `vault/wiki/where-to-stop.md` before work is built on it.
**－** The promise of a `then`, which a reading of its Estimate checks, is no such claim.
**－** `case-guppi` gets no tool that runs a command.

## Result

2026-11-30, Retro, the new Render of rule-case-build in vault/raw/2026-11-30/1154/spec.md (Case 1115) read against its Criterion; it sets the two forms of a claim of what a run gives (the run named, or not run with what it rests on), a count read from a list always naming the Glob or Grep of the build, a task that runs an unrun command first in Work Mode with a stop on the first condition, the promise of a then left out, and adds no tool; the old text it extends stands once in the live page (grep -c printed 1)

## History

- 2026-11-30 created · [[decision-case-1115]]
- 2026-11-30 status: pending → passed · raw/2026-11-30/1154/ledger.md#L14

---
type: insight
pattern: case-guppi states what a function or a script of the code does, and builds a Case or a recommendation on that claim, without reading the function that decides it, so the claim proves false after the person has signed it and the Case is built again
status: archived
children: ["[[lesson-case-build-reused-judgment-not-checked-against-the-other-side]]", "[[lesson-case-build-recommended-on-a-claim-about-code-it-did-not-read]]", "[[lesson-case-build-states-a-predicate-wider-than-the-code]]", "[[lesson-case-build-judged-a-check-by-the-last-stretch-of-the-transcript]]"]
severity: 0
addressed_by: "[[decision-case-926]]"
origin: raw/2026-10-13/2118/ledger.md#L27
sprint: plugin
created: 2026-10-13
tags: [workflow, ci, session, harness]
---

## Pattern

Two lessons, one cause. In session 2252 case-guppi named page_exists of guppi/materialize.py as the judgment that /pre-spec and guppi generate share, without reading the find that generate calls, and the ask-guppi run found that the two answer differently, so Case 783 was built again. In session 2118 case-guppi of Case 807 recommended rewording the pages from the run of guppi ship, saying that run shows every page line that holds a pointer, without reading clean_parenthesis of guppi/ship.py, which cuts a pointer out of a longer bracket without printing a line; a later round withdrew the answer. In both a claim about what code does was stated and not read in the code.

## Proposal

One sentence in rule-case-build that before case-guppi states in a round or a context what a function or a script does or prints, it reads the function that decides it and names that function in context. A suggestion, not a decision.

## History

- 2026-10-14 created · raw/2026-10-13/2118/ledger.md#L27
- 2026-10-15 deferred · [[decision-case-835]]
- 2026-10-16 updated: child lesson-case-build-states-a-predicate-wider-than-the-code added (synthesis) · raw/2026-10-16/1712/ledger.md#L25
- 2026-10-17 defer by decision-case-835 superseded · [[decision-case-869]]
- 2026-10-17 updated: actioned: case-guppi reads whole the function that decides a claim it states about code, and names it in context (case 869) · [[decision-case-869]]
- 2026-10-29 updated: child lesson-case-build-judged-a-check-by-the-last-stretch-of-the-transcript added, reopened from actioned (synthesis) · raw/2026-10-28/2312/ledger.md#L29
- 2026-10-30 updated: actioned again: case-guppi reads each function called on the way and where the caller takes the input, and takes no name or docstring for a reading (case 926) · [[decision-case-926]]
- 2026-12-01 status: actioned → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

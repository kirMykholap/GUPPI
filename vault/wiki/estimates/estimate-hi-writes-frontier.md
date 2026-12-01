---
type: estimate
kind: QA
status: passed
target: "[[rule-skill-hi]]"
method: "by hand, at the Retro of the session that changes the Render of rule-skill-hi: that Render in the Spec read against the Criterion; by hand, after a /hi in a session of a sprint whose Frontier holds a Cases line that names an item of a later milestone of the live sprint page: that frontier.md read against the Criterion, written into the estimate line; by hand, after the reply that acknowledges the opening Case of /sprint-open in the session after the close of a sprint: the person's answer on whether the Frontier came out as the Criterion says, written into the estimate line; unit: the frontier findings of guppi prespec --check in .guppi/tests/test_prespec.py"
checked: 2026-12-01
origin: raw/2026-09-12/ledger.md#case-59.2
sprint: migration
created: 2026-09-12
tags: [session, harness, workflow]
---

## Criterion

When:
The person invokes `/hi` of `rule-skill-hi`. The agent assembles the Frontier from `vault/wiki/sprint.md`, `vault/wiki/brief.md`, `vault/wiki/backlog.md`, the output of the skill's commands and, in the session that opens a sprint, the case file `raw/<date>/<hi HHMM>/cases/case-<N>.md` of the opening Case, and closes its lines in Plan Mode.

Then:
The Frontier is written to `raw/<date>/<hi HHMM>/frontier.md` in the lists `## Cases`, with lines `- [ ] C<n> — <title> · <source>`, `## Work`, with lines `- [ ] W<n> — <title> · <source>`, and `## Ask`, with lines `` - [ ] A<n> — `<slug>` — <question> · brief ``. The title of a line of the current milestone or of the backlog opens with the slug of each of its pages in a code span.
**＋** The kind comes from the source. Cases: first, when the first line of the `Cases` of the brief's Next session opens with `open the next sprint`, that line, closed `[x] … · case N` by the opening Case of `/sprint-open`; then, on a plan branch, the unfinished plan and each conserved Spec of `vault/wiki/backlog.md`, with the source `backlog`; then the items of the current milestone of `vault/wiki/sprint.md`, or, while that opening line stands, the items of the first milestone that the `create` of `entity-sprint-<id>` writes under `## Milestones` in the case file of the opening Case, with the source `sprint`; the `Cases` list of the brief's Next session; a hand edit shown by `Render:`; a `failed` reading or a lesson of the ledger's Tail; an item the person adds. Work: the `Work` list of the brief's Next session; a dirty tree by `git status`. Ask: the `Ask the person` list of the brief's Next session.
**＋** A line of the `Cases` of the brief's Next session that names the same item as a line of the current milestone makes no line of its own. The milestone line stands as the sprint page, or the opening Case, gives it, with the source `sprint` alone. A line of that list, or an item the person adds, that names an item of a later milestone of `vault/wiki/sprint.md` is a line of its own with the source `sprint`, its title as its source gives it, and put off it closes `[-] … · sprint · defer`. The agent judges the sameness and the milestone by meaning, with no page opened.
**＋** The other items of the backlog are not lines. `## Cases` ends with the line `Backlog: N items`, where N is the count in `vault/wiki/backlog.md`. Under a Cases line, an indented line `- near` names by slug each backlog item whose `purpose` is near that line in meaning. The agent judges this from the loaded file, with no `ask-guppi`. An item the person brings onto the Frontier becomes a Cases line with the source `backlog`.
**＋** A line closes by appending the closer and keeping the source. An item ended closes `[x] … · case N` when a decision line of Case N ends it, as `vault/wiki/orchestration.md` sets it, or `[x] … · work` when done with no decision. A line of the sprint page left for a later session closes `[-] … · sprint · defer`. An item of the backlog left as it stands closes `[-] … · backlog · kept`. A decision of any other source put off closes `[-] … · defer case N`. An item closed `defer` or `kept` gets no short Case and no ledger line of its own, but for the short Case of a take-back of a ratified Case, as `vault/wiki/orchestration.md` sets it. A Case built on that item and ratified keeps its decision lines, and a sprint item never closes `· defer case N`.
**＋** Only the current milestone gives items. A later milestone and Closed give none; a line of the brief or an item the person adds that names an item of a later milestone stands as above. The sprint page's Backlog reaches the Frontier only through the backlog. A decision line of the Tail is not an item.
**＋** When the first reply of `/hi` shows the Frontier, the Cases are shown as a checklist. Each line stands in the form `raw/<date>/<hi HHMM>/frontier.md` holds it, with its detail on an indented line under it and the `- near` line under that, and the line `Backlog: N items` comes last. Each line of the three lists that the reply shows, a closed line included, stands after its box with the sign that `vault/wiki/orchestration.md` sets for its kind. The Work is shown as one block. Only Cases are cut into sub-cases. A `W` that turns out to need a decision closes `· case N`, and a `C` that needs none closes `· work`.
**－** The close line of the sprint, the line that names `/sprint-close`, whether the current milestone or a line of the `Cases` of the brief's Next session gives it, is no Cases line while another line enters `## Cases` at the assembly; the line `Backlog: N items` and the lines under `## Work` and `## Ask` do not hold it back.
**－** `raw/<date>/<hi HHMM>/frontier.md` holds no sign: each sign stands only in the reply.
**－** While the first line of the `Cases` of the brief's Next session opens with `open the next sprint`, no conserved Spec and no item of `vault/wiki/sprint.md` is a Cases line, and each conserved Spec stays in `vault/wiki/backlog.md`.
**－** At `/hi` no Case stands in the chat as a bold line, and no Case has its detail as a paragraph.
**－** `/pre-spec` finds an open line under `## Cases`. A `W` or an `A` line stands open until its work is done and closes `· work` where that work is done: at `/hi`, in Work Mode or at Retro. Claude Code's plan mode does not stop the agent from writing `raw/<date>/<hi HHMM>/frontier.md`.

## Result

2026-12-01, Retro of session 0033, the Render of rule-skill-hi in vault/raw/2026-12-01/0033/spec.md (Case 1124.1) read against the Criterion: the new text after "(case 229.3)" lets the close line of the sprint, from the milestone or the brief, enter only when no other line enters ## Cases, the Backlog line and the lines under ## Work and ## Ask aside; the other lines of the Criterion stand in the unchanged text of the rule page; the parts of the method that wait for a later /hi were not taken

## History

- 2026-09-12 created · [[decision-case-59.2]]
- 2026-09-12 criterion: case 73.3 added · [[decision-case-73.3]]
- 2026-09-12 status: pending → passed · raw/2026-09-12/ledger.md#L151
- 2026-09-13 criterion: case 101.4 added · [[decision-case-101.4]]
- 2026-09-14 status: pending → passed · raw/2026-09-14/0747/ledger.md#L37
- 2026-09-17 ref removed · one-off migration · raw/2026-09-16/2238/spec.md#case-210
- 2026-09-18 updated: the Criterion replaced whole — the Frontier from the current milestone, the lines and their closing kept (case 229.3) · [[decision-case-229.3]]
- 2026-09-18 status: pending → passed · raw/2026-09-18/1252/ledger.md#L2
- 2026-09-20 updated: the word moved: /pre-task → /pre-spec in the Criterion, guppi prespec --check and tests/test_prespec.py in method; the promise and the reading unchanged, passed kept (case 265) · [[decision-case-265]]
- 2026-09-20 updated: the Criterion replaced whole — the Frontier in two lists, the kind of an item by its source, pull and gh by the sprint page; method names prespec (case 268.2) · [[decision-case-268.2]]
- 2026-09-20 status: pending → passed · raw/2026-09-20/1308/ledger.md#L10
- 2026-09-22 updated: the closer `· sprint` (case 310.5) · [[decision-case-310.5]]
- 2026-09-22 updated: the closer is appended, the source stays (case 314.1) · [[decision-case-314.1]]
- 2026-09-23 updated: the Criterion names the line of a sprint item with its slugs in code spans (case 354.3) · [[decision-case-354.3]]
- 2026-09-23 updated: the Criterion names the W line open until its work is done (case 356.1) · [[decision-case-356.1]]
- 2026-09-23 updated: the Criterion names the sprint line never deferred (case 356.2) · [[decision-case-356.2]]
- 2026-09-23 updated: the Criterion names the write of frontier.md in plan mode (case 363) · [[decision-case-363]]
- 2026-09-23 status: pending → passed · raw/2026-09-23/1355/ledger.md#L44
- 2026-09-25 updated: the Criterion replaced whole — the closer kept; the old Given dropped (case 421.4) · [[decision-case-421.4]]
- 2026-09-25 status: pending → passed · raw/2026-09-25/1654/ledger.md#L32
- 2026-09-27 updated: the Criterion replaced whole — the closers of the standard, conserved Specs first, the backlog counted and its near items named, no Deferred list of the brief (case 451.1) · [[decision-case-451.1]]
- 2026-09-27 status: pending → passed · raw/2026-09-27/1819/ledger.md#L18
- 2026-09-29 updated: the Criterion replaced whole — the Cases shown in the chat at /hi as a checklist, no bold line; a W line closes where its work is done (case 508.2, supersedes 507) · [[decision-case-508.2]]
- 2026-09-29 updated: the Criterion replaced whole — the Cases shown in the chat at /hi as a checklist, no bold line; a W line closes where its work is done (case 508.2, supersedes 507) · [[decision-case-508.2]]
- 2026-09-29 status: pending → passed · raw/2026-09-29/1432/ledger.md#L31
- 2026-09-30 updated: the Criterion replaced whole — the list ## Ask with lines A<n>; the line on Pull and Open issues gone with the two commands, carried from case 528.4 (case 531.11, supersedes 528.4) · [[decision-case-531.11]]
- 2026-09-30 status: pending → passed · raw/2026-09-30/0248/ledger.md#L5
- 2026-10-04 updated: the Criterion replaced whole — the opening of the next sprint first, no milestone item while it stands (case 628.7) · [[decision-case-628.7]]
- 2026-10-04 updated: the Criterion replaced whole — no conserved Spec is a Cases line while the opening of the next sprint stands (case 632.6) · [[decision-case-632.6]]
- 2026-10-05 updated: the Criterion replaced whole — an open W line whose reading cannot run now is a source of a Cases line (case 670.6) · [[decision-case-670.6]]
- 2026-10-07 updated: the Criterion replaced whole — an item closed defer or kept has no short Case but for the short Case of a take-back; the reading by hand is the person's answer at that /hi (case 723.3) · [[decision-case-723.3]]
- 2026-10-08 updated: the Criterion replaced whole — a brief line that repeats an item of the current milestone makes no line of its own (case 729) · [[decision-case-729]]
- 2026-10-08 updated: the method opens with "by hand", the one spelling of a reading, so lint reads it as one (case 731) · [[decision-case-731]]
- 2026-10-10 status: pending → passed · raw/2026-10-10/1713/ledger.md#L14
- 2026-10-10 updated: the Criterion replaced whole — at an opening the Frontier takes the first milestone from the opening Case, and the opening line stands closed · [[decision-case-769.2]]
- 2026-10-12 updated: the Criterion replaced whole — an open W line whose reading cannot run now is no Cases source · [[decision-case-781.9]]
- 2026-10-15 reworded: `tests/` → `.guppi/tests/` · [[decision-case-819.1]]
- 2026-11-01 updated: the Criterion replaced whole — an item closed defer or kept gets no short Case and no ledger line of its own; a Case built on it keeps its decision lines; · case N only when Case N ends the item; the method names its event before the colon · [[decision-case-991.2]]
- 2026-11-27 updated: the Criterion replaced whole — the first reply of /hi shows each Frontier line with the sign of its kind · [[decision-case-1078.4]]
- 2026-11-28 updated: the Criterion replaced whole — a Cases line of the brief or added by the person that names an item of a later milestone of the sprint takes the source sprint · [[decision-case-1100]]
- 2026-11-28 status: pending → passed · raw/2026-11-28/2034/ledger.md#L4
- 2026-12-01 updated: the Criterion replaced whole — the close line of the sprint comes onto the Frontier last · [[decision-case-1124.1]]
- 2026-12-01 status: pending → passed · raw/2026-12-01/0033/ledger.md#L11

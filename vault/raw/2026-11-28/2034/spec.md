<!-- approved 21:18:59 · session 532c1bf6 -->

# Session 2034 — a closer for a put-off brief line that names an item of a later sprint milestone

**Map of the Cases** — cut from the Cases below, which follow whole; each box copies the box of its task line below and is no task of its own.

| Case | Name | ⛔ open stops | 🔍 open checks |
|---|---|---|---|
| 1100 | A Cases line that names an item of a later milestone stands as a sprint line | 0 | 1 |

```mermaid
flowchart TD
    c1100["🧩 1100 — A Cases line that names an item of a later milestone stands as a sprint line"]
```

- 🧩 **1100 — A Cases line that names an item of a later milestone stands as a sprint line** · `vault/raw/2026-11-28/2034/cases/case-1100.md`
  - [ ] update `rule-skill-hi` — a Cases line of the brief or added by the person that names an item of a later milestone of the sprint takes the source sprint
  - [ ] update `estimate-hi-writes-frontier` — the Criterion replaced whole — a Cases line of the brief or added by the person that names an item of a later milestone of the sprint takes the source sprint
  - [ ] `uv run --project .guppi guppi render`: `.claude/skills/hi/SKILL.md`
  - [ ] 🔍 read `estimate-hi-writes-frontier`

## Case 1100 — A Cases line that names an item of a later milestone stands as a sprint line

> **context:**
> At `/hi` the agent writes the Frontier, one line per item, and each line ends with its source. When the person puts an item off, the source sets how its line closes: a sprint item `[-] … · sprint · defer`, an item of `backlog.md` `[-] … · backlog · kept`, any other item `[-] … · defer case N` with a short Case. The `Cases` list of the brief's Next session can name an item of a later milestone of the sprint page, such as the close of `plugin`, which stands in the milestone The plugin of `entity-sprint-plugin` while The clean branch is current. `rule-skill-hi` writes such a line with the source `brief`, so no closer fits it: a short Case would defer a page for an item the sprint page already holds. In session 1722 the agent closed that line `kept`, `guppi prespec --check` refused it, and the line was rewritten by hand to `· sprint · defer`; the lesson `lesson-frontier-brief-line-of-a-sprint-item-closed-kept` records this. The person chose that such a line takes the source `sprint`. At `/pre-spec` the person widened this to a Cases line the person adds that names such an item, such as the close line taken up for `/sprint-close`, which the `## Purpose` of `rule-skill-sprint-close` lets the person type.
> `rule-skill-hi` gains one clause after the sentence on a brief line that repeats an item of the current milestone (case 729). Its sentence on the title of a milestone line, which opens with the slugs of its pages, is bound to the current milestone, since a line of a later milestone keeps the title its source gives it, a finding of `/pre-spec`. The sentence that says the current milestone alone gives items stands, since the line comes from the brief or from the person, not from the sprint page. `check_frontier` of `.guppi/guppi/prespec.py`, read whole, takes the source as the segment before the closer and accepts a bare `defer` only after `sprint` (`PUT_OFF_SOURCE`, line 370); a line of the source `sprint` closed `case N` needs an `update` of the sprint page under Case N. So the check needs no change, and a Case built on such a line ends it only by an `update` of the sprint page, as `vault/wiki/orchestration.md` sets it for every sprint line. Step 1 of `rule-skill-sprint-close` already closes the close line `[-] … · sprint · defer`, so it fits.
> A Grep of `sprint · defer` over `{vault/wiki,.claude}/**` printed 19 files: `vault/wiki/brief.md`, `.claude/skills/sprint-close/SKILL.md`, `.claude/skills/hi/SKILL.md`, `vault/wiki/orchestration.md`, `vault/wiki/log.md`, `estimate-skill-sprint-close-leads-the-closing-session`, `rule-skill-hi`, `rule-orchestration`, `estimate-orchestration-takes-back-a-ratified-case`, `rule-case-protocol`, `estimate-hi-writes-frontier`, `rule-skill-sprint-close`, `estimate-orchestration-acknowledging-reply`, `estimate-orchestration-defers-in-one-reply`, `estimate-orchestration-closes-a-line-by-what-its-case-does`, `estimate-orchestration-shows-the-built-case`, `estimate-prespec-binds-a-sprint-line`, `estimate-hi-takes-a-conserved-spec` and `estimate-orchestration-shows-the-frontier-after-a-closed-line`. Each hit outside `brief.md`, `log.md` and History says how a line of the sprint closes, and each stays true when a Cases line of a later milestone, of the brief or added by the person, is a sprint line; `rule-case-protocol` holds the words only in History. A Grep of `current milestone|of a later milestone|same item as a line` over `{vault/wiki,.claude,.guppi/guppi}/**` printed `.claude/skills/hi/SKILL.md`, `.guppi/guppi/sprint.py`, `vault/wiki/brief.md`, `entity-glossary`, `estimate-hi-writes-frontier`, `estimate-sprint-renders-the-backlog`, `vault/wiki/glossary.md`, the lesson, `vault/wiki/log.md` and `rule-skill-hi`. The row Sprint of `glossary.md`, and the same row of `entity-glossary`, says that `/hi` takes the Frontier from the current milestone only; it stands, since it speaks of the items the sprint page gives. `estimate-sprint-renders-the-backlog` holds the words in History, and the docstring of `.guppi/guppi/sprint.py` speaks of how `sprint.md` shows the current milestone, which the Case does not change.
> The promise is the Frontier that `/hi` writes, so the Case replaces the Criterion of `estimate-hi-writes-frontier` whole, a choice of form. The change is one sentence and one changed line, and the rest stays as it was. Its `method` waits for the session after the close of a sprint, where the opening line stands and no later milestone gives a line, as its own Result of 2026-10-10 records. So the Case adds two parts: the new Render read in the Spec at Retro, which runs in this session, and, a finding of `/pre-spec`, a reading by hand after a `/hi` in a session of a sprint whose Frontier holds a Cases line that names an item of a later milestone, which reads that Frontier. The other Estimates of `rule-skill-hi` speak of the readings at `/hi`, a conserved Spec and the calls before the first turn, by their `purpose`, so none is touched. `test_the_shipped_pages_name_no_fixed_main_branch` of `.guppi/tests/test_ship.py` reads the live `rule-skill-hi` through `ship.plan`, and the tests of `.guppi/tests/test_guppi_package.py` search the live pages for old commands and paths; the new texts hold no `main` and neither of those words, so both pass on the text before and after the change.
> The lesson stands in the ledger of session 1722, and no Grep of `lesson\[error\]` matched in this session's folder, so no decision line carries `{addresses:...}`. After the ratification of this Case, and before any render, the main agent closed this session's C3, the brief line of the close of `plugin`, as `[-] … · sprint · defer` in `vault/raw/2026-11-28/2034/frontier.md`, its source changed by hand from `brief` to `sprint` as this Case sets it, and `guppi prespec --check` printed no finding on that line; the new Render lands at the librarian's render after this session.
> Two lines of the old Criterion of `estimate-hi-writes-frontier` change on purpose and are not carried as they stood: the line on a brief line that names an item of the current milestone gains the sentence on a Cases line, of the brief or added by the person, that names an item of a later milestone, and the line that says only the current milestone gives items gains the sentence that such a line stands as above, with no word that it is the only way. Of the files that the check of this file listed as naming `rule-skill-hi`, `SKILL.md` or `/hi`, those whose purpose speaks of how a Frontier line closes were read. `estimate-orchestration-closes-a-line-by-what-its-case-does` closes a sprint line `· case N` only when the Case updates the sprint page, and otherwise `[-] … · sprint · defer`; it holds for the new line. `insight-frontier-line-closed-by-the-case-built-on-its-item` and `lesson-hi-unread-sprint-reading-made-a-case-line` speak of a line closed by a Case and of `W` readings of later milestones, which the Case does not change. `rule-brief` says that the brief that `/carry` writes holds the `Cases` line none, since a sprint item reaches `/hi` through the sprint page, which is a brief of another writer, and `rule-sprint` says `sprint.md` shows a later milestone as one line with its items, which the new clause reads; both stand. The rest of the listed files speak of other things by their purpose line.

> **problem:**
> A Frontier line from the brief, or one the person adds, that names an item of a later milestone of the sprint has a source other than `sprint`, and no closer fits it when the person puts it off.

> **recommend:**
> - **How a brief line that names an item of a later milestone stands and closes**
>   - Recommended: (a) the line takes the source `sprint` and, put off, closes `[-] … · sprint · defer` with no short Case; texts only, no code.
>   - Answer: (a).
> - **Change**
>   - Asked: at `/pre-spec`, on the finding that the new Criterion said a later-milestone item reaches the Frontier only through a line of the brief, the person chose (a): widen the rule to any Cases line that names an item of a later milestone, a line of the brief or a line the person adds; both take the source `sprint` and close `[-] … · sprint · defer` when put off, and the word only leaves the Criterion; text only, no code.
>   - Taken: the new clause of `rule-skill-hi` and the two changed lines of the Criterion cover a line of the brief and a line the person adds; with them, the fixes of the other findings of `/pre-spec`: the rule on a title that opens with slugs is bound to the current milestone, the `method` gains a reading after a `/hi` of a sprint whose Frontier holds such a line, and `context` states how C3 of this session was closed.

> **given:**
> `rule-skill-hi`: the Render of `/hi`, which sets the sources of the Frontier.
> **＋** `.claude/skills/hi/SKILL.md`: the skill file rendered from it.
> **＋** `estimate-hi-writes-frontier`: its Criterion is replaced whole and its `method` gains readings.
> **＋** `vault/wiki/sprint.md`: the render of the sprint page, whose line of a later milestone names its items.
> **＋** `vault/wiki/brief.md`: the brief, whose Next session holds the `Cases` list.
> **＋** `vault/wiki/backlog.md`: the backlog the Frontier counts.
> **＋** `vault/wiki/orchestration.md`: the closers of a Frontier line, unchanged.
> **＋** `raw/<date>/<hi HHMM>/frontier.md`: the Frontier, and `raw/<date>/<hi HHMM>/cases/case-<N>.md` of an opening Case.
> **＋** `entity-sprint-<id>`: the live sprint page, whose milestones the Frontier draws on.
> **＋** `/sprint-open`: the skill whose opening Case writes the first milestone of a new sprint.
> **＋** `/pre-spec`: the check that finds an open line under `## Cases`.

> **when:**
> The person invokes `/hi` of `rule-skill-hi`. The agent assembles the Frontier from `vault/wiki/sprint.md`, `vault/wiki/brief.md`, `vault/wiki/backlog.md`, the output of the skill's commands and, in the session that opens a sprint, the case file `raw/<date>/<hi HHMM>/cases/case-<N>.md` of the opening Case, and closes its lines in Plan Mode.

> **then:**
> The Frontier is written to `raw/<date>/<hi HHMM>/frontier.md` in the lists `## Cases`, with lines `- [ ] C<n> — <title> · <source>`, `## Work`, with lines `- [ ] W<n> — <title> · <source>`, and `## Ask`, with lines `` - [ ] A<n> — `<slug>` — <question> · brief ``. The title of a line of the current milestone or of the backlog opens with the slug of each of its pages in a code span.
> **＋** The kind comes from the source. Cases: first, when the first line of the `Cases` of the brief's Next session opens with `open the next sprint`, that line, closed `[x] … · case N` by the opening Case of `/sprint-open`; then, on a plan branch, the unfinished plan and each conserved Spec of `vault/wiki/backlog.md`, with the source `backlog`; then the items of the current milestone of `vault/wiki/sprint.md`, or, while that opening line stands, the items of the first milestone that the `create` of `entity-sprint-<id>` writes under `## Milestones` in the case file of the opening Case, with the source `sprint`; the `Cases` list of the brief's Next session; a hand edit shown by `Render:`; a `failed` reading or a lesson of the ledger's Tail; an item the person adds. Work: the `Work` list of the brief's Next session; a dirty tree by `git status`. Ask: the `Ask the person` list of the brief's Next session.
> **＋** A line of the `Cases` of the brief's Next session that names the same item as a line of the current milestone makes no line of its own. The milestone line stands as the sprint page, or the opening Case, gives it, with the source `sprint` alone. A line of that list, or an item the person adds, that names an item of a later milestone of `vault/wiki/sprint.md` is a line of its own with the source `sprint`, its title as its source gives it, and put off it closes `[-] … · sprint · defer`. The agent judges the sameness and the milestone by meaning, with no page opened.
> **＋** The other items of the backlog are not lines. `## Cases` ends with the line `Backlog: N items`, where N is the count in `vault/wiki/backlog.md`. Under a Cases line, an indented line `- near` names by slug each backlog item whose `purpose` is near that line in meaning. The agent judges this from the loaded file, with no `ask-guppi`. An item the person brings onto the Frontier becomes a Cases line with the source `backlog`.
> **＋** A line closes by appending the closer and keeping the source. An item ended closes `[x] … · case N` when a decision line of Case N ends it, as `vault/wiki/orchestration.md` sets it, or `[x] … · work` when done with no decision. A line of the sprint page left for a later session closes `[-] … · sprint · defer`. An item of the backlog left as it stands closes `[-] … · backlog · kept`. A decision of any other source put off closes `[-] … · defer case N`. An item closed `defer` or `kept` gets no short Case and no ledger line of its own, but for the short Case of a take-back of a ratified Case, as `vault/wiki/orchestration.md` sets it. A Case built on that item and ratified keeps its decision lines, and a sprint item never closes `· defer case N`.
> **＋** Only the current milestone gives items. A later milestone and Closed give none; a line of the brief or an item the person adds that names an item of a later milestone stands as above. The sprint page's Backlog reaches the Frontier only through the backlog. A decision line of the Tail is not an item.
> **＋** When the first reply of `/hi` shows the Frontier, the Cases are shown as a checklist. Each line stands in the form `raw/<date>/<hi HHMM>/frontier.md` holds it, with its detail on an indented line under it and the `- near` line under that, and the line `Backlog: N items` comes last. Each line of the three lists that the reply shows, a closed line included, stands after its box with the sign that `vault/wiki/orchestration.md` sets for its kind. The Work is shown as one block. Only Cases are cut into sub-cases. A `W` that turns out to need a decision closes `· case N`, and a `C` that needs none closes `· work`.
> **－** `raw/<date>/<hi HHMM>/frontier.md` holds no sign: each sign stands only in the reply.
> **－** While the first line of the `Cases` of the brief's Next session opens with `open the next sprint`, no conserved Spec and no item of `vault/wiki/sprint.md` is a Cases line, and each conserved Spec stays in `vault/wiki/backlog.md`.
> **－** At `/hi` no Case stands in the chat as a bold line, and no Case has its detail as a paragraph.
> **－** `/pre-spec` finds an open line under `## Cases`. A `W` or an `A` line stands open until its work is done and closes `· work` where that work is done: at `/hi`, in Work Mode or at Retro. Claude Code's plan mode does not stop the agent from writing `raw/<date>/<hi HHMM>/frontier.md`.

```then
update:
- slug: rule-skill-hi
  replace:
  - old: no page opened (case 729);
    new: no page opened (case 729); a line of that list, or an item the person adds, that names an item of a later milestone of the sprint page is a line of its own with the source `sprint`, its title as its source gives it, since its item stands on the sprint page, so that put off it closes `[-] … · sprint · defer` as a line of the sprint page, judged by meaning the same way (as set in case 1100);
  - old: An item of the sprint's milestone is a line of its own
    new: An item of the sprint's current milestone is a line of its own
  change: a Cases line of the brief or added by the person that names an item of a later milestone of the sprint takes the source sprint
- slug: estimate-hi-writes-frontier
  set:
    status: pending
    method: 'by hand, at the Retro of the session that changes the Render of rule-skill-hi: that Render in the Spec read against the Criterion; by hand, after a /hi in a session of a sprint whose Frontier holds a Cases line that names an item of a later milestone of the live sprint page: that frontier.md read against the Criterion, written into the estimate line; by hand, after the reply that acknowledges the opening Case of /sprint-open in the session after the close of a sprint: the person''s answer on whether the Frontier came out as the Criterion says, written into the estimate line; unit: the frontier findings of guppi prespec --check in .guppi/tests/test_prespec.py'
  change: the Criterion replaced whole — a Cases line of the brief or added by the person that names an item of a later milestone of the sprint takes the source sprint
```

```tasks
- [ ] update `rule-skill-hi`
- [ ] update `estimate-hi-writes-frontier`
- [ ] `uv run --project .guppi guppi render`: `.claude/skills/hi/SKILL.md`
- [ ] read `estimate-hi-writes-frontier`
```

---
type: rule
kind: MOC
purpose: Prevents a session from being loaded piecemeal by read-tool calls
status: built
enforcement: render
governs: .claude/skills/hi/SKILL.md
render_mode: full
parent: "[[rule-session-start]]"
children: ["[[rule-internal-context]]", "[[rule-git-context]]", "[[rule-ledger-tail]]"]
estimates: ["[[estimate-hi-no-read-calls]]", "[[estimate-hi-writes-frontier]]", "[[estimate-hi-takes-its-readings]]", "[[estimate-hi-takes-a-conserved-spec]]"]
origin: raw/2026-09-09/ledger.md#case-11
sprint: migration
created: 2026-09-09
tags: [session, harness]
core: true
---

## Purpose

Prevents a session from being loaded piecemeal by read-tool calls. Bash substitutions in a
skill body resolve before the agent's first turn, so the context is simply present — there
is no step the agent can forget or reorder. The `hi` mark in the event log is left by the `UserPromptSubmit` hook `guppi event prompt` of `rule-event-log`, which sees the session id (case 111.1); the skill's own `!` substitution could not (case 111.4). A command typed by the person does not pass through the `Skill` tool, so no `PreToolUse` hook sees it. It puts [[brief]] and [[sprint]] into the context before the first turn.

## Render

<!-- rule-skill-hi -->
---
name: hi
description: Open a working session — sprint, brief, git state, then the Frontier.
disable-model-invocation: true
allowed-tools: Bash(uv run --project .guppi guppi render --sync), Bash(uv run --project .guppi guppi gitstate), Bash(uv run --project .guppi guppi tail)
---
<!-- rule-internal-context -->
<!-- rule-git-context -->
<!-- rule-ledger-tail -->


When the hook on `/hi` says that the setup of the project is not done, start `/setup` first, before `/sprint-open` and before the Frontier, unless the step of `rule-git-context` above ends the reply: the setup Case of `rule-morph` comes before the opening Case, and `/sprint-open` starts once the person answers the open question on what the sprint is to build that ends the reply that acknowledges the setup Case (as set in case 1017.3). When the first line of the `Cases` of the brief's Next session opens with `open the next sprint`, start `/sprint-open` first, after `/setup` where it runs, unless the step of `rule-git-context` above ends the reply, as the hook on `/hi` says: the opening Case comes before the Frontier; before the reply that acknowledges it, assemble and write the Frontier below and take its readings, and that reply shows it and puts the questions of its `A` lines, as `vault/wiki/orchestration.md` sets that reply (case 769.2). Assemble the Frontier from the above in three lists, the kind of each item by its source and no page opened (case 268.2). `## Cases`, what needs a decision: first, when the first line of the `Cases` of the brief's Next session opens with `open the next sprint`, that line, closed `[x] … · case N` by the opening Case, as `rule-sprint-close` sets it (cases 628.7, 769.2); then, on a plan branch, the unfinished plan, and each conserved Spec `backlog.md` names, one line each with the source `backlog` — but none while that opening line stands: the session that opens a sprint takes no conserved Spec, which waits in `backlog.md` for the next session (case 632.6); the items of the sprint's current milestone — the first with an open item or with none — and none of a later milestone, of the Backlog or of Closed (case 229.3), but for the close line of the sprint, the line that names `/sprint-close`, whether the milestone or a line of the brief gives it: it enters only when no other line enters `## Cases` at this assembly, the line `Backlog: N items` and the lines under `## Work` and `## Ask` aside, so that the close comes only after every other line of `## Cases` is closed, while the person may still type `/sprint-close` (as set in case 1124.1); while that opening line stands, no item of `sprint.md`, which shows the new sprint only after the librarian's run, but the items of the first milestone that the `create` of `entity-sprint-<id>` writes under `## Milestones` in the case file `raw/<date>/<hi HHMM>/cases/case-<N>.md` of the opening Case, each with the source `sprint` (case 769.2); the `Cases` list of the brief's Next session, but for a line that names the same item as a line of the current milestone, which makes no line of its own: the milestone line stands as the sprint page gives it, with the source `sprint` alone, and the agent judges the sameness by meaning from the sprint page and the brief in its context, no page opened (case 729); a line of that list, or an item the person adds, that names an item of a later milestone of the sprint page is a line of its own with the source `sprint`, its title as its source gives it, since its item stands on the sprint page, so that put off it closes `[-] … · sprint · defer` as a line of the sprint page, judged by meaning the same way (as set in case 1100); a hand edit shown by `Render:`; a `failed` reading or a lesson of the Tail; an item the person adds. `## Work`, what needs none: the `Work` list of the brief's Next session; a dirty tree in `Status:`. `## Ask`, what only the person can answer: the `Ask the person` list of the brief's Next session, one line per reading with its question (case 531.11). The other items of `backlog.md` are no lines of their own: `## Cases` ends with the line `Backlog: N items`, N the items `backlog.md` counts, and under a Cases line an indented line `- near` names, by slug in a code span, each backlog item whose `purpose` is near that line in meaning — the agent's own judgment from `backlog.md` in its context, no `ask-guppi`; an item the person brings onto the Frontier is a Cases line of its own, source `backlog`, its title opening with its slug in a code span, so that `guppi backlog` counts it (case 451.1). In the chat the Cases are the agenda of Plan Mode, shown as a checklist: each line in the form `frontier.md` holds it, `- [ ] C<n> — <title> · <source>`, with the sign of its kind after its box, its detail on an indented line under it and the `- near` line under that, the line `Backlog: N items` last, with the sign that `orchestration.md` sets for it before its first word; no Case stands as a bold line or with its detail as a paragraph (case 508.2); the Work is one block; sub-cases are cut in Cases only; each line of the three lists that the reply shows, a closed line included, takes after its box the sign that `orchestration.md` sets for its kind, while `frontier.md` keeps the form below, with no sign;
the hand edit is what `guppi render --sync` printed at session start or on the `Render:` line above.
A `failed` reading or a lesson in the Tail above is an item; a decision line of the tail is not — its page comes with the next librarian. Write the same three lists, under `## Cases`, `## Work` and `## Ask`, to `vault/raw/<date>/<hi HHMM>/frontier.md` — the session's folder, `HHMM` from the `hi:` line the `UserPromptSubmit` hook put in context (cases 73, 125) — one line per item:
`- [ ] C<n> — <title> · <source>` under `## Cases`, `- [ ] W<n> — <title> · <source>` under `## Work`, `` - [ ] A<n> — `<slug>` — <question> · brief `` under `## Ask`. An item of the sprint's current milestone is a line of its own whose title opens with the slug of each page it names, each in a code span — ``- [ ] C1 — `rule-x`, <milestone> · sprint``. Close a line when its item ends, the closer appended and the source kept — `- [x] C2 — <title> · sprint · case 315` (case 314.1). `[x]` is an item ended: `[x] … · case N` when a decision line of Case N ends the item, as `orchestration.md` sets it, `[x] … · work` when it needs no decision. `[-]` is an item put off: `[-] … · sprint · defer` when the item is a line of the sprint page left for a later session — no short Case and no ledger line of its own, no `deferred_by`, but for the short Case of a take-back that `orchestration.md` sets, never `· defer case N` (cases 310.5, 356.2, 723.3); `[-] … · backlog · kept` when an item of `backlog.md` is left as it stands — no short Case and no ledger line of its own, but for the short Case of a take-back that `orchestration.md` sets, it stays in the backlog (case 723.3); `[-] … · backlog · defer case N` when Case N defers an item of `backlog.md` again with a new wording, its `defer` line naming the page with `{supersedes:case M}` for each Case M of the page's `deferred_by` (as set in case 937.2); `[-] … · defer case N` when a decision of any other source is put off — a short-form Case and its ledger line, and its target enters `backlog.md` through `deferred_by` (case 451.1), or a Case of the conserved Spec the session takes, as below (case 620.1); an item the person adds is a new Cases line; a `W` that turns out to need a decision closes `· case N`, a `C` that needs none closes `· work`. A Case built on an item ends it only by its decision lines, as `orchestration.md` sets it: where none of them ends the item, its line closes as the item put off, and the decision lines of the Case stand (as set in case 991.1). `/pre-spec` fails on an open line under `## Cases`, not on one under `## Work` or `## Ask`; a `W` or an `A` line closes `· work` when its work is done, where it is done: at `/hi`, in Work Mode or at Retro (cases 356.1, 508.2). Claude Code's plan mode does not stop this: the agent writes `frontier.md` and closes its lines while plan mode is on — a working file of the session, which `rule-permissions` allows (case 363). Before the question on the order, in the same reply, take each reading of an open `W` line whose whole method runs now, from the brief, `git log`, `git status`, and the files and the commands the method names; where the method reads the transcript of a session under `~/.claude/projects/` and its event came in an earlier session, read that transcript too: take the stamp of that session from the first line of its `spec.md`, `vault/raw/<date>/<HHMM>/spec.md`, or `vault/archive/<sprint>/<date>/<HHMM>/raw/spec.md` once the session is archived, open the transcript under `~/.claude/projects/` whose name opens with that stamp, or the transcript of one of its agents in the folder `subagents/` inside the folder of the same name, search it by a Grep with lines of context and read only the parts around the hits, never the whole file; a session with no `spec.md` in either place gives no stamp, and its line stays open (as set in case 1019.1). The Frontier is still assembled with no page opened; this step opens the page of the Estimate of each open `W` line, judges from it whether its reading runs now, and judges each reading it takes against its `## Criterion` (case 778). Close those lines `[x] … · work` in `frontier.md` first, then write the reading lines in a `LEDGER` block of the reply, which ends in text. An open `W` line whose reading cannot run now stays open under `## Work` and makes no line under `## Cases` (case 781): a `W` line of an Estimate whose `method` names the session that closes a sprint, or the session after that close, waits for that session (case 670.5); one of an Estimate whose `target` is the live sprint page `entity-sprint-<id>` waits for the Retro of the session that finishes its work or for the closing Case of `/sprint-close`, as `rule-retro` sets it (case 778); and `handoff.md` names any other, which the librarian's brief puts to the next session as a line that proposes to defer it into the backlog, as `rule-brief` sets it (case 781). Then put each open `A` line to the person as a question, in the same reply, before the question on the order: the Estimate by slug and its question. When that question asks the person to judge a text, name its place. When the question names no path, this step looks for the text by a Grep or a Glob over the files of the repository, such as the brief, the handoff of the session and the page of the Estimate, and opens the file it finds, never a saved chat. For a text in a file of the repository, name the path and the section of the file, with a quotation of the part the question judges. For a text it finds in no file, take it as one shown only in the chat of an earlier session: name that session by its date and the time of its `hi:` line and the reply that showed it, such as the reply after `/handoff` that showed the report of the librarian, with a plain sentence that you do not open that chat (as set in cases 921 and 1019.1). An `A` line whose question names the session that closes a sprint, or the session after that close, stays open under `## Ask` and is not put to the person: it is put at the `/hi` whose brief opens the `Cases` of its Next session with `open the next sprint`, or in the session the person names as the one that closes the sprint; judge this from the line as the brief gives it, no page opened (case 732). When the person answers one, close its line `[x] … · work` in `frontier.md` first, then write its reading line in a `LEDGER` block of the reply, which ends in text, the answer as its result and the place you named for the text as its source (cases 531.13, 921). Wait for the human to pick the order or defer items. Every Case is built by `case-guppi` (`rule-case-build`). A conserved Spec on `## Cases` is taken whole and run by `/box`, as `rule-spec-box` sets it (case 591): take it only while the session's ledger holds no decision line other than a `defer`, and ratify no Case after it but a short-form defer; close its line `[x] … · work`; create the plan file with one title line, `# Session <hi HHMM> — runs the conserved Spec vault/raw/<date>/<HHMM>/spec.md`, the path `backlog.md` names; close the other open lines under `## Cases` as left — a line whose target a `defer` item of that Spec puts off closes `[-] … · defer case N`, N being the Case of that Spec that holds the item, with no short-form Case and no ledger line of this session (case 620.1) — and go on to `/pre-spec`.
<!-- /rule-skill-hi -->

## How it works

Rendered in full into the skill file; the three children splice into the markers below, in
the order they are listed. Editing the skill directly is meaningless: the next render overwrites it.

`disable-model-invocation: true` in the frontmatter: only the person opens a working session, and only in plan mode: the hook of `rule-event-log` refuses a `/hi` whose `permission_mode` is not `plan`, missing or empty included, writes no `hi` line, and Claude Code blocks the prompt (case 445.6). `defaultMode: plan` in `.claude/settings.json` does not hold when the mode changes before `/hi` (a session begun outside plan mode once wrote its plan file under a second name, case 445.7). A session repaired without `/hi` stays possible: it holds no Case. `allowed-tools` names the three `!` commands of the skill, and no `git init`, which the person types after `!` in a folder that is no git repository, with the name of the main branch that the key `main_branch` of `guppi.toml` sets, as `rule-git-context` sets it (as set in case 1036): since client 2.1.282 the Bash check is server-side and a `!` substitution the person types gets no verdict, so a command no rule allows is refused and `/hi` does not open; a matching rule needs no classifier (the client printed "The server-side auto mode classifier gave no verdict for Bash: the request that produced this action did not ask for one" in session 1b191eaf, 2026-09-26, case 439). The skill writes no event line of its own (since case 111.4): a `!` substitution never saw `CLAUDE_SESSION_ID`, so the `hi` line is written by the `UserPromptSubmit` hook of `rule-event-log`, which reads the session id from its payload (every `hi` of sessions A–M carried `--------`, case 111.1).

## History

- 2026-09-09 created · raw/2026-09-09/ledger.md#case-11
- 2026-09-10 status: draft → built · cascade
- 2026-09-12 updated: the Frontier is written to raw/<date>/frontier.md and closed line by line; estimate-hi-writes-frontier added · [[decision-case-59.2]]
- 2026-09-12 updated: a hand edit shown by render --sync at session start is a Frontier item (case 59.7) · [[decision-case-59.7]]
- 2026-09-12 status: built → draft · cascade
- 2026-09-12 updated: the Frontier lands in the session's folder (case 73.3) · [[decision-case-73.3]]
- 2026-09-12 status: draft → built · cascade
- 2026-09-12 deferred · [[decision-case-98]]
- 2026-09-13 child rule-ledger-tail added · [[decision-case-101.2]]
- 2026-09-13 updated: rule-ledger-tail the fourth child; its marker after rule-github-issues, the tail in the context without a read call (case 101.3) · [[decision-case-101.3]]
- 2026-09-13 updated: a failed reading or a lesson of the tail is a Frontier item, a decision line is not (case 101.4) · [[decision-case-101.4]]
- 2026-09-13 defer by decision-case-98 superseded · [[decision-case-106]]
- 2026-09-13 deferred · [[decision-case-106]]
- 2026-09-13 status: built → draft · cascade
- 2026-09-14 updated: the Recorded substitution removed and the CLAUDE_SESSION_ID paragraph replaced; the hi line is the UserPromptSubmit hook's (case 111.4) · [[decision-case-111.4]]
- 2026-09-14 updated: the Frontier sentence covers the Render line of /hi (case 115.2) · [[decision-case-115.2]]
- 2026-09-14 defer by decision-case-106 superseded · [[decision-case-115]]
- 2026-09-14 status: draft → built · cascade
- 2026-09-14 updated: the time of the session's folder comes from the hook's hi line in context, not from a line the skill no longer prints (case 125) · [[decision-case-125]]
- 2026-09-14 updated: the hub file linked for the graph (case 149.4) · [[decision-case-149.4]]
- 2026-09-18 updated: the Frontier takes the current milestone of the sprint only (case 229.3) · [[decision-case-229.3]]
- 2026-09-18 status: built → draft · cascade
- 2026-09-18 status: draft → built · cascade
- 2026-09-20 updated: the Frontier in two lists, Cases and Work, the kind of an item by its source — sprint, the brief's Next session and Deferred, the tail, git status, the person; pull and gh not an item when sprint.md names their decision; C<n> and W<n> lines (case 268.2) · [[decision-case-268.2]]
- 2026-09-20 status: built → draft · cascade
- 2026-09-20 status: draft → built · cascade
- 2026-09-22 updated: the closer `· sprint` for a sprint item left for later (case 310.5) · [[decision-case-310.5]]
- 2026-09-22 updated: the closer is appended, the source of a line stays (case 314.1) · [[decision-case-314.1]]
- 2026-09-22 updated: the vault query is named by rule-ask (case 318) · [[decision-case-318]]
- 2026-09-22 status: built → draft · cascade
- 2026-09-23 deferred · [[decision-case-352]]
- 2026-09-23 updated: a sprint item in the Frontier is one line, its title opening with its slugs in code spans (case 354.3) · [[decision-case-354.3]]
- 2026-09-23 defer by decision-case-352 superseded · [[decision-case-356.1]]
- 2026-09-23 updated: pre-spec fails on an open Cases line; a W line closes when its work is done (case 356.1, supersedes 352) · [[decision-case-356.1]]
- 2026-09-23 updated: a sprint line never closes defer case N (case 356.2) · [[decision-case-356.2]]
- 2026-09-23 updated: plan mode does not stop the write of frontier.md or the closing of its lines (case 363) · [[decision-case-363]]
- 2026-09-23 status: draft → built · cascade
- 2026-09-25 updated: the Case is built by case-guppi, which asks the vault itself (case 419.1) · [[decision-case-419.1]]
- 2026-09-25 updated: the closer kept for a deferred item left as it stands (case 421.4) · [[decision-case-421.4]]
- 2026-09-25 status: built → draft · cascade
- 2026-09-25 status: draft → built · cascade
- 2026-09-26 updated: the allowed-tools line of the Render frontmatter allows the six ! commands of /hi; the server-side classifier of client 2.1.282 gives no verdict for a substitution the person types (commit 54509ed) · [[decision-case-439]]
- 2026-09-27 updated: the page says /hi opens a session only in plan mode, refused by the hook of rule-event-log (case 445.7) · [[decision-case-445.7]]
- 2026-09-27 updated: the Frontier closes a line [x] for an item ended and [-] for one put off — sprint · defer, backlog · kept, defer case N; conserved Specs first, the backlog counted and its near items named (case 451.1) · [[decision-case-451.1]]
- 2026-09-27 status: built → draft · cascade
- 2026-09-27 status: draft → built · cascade
- 2026-09-28 status: built → draft · cascade
- 2026-09-29 updated: /hi takes the readings of /hi and of the librarian's run in its first reply (case 508.1) · [[decision-case-508.1]]
- 2026-09-29 estimate estimate-hi-takes-its-readings added · [[decision-case-508.1]]
- 2026-09-29 updated: the Cases shown in the chat at /hi as a checklist, the detail on an indented line; a W line closes where its work is done, at /hi, in Work Mode or at Retro (case 508.2, supersedes 507) · [[decision-case-508.2]]
- 2026-09-29 status: draft → built · cascade
- 2026-09-30 updated: the frame without the pull and the issues: description, allowed-tools and the marker of rule-github-issues (case 528.3) · [[decision-case-528.3]]
- 2026-09-30 updated: the Frontier gets the list ## Ask from the brief's Ask the person, three lists in all; the rule for a failed pull or gh gone, carried from case 528.4 (case 531.11, supersedes 528.4) · [[decision-case-531.11]]
- 2026-09-30 updated: /hi puts each open Ask line to the person; the answer becomes the reading line (case 531.13) · [[decision-case-531.13]]
- 2026-09-30 status: built → draft · cascade
- 2026-09-30 child rule-github-issues archived · cleanup
- 2026-09-30 updated: a sprint line keeps its slugs in code spans; the count by generate, removed by case 539.1, is no longer its reason (case 539.3) · [[decision-case-539.3]]
- 2026-09-30 status: draft → built · cascade
- 2026-10-02 updated: a conserved Spec is taken whole at the Frontier, named in the title line of the plan file, and run by /box (case 593.1) · [[decision-case-593.1]]
- 2026-10-02 estimate estimate-hi-takes-a-conserved-spec added · [[decision-case-593.1]]
- 2026-10-02 status: built → draft · cascade
- 2026-10-03 updated: /hi reads each moment of an earlier session from the transcript of the latest session that held it, part by part (case 613.2) · [[decision-case-613.2]]
- 2026-10-04 updated: a line whose target a defer item of the conserved Spec puts off closes defer case N with that Spec's Case (case 620.1) · [[decision-case-620.1]]
- 2026-10-04 updated: the opening of the next sprint first, and no item of a closed sprint (case 628.7) · [[decision-case-628.7]]
- 2026-10-04 updated: the opening of the next sprint alone comes first; no conserved Spec on the Frontier while it stands (case 632.6) · [[decision-case-632.6]]
- 2026-10-05 updated: /hi reads no transcript: it takes the readings it can run now, and an open Work line it cannot read becomes a Cases line, but those of the close of a sprint (cases 670.5, 670.6) · [[decision-case-670.5]]
- 2026-10-07 updated: a sprint item put off and a backlog item kept take no Case but for the short Case of a take-back (case 723.3) · [[decision-case-723.3]]
- 2026-10-08 updated: a line of the brief's Next session that repeats an item of the current milestone makes no Frontier line of its own (case 729) · [[decision-case-729]]
- 2026-10-08 updated: an Ask line whose question names the close of a sprint, or the session after it, stays open and is not asked until that session · [[decision-case-732]]
- 2026-10-10 status: draft → built · cascade
- 2026-10-10 updated: at the opening of a sprint the Frontier comes after the opening Case and takes the first milestone from it (case 769.2) · [[decision-case-769.2]]
- 2026-10-10 status: built → draft · cascade
- 2026-10-12 updated: an open W line of an Estimate of the live sprint page whose reading cannot run now stays open under Work and makes no Cases line (case 778) · [[decision-case-778]]
- 2026-10-12 updated: an open W line whose reading cannot run now stays open under Work and makes no Cases line (case 781) · [[decision-case-781.8]]
- 2026-10-13 updated: ships in the clean version (case 804) · [[decision-case-804.5]]
- 2026-10-14 updated: each pointer stands in a bracket of its own, the slugs of shipped rules outside it · [[decision-case-809]]
- 2026-10-15 reworded: `uv run guppi` → `uv run --project .guppi guppi` · [[decision-case-819.1]]
- 2026-10-16 updated: allowed-tools names guppi gitstate in place of the two git commands, and /sprint-open waits for the git step · [[decision-case-851.1]]
- 2026-10-17 updated: How it works loses the plan of the renderer, and its sessions move into the brackets of their pointers · [[decision-case-875]]
- 2026-10-26 updated: the second plan file stands in the bracket of its case · [[decision-case-881.12]]
- 2026-10-30 updated: an Ask question that asks the person to judge a text names its place and quotes it when it stands in a file; the reading line names that place as its source · [[decision-case-921]]
- 2026-10-30 updated: the closer [-] … · backlog · defer case N for a backlog item that a Case defers again · [[decision-case-937.2]]
- 2026-11-01 updated: a line closes · case N only when a decision line of Case N ends its item; otherwise it closes as the item put off · [[decision-case-991.1]]
- 2026-11-03 updated: /hi starts /setup before /sprint-open while guppi.toml holds setup_done = false · [[decision-case-1017.3]]
- 2026-11-03 updated: /hi reads the transcript that the method of an open Work line names, found by the stamp in the first line of that session's spec.md, live or archived, and read in parts, once its event came in an earlier session; an Ask line still opens no saved chat · [[decision-case-1019.1]]
- 2026-11-20 updated: the person, not the agent, runs git init -b main in a new folder · [[decision-case-1036]]
- 2026-11-27 updated: the first reply of /hi shows each Frontier line with the sign of its kind; frontier.md keeps its form · [[decision-case-1078.4]]
- 2026-11-28 updated: the git step names the main branch by its setting, not as main · [[decision-case-1098.8]]
- 2026-11-28 updated: a Cases line of the brief or added by the person that names an item of a later milestone of the sprint takes the source sprint · [[decision-case-1100]]
- 2026-11-28 status: draft → built · cascade
- 2026-11-30 updated: the line Backlog: N items takes the sign orchestration.md sets for it (case 1120) · [[decision-case-1120]]
- 2026-12-01 updated: the close line of the sprint enters the Frontier only when no other Cases line does · [[decision-case-1124.1]]

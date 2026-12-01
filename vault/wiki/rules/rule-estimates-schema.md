---
type: rule
kind: Leaf
purpose: Prevents an Estimate page from carrying a field or section outside the shape lint checks, or lacking one it needs
status: built
enforcement: render
governs: vault/wiki/estimates/schema.yaml
render_mode: full
parent: "[[rule-page-schemas]]"
estimates: ["[[estimate-estimates-schema-checked]]", "[[estimate-estimates-schema-method-names-its-evidence]]"]
origin: guppi
sprint: guppi
created: 2026-12-01
tags: [harness, render, schema]
core: true
---

## Purpose

Prevents an Estimate page from carrying a field or section outside the shape lint checks, or lacking one it needs. The Render is `vault/wiki/estimates/schema.yaml`, the file `guppi lint` reads for every page of `wiki/estimates/`. The lists are what lint reads; `description`, `fields`, `sections` and `examples` are the prose of the schema as data — lint refuses a listed name without a description and a description without a name.

## Render

<!-- rule-estimates-schema -->
type: estimate
description: |
  Three blocks: properties, body, history. One schema for both kinds; sections that do not apply are omitted rather than left empty.

  An Estimate is the evidence. On a Rule it is a test that the guard works; on an Entity it is a reading of the whole, which no single case can break. Which of the two it is, the prefix of `target` says; the agent does not choose.

  An Estimate is one promise, one way to check it and the last result with its date. It is always a Leaf — never inline on another page, never a MOC. Grouping is what the parent Entity's recursion already does. One action (`when`) — one Estimate; the ＋/－ lines stay in its `then` while one run checks them; a line with a test or a reading of its own is split off, and the axis of the split is the promise, not the method.

  `purpose`, `method` and `checked` are one line each. `method` is required on every page; `purpose` is written from the Case and stays optional, since some older pages carry none; `checked` is written by `generate` on every reading. `target` names an Entity or a Rule; lint reports any other category. An Estimate that checks one state of the data once, rather than a behaviour that lasts, targets the live sprint page and carries `once: true`: it leaves with the sprint page at the close, keeps no page with `core: true` in `draft` and is not written into the clean version, and lint reports one whose target is not a sprint page.

  A `failed` Estimate is debt, not an endpoint: its target stays `draft` and the librarian surfaces it in `brief.md` until a human decides. The person may decide to close it: a Case then sets it `passed` or `failed` by that decision, its Criterion written back unchanged. Absent a decision to fix, the default is archival — something that cannot pass its own criterion should not sit in the vault pretending to be work in progress.

  Fields deliberately absent. `verified_at` — `checked` takes its place: the date of the last reading, so lint can one day catch a stale check. `blocking` — not yet. The distinction between a QA failure (blocks the build) and a Research non-result (may be a fine outcome) is currently carried by `kind` plus human judgment at the brief. `severity` — Estimates do not accumulate the way Insights do. `retry_count` — a check that keeps failing is a Lesson, not a counter, unless the person closes it by decision.

  The two kinds sit at opposite ends of the same schema: QA puts its weight on `Criterion` and treats `Result` as a formality, Research often has a loose `Criterion` and carries everything in `Result`. That is why unused sections are omitted rather than filled with placeholder text.

  `Result` is overwritten, not appended. It is about one run of one check: a test that passed, broke and was fixed leaves one current result; the sequence of changes is what History is for. Same for Research: the page states what we currently believe, and History records that the belief changed. `Criterion` is replaced, not appended: a rule changes → the Estimate the Case names goes `pending` → the test or the reading → `passed`.
properties:
  required: [type, kind, status, target, method, origin, sprint, created, tags]
  optional: [purpose, checked, deferred_by, core, once]
  values:
    kind: [QA, Research]
    status: [pending, passed, failed]
    core: [true]
    once: [true]
body:
  required: ["## Criterion", "## History"]
  optional: ["## Result"]
  conditional:
    - when: {status: passed}
      required: ["## Result"]
    - when: {status: failed}
      required: ["## Result"]
fields:
  type: |
    required; `estimate`. Page category.
  kind: |
    required; `QA` | `Research`. QA: the expected result is known in advance and checked against a stated criterion. Research: the result is not known, and finding it produces new content — on an Entity only, since a Rule has its criterion by definition; `failed` on a Research Estimate means the finding does not serve the purpose the Estimate was made for — no answer, or the answer "not this way" — which of the two, the person says in the estimate line; both are debt, a Case on a changed approach or archival; when a bar grows out of the finding, it becomes a QA Estimate or a Rule; its `then` is a question, its Result the finding. Reading a known criterion by eye is QA by hand, not Research.
  status: |
    required; `pending` | `passed` | `failed`. Short state, from a fixed list. The narrative belongs in the body.
  target: |
    required; quoted wikilink `"[[slug]]"` of an Entity or Rule. The page with a contract this verifies; the scripts read the slug through the brackets; a Lesson or an Insight has no Estimate. Written by the script from the ledger. Without it the cascade — an Entity is `built` only once all its Estimates pass, but for a `pending` one that a `defer` put off — cannot be computed.
  purpose: |
    optional; one line. The promise, for the list on the target page: the reader of a rule sees its Estimates by `purpose` and opens only the touched ones. Written from the Case; some older pages carry none, and lint does not ask for it.
  method: |
    required; one line. How the promise is checked, in one of the four forms lint classifies: a `make <target>` of the Makefile; the word `pytest`; a path under `.guppi/tests/` or under the folder of tests of the project's own code; or the words `by hand` — the one spelling of a reading — with where and when it is taken, a session start, the brief of a librarian's run. A reading names its moment by its kind — a `/handoff`, a run of `/box`, a compaction — and any such moment after the render counts, in this session or in an earlier one; the word "first" stands only for an event that has never happened. A reading by hand names the place where its evidence is saved: a file of the repository, the output of a command, or the transcript of a session under `~/.claude/projects/`; it reads a reply, a text shown to the person or the output of an agent in the transcript of the session where it stood, never in the chat alone, and the estimate line names that file; the person's answer is kept by the estimate line itself. An Estimate whose `target` is not a sprint page reads no transcript of a session in its `method`: a promise whose check reads what an agent did in a transcript takes two Estimates, a lasting one on the page of the promise, whose `method` reads a text that ships — a test, a command, or the text of a page in the Spec at Retro or in the file rendered from it — and a one-off Estimate of the live sprint page with `once: true`, whose `method` reads the transcript. This binds each Estimate that a Case creates, gives a new `method` or gives a new Criterion: one that stands with such a reading keeps it until then, a Criterion written back word for word to set an Estimate `pending` again is no new Criterion, and a test over a made-up transcript reads no transcript of a session; `guppi prespec --check` reports an Estimate that breaks it, by one predicate of `.guppi/guppi/lint.py` that the lint run does not call. A reading by hand tied to the first of something after the render or after the change is a finding of the class `moment` of lint and a finding of pre-spec, judged by one predicate of `.guppi/guppi/lint.py`. Naming a form is not enough by itself: a test path must exist and a `make <target>` must stand in the Makefile. Besides these four forms, the Estimate of a Leaf may name one of the commands `guppi test`, `guppi check` and `guppi style`, which run the tests, the vault checks and the style check of the project. On the Estimate of a MOC the form is a `make <target>` of the Makefile, the word `pytest` with the test files of its pipeline, each of which must exist, or, on a MOC with no `parent`, the command `guppi test`, which passes there whatever stands beside it, since the whole suite of the project is the check that belongs to all its parts and to none alone — there `pytest` without a test file, a path without `pytest`, `guppi check` or `guppi style` alone, and `guppi test` alone on a MOC with a `parent` each earn a finding, and `by hand` passes only when every child's Estimate is a reading or a sibling Estimate of the MOC names such a form; on a MOC with `render_mode: full` the Estimate of a child with `enforcement: render` is not counted, since that child's Render is part of the parent's file and its Estimate promises the child's own behaviour. A `method` that names none of the forms earns a finding of the class `method`. A page without the field earns the `schema` finding `missing field method`. For `Research` what is measured stands beside one of the forms, never instead of one. Written from the Case.
  checked: |
    optional; date. The date of the last reading, or of the person's decision that set the status, which the Case writes: the date the Result opens with, else the date of the reading's unit; written by `generate` on every reading.
  deferred_by: |
    optional; list. The Decision pages whose `defer` puts the reading of this Estimate off into `backlog.md`; written by `generate` on a defer and cleared by it on a later `supersedes`, under the condition that `rule-case-protocol` sets, never by hand. While the Estimate stands `pending` and the list is not empty, the cascade of `generate` and lint do not count it against its target, which can become `built` without its reading, and lint gives it no `unread` finding; a `failed` one counts whether the list is empty or not.
  origin: |
    required; `raw/YYYY-MM-DD/HHMM/ledger.md#case-N`, and lint also accepts the date form `raw/YYYY-MM-DD/ledger.md#case-N`. The ratified decision that created it. On a page with `core: true` in the clean version that `guppi ship` writes, it is `guppi`, and lint accepts it there.
  sprint: |
    required; the sprint id; `guppi` on a page with `core: true` in the clean version that `guppi ship` writes.
  core: |
    optional; `true`. It stands only in the clean version of GUPPI that `guppi ship` writes: `guppi ship` writes it into the copy of each `passed` Estimate whose target page carries `core: true` and whose `method` names no `make` target, and lint reads it there; no Estimate of the repository that builds that version carries it.
  once: |
    optional; `true`. It marks a one-time Estimate: one that checks one state of the data once, such as the lines of a file after a run or what an agent did in the transcript of a session, rather than a behaviour that lasts. Its `target` is the live sprint page `entity-sprint-<id>`, so it leaves with that page at the close of the sprint, keeps no page with `core: true` in `draft` and is never written into the clean version; lint reports an Estimate with `once: true` whose `target` is not a sprint page. Once it has passed it is not read again: a later Case that changes what it checked gives it no `update` and does not set it `pending`, and a Case that needs that state checked again creates a new one-off Estimate.
  created: |
    required; date.
  tags: |
    required; list. Chosen at the vault query before the Case, ratified in the Case.
sections:
  "## Criterion": |
    required. The promise, written once: the `when` and `then` of one Case, verbatim with their operands, as `When:`, `Then:` — no `Given:`: the frame of the Case stays in its Case file and in the Spec. The Case that creates the Estimate writes it; an `update` that changes the promise replaces it whole and sets the page `pending`; an `update` that names a part alone — a field, a `replace` pair outside it — keeps it; a pair inside it is refused, a changed promise is a Criterion replaced whole; nothing is appended and no `### case N` block exists. The Criterion that was replaced stays in the Spec of the session that wrote it, reached by `origin`, and in History. For Research the `then` may legitimately be broad ("determine whether we stay inside the latency budget"); for QA it should be exact.
  "## Result": |
    optional; required on `passed` and `failed`. Omitted while `pending`. Its first line is the date of the reading and the command — `make test-x`, `pytest app/tests/test_x.py` — or the place of a live reading; the result follows. On a status set by the person's decision, the first line is the date and the place of the decision — `the person's decision, case N` — and the last reading the page held follows. For QA usually one line more. For Research this is the substance of the page — findings, numbers, the conclusion drawn.
  "## History": |
    required. Appended by hook, never by an agent. Always the last section: `- <date> created · <origin>`, `- <date> status: pending → passed`.
examples:
  "QA": |
    ---
    type: estimate
    kind: QA
    status: passed
    target: entity-discount-new-client
    purpose: A client with no completed order gets a 0% discount
    method: pytest discounts/tests/test_new_client.py
    checked: 2026-09-08
    origin: raw/2026-09-08/0900/ledger.md#case-2
    sprint: 2026-Q3-s4
    created: 2026-09-08
    tags: [discounts, pricing]
    ---

    ## Criterion

    When:
    A client with zero completed orders asks for a discount; the discount pipeline runs every rule in order and takes the first that applies.

    Then:
    The discount is 0%.
    **－** A client with one completed order is not a new client.

    ## Result

    2026-09-08, `pytest discounts/tests/test_new_client.py`: 3 passed.

    ## History
    - 2026-09-08 created · raw/2026-09-08/0900/ledger.md#case-2
    - 2026-09-08 status: pending → passed
  "Research": |
    ---
    type: estimate
    kind: Research
    status: passed
    target: entity-cart
    purpose: Whether the cart renders within 200ms, and what dominates the time if not
    method: measure the render at 10, 50 and 200 line items, against a seeded database
    checked: 2026-09-11
    origin: raw/2026-09-08/0900/ledger.md#case-1
    sprint: 2026-Q3-s4
    created: 2026-09-08
    tags: [cart, performance]
    ---

    ## Criterion

    When:
    A buyer opens a cart of 10, 50 or 200 line items against a seeded database.

    Then:
    Determine whether the cart renders within 200ms, and what dominates the time if not.

    ## Result

    2026-09-11, the measurement of the method against the seeded database: renders in 140ms at
    50 items. At 200 items it reaches 380ms, dominated by per-item price recalculation rather
    than by rendering. The 200ms target holds for realistic cart sizes; above roughly 120 items
    it does not.

    ## History
    - 2026-09-08 created · raw/2026-09-08/0900/ledger.md#case-1
    - 2026-09-11 status: pending → passed
<!-- /rule-estimates-schema -->

## History

- 2026-12-01 shipped with GUPPI

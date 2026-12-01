---
type: estimate
kind: QA
status: passed
target: "[[rule-lint]]"
purpose: A status its counted Estimates do not support, counted by the judgment the cascade uses, where an archived Estimate, a slug of another category and a pending Estimate that a defer put off are not counted, a draft page with core true that blocks the clean build where the command ship stands, a failed Estimate, a pending Estimate whose reading does not wait for a later moment and that no defer put off, a one-time Estimate whose target is not a sprint page, and a placeholder are findings of lint, and a draft page with every counted Estimate passed is none where the command ship is missing
method: uv run --project .guppi pytest .guppi/tests/test_lint.py
checked: 2026-11-28
origin: raw/2026-09-24/1916/ledger.md#case-401.3
sprint: migration
created: 2026-09-24
tags: [harness, workflow]
---

## Criterion

When:
`uv run --project .guppi guppi lint` reads the `status` of the live pages under `vault/wiki/`, and the `method`, the `target`, the `once` and the `deferred_by` of each Estimate.

Then:
`status`: a `built` entity or rule with a counted Estimate not `passed`, a `draft` one with every counted Estimate `passed`; the counted Estimates are those that `counted_estimates` of `.guppi/guppi/pages.py` gives, so an Estimate standing `archived` with its file still under `wiki/estimates/`, a slug with no page or with a page of another category, and an Estimate that `is_put_off` of the same module accepts — one that stands `pending` and whose `deferred_by` is not empty — are not counted, and a page with no counted Estimate is not judged for these two.
**＋** `check_status` and the cascade of `guppi generate` take the counted Estimates of a page from the same `counted_estimates`, so a page that the cascade sets `built` earns no `status` finding, whatever archived, foreign or put-off slug its `estimates` holds.
**＋** `status`: where `ship_stands` of `.guppi/guppi/pages.py` finds the module of the command `ship`, each entity or rule that `is_draft_core` accepts — one with `core: true` that stands `draft` and whose `## History` holds no line that set it `built`, or one of whose Estimates stands `failed` — with Estimates or without, one finding each, and none on another `draft` page with `core: true`.
**＋** `status`: an Estimate `passed` or `failed` without `## Result`; an Estimate whose `target` is not an entity or a rule, or does not list it in `estimates`.
**＋** `status`: an Estimate with `once: true` whose `target` is not a sprint page `entity-sprint-<id>`, as `is_sprint_page` of `.guppi/guppi/ledger.py` judges it, one finding.
**＋** `unread`: every Estimate `failed`, and every Estimate `pending` whose `method` does not wait for a later moment and that `is_put_off` does not accept, one finding each, `unread: <status>`.
**＋** A `method` waits for a later moment when a part of it between two `;` opens with `after`, or with `by hand, after`, and names its event before a colon, or names a later session, the next session, a session after another, a session of a sprint, the session that closes one, the librarian or `/hi`.
**＋** `deferred`: a placeholder — a rule or entity with `deferred_by` and none of `kind`, `estimates`, `tags` — earns one finding `deferred: <N> times since case <M>` in place of its `schema` findings on those fields and of `orphan`; a page with `deferred_by` whose fields are in place earns none.
**－** `guppi lint` in a project that installed GUPPI, where `ship_stands` answers no, reports none of the pages that `is_draft_core` accepts, and no `draft` entity or rule with every counted Estimate `passed`, since the clean version keeps the `status` of a page and writes only its `passed` Estimates.
**－** A `pending` Estimate whose `method` waits for a later moment earns no `unread` finding.
**－** A `failed` Estimate earns its `unread` finding whatever its `method` says, and counts for `status` whether its `deferred_by` is empty or not.
**－** An Estimate with `once: true` whose target is a sprint page, and an Estimate without `once`, earn no finding of a one-time Estimate.

## Result

2026-11-28, Retro, uv run --project .guppi pytest -q .guppi/tests/test_lint.py: 134 passed; check_status takes its Estimates from counted_estimates and check_unread passes by an Estimate is_put_off accepts: a built page over a put-off Estimate earns no status finding, a draft one earns draft while every Estimate is passed where ship_stands answers yes, a put-off pending Estimate earns no unread finding, a put-off failed one earns unread: failed and keeps a built page its status finding; test_the_cascade_and_check_status_answer_alike runs Vault.cascade and check_status over one vault with an archived Estimate, a slug of a rule page and a put-off Estimate, each beside a passed one, and finds the page built and no status finding each time; generate.counted_estimates, lint.counted_estimates and lint.is_put_off are the functions of pages.py

## History

- 2026-09-25 created · [[decision-case-401.3]]
- 2026-09-25 status: pending → passed · raw/2026-09-24/2214/ledger.md#L44
- 2026-10-13 updated: the Criterion and purpose replaced whole — a pending Estimate whose method waits for a later moment earns no unread finding (case 799) · [[decision-case-799]]
- 2026-10-13 status: pending → passed · raw/2026-10-13/1426/ledger.md#L26
- 2026-10-15 reworded: `uv run guppi` → `uv run --project .guppi guppi` · [[decision-case-819.1]]
- 2026-10-15 reworded: `uv run pytest` → `uv run --project .guppi pytest` · [[decision-case-819.1]]
- 2026-10-15 reworded: `tests/` → `.guppi/tests/` · [[decision-case-819.1]]
- 2026-10-15 updated: the Criterion replaced whole — a draft page with core: true is a status finding where the module of ship stands · [[decision-case-822.9]]
- 2026-10-15 status: pending → passed · raw/2026-10-15/1739/ledger.md#L8
- 2026-10-31 updated: the Criterion replaced whole — a one-time Estimate whose target is not a sprint page is a status finding · [[decision-case-969.2]]
- 2026-10-31 status: pending → passed · raw/2026-10-31/1831/ledger.md#L31
- 2026-11-02 updated: the purpose names the draft pages with core: true that block the clean build, and the draft page that is no finding in an installed project · [[decision-case-996.1]]
- 2026-11-02 updated: the Criterion replaced whole — lint reports only the draft pages with core: true that block the clean build, and none shipped as draft in an installed project · [[decision-case-996.3]]
- 2026-11-02 status: pending → passed · raw/2026-11-01/2227/ledger.md#L24
- 2026-11-28 updated: the Criterion replaced whole — a pending Estimate that a defer put off is not counted for a status and earns no unread finding, and the counted Estimates come from the one judgment the cascade imports · [[decision-case-1097.2]]
- 2026-11-28 status: pending → passed · raw/2026-11-28/1722/ledger.md#L35

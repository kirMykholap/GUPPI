<!-- approved 20:05:03 · session 07430843 -->

# Session 1722 — the readings before the close of plugin, and an Estimate put off

**Map of the Cases** — cut from the Cases below, which follow whole; each box copies the box of its task line below and is no task of its own.

| Case | Name | ⛔ open stops | 🔍 open checks |
|---|---|---|---|
| 1096 | The pull request check leaves the sprint plugin | 0 | 1 |
| 1097 | A put-off Estimate keeps no page from built | 0 | 2 |
| 1098 | The shipped texts name the main branch by its setting | 0 | 8 |
| 1099 | Retro and Work approve the commands they run as they load | 0 | 2 |

```mermaid
flowchart TD
    c1096["🧩 1096 — The pull request check leaves the sprint plugin"]
    c1097["🧩 1097 — A put-off Estimate keeps no page from built"]
    c1097_1["🧩 1097.1 — The cascade does not count a put-off Estimate"]
    c1097_2["🧩 1097.2 — Lint does not count a put-off Estimate"]
    c1097_3["🧩 1097.3 — A milestone item ticks over a put-off Estimate"]
    c1098["🧩 1098 — The shipped texts name the main branch by its setting"]
    c1098_1["🧩 1098.1 — The check of the setting names no fixed branch"]
    c1098_2["🧩 1098.2 — The check of the stops names no fixed branch"]
    c1098_3["🧩 1098.3 — The check of Work Mode names no fixed branch"]
    c1098_4["🧩 1098.4 — The check of the opening Case names no fixed branch"]
    c1098_5["🧩 1098.5 — The check of the closing session names no fixed branch"]
    c1098_6["🧩 1098.6 — The check of the step outside a git repository reads its text"]
    c1098_7["🧩 1098.7 — The earlier trial shows the step outside a git repository"]
    c1098_8["🧩 1098.8 — A test finds a fixed main branch in the shipped pages"]
    c1099["🧩 1099 — Retro and Work approve the commands they run as they load"]
    c1099_1["🧩 1099.1 — Retro approves its three commands"]
    c1099_2["🧩 1099.2 — Work approves its two guppi commands"]
    c1096 --> c1097
    c1097 --> c1098
    c1098 --> c1099
    c1097 --> c1097_1
    c1097 --> c1097_2
    c1097 --> c1097_3
    c1098 --> c1098_1
    c1098 --> c1098_2
    c1098 --> c1098_3
    c1098 --> c1098_4
    c1098 --> c1098_5
    c1098 --> c1098_6
    c1098 --> c1098_7
    c1098 --> c1098_8
    c1099 --> c1099_1
    c1099 --> c1099_2
```

- 🧩 **1096 — The pull request check leaves the sprint plugin** · `vault/raw/2026-11-28/1722/cases/case-1096.md`
  - [ ] delete `estimate-sprint-plugin-pull-requests-reviewed-on-github` — entity-sprint-plugin no longer lists it; the check is kept as a Backlog line of that page
  - [ ] update `entity-sprint-plugin` — the check of a pull request from another account taken out of the sprint into its Backlog
  - [ ] create `estimate-sprint-plugin-review-check-left-the-sprint` — Whether the check of a pull request from another account has left the sprint plugin, kept only as a Backlog line of its page
  - [ ] `uv run --project .guppi guppi sprint`
  - [ ] 🔍 read `estimate-sprint-plugin-review-check-left-the-sprint` — Whether the check of a pull request from another account has left the sprint plugin, kept only as a Backlog line of its page
- 🧩 **1097 — A put-off Estimate keeps no page from built** · `vault/raw/2026-11-28/1722/cases/case-1097.md`
- 🧩 **1097.1 — The cascade does not count a put-off Estimate** · `vault/raw/2026-11-28/1722/cases/case-1097.md`
  - [ ] update `rule-page-generation` — the cascade does not count a pending Estimate that a defer put off
  - [ ] update `estimate-generate-cascades` — the Criterion replaced whole — a pending Estimate that a defer put off is not counted, a failed one is
  - [ ] update `rule-entities-schema` — an Entity is built without the reading of a pending Estimate that a defer put off
  - [ ] update `rule-rules-schema` — a Rule is built without the reading of a pending Estimate that a defer put off
  - [ ] `uv run --project .guppi guppi render`: `vault/wiki/entities/schema.yaml`
  - [ ] `uv run --project .guppi guppi render`: `vault/wiki/rules/schema.yaml`
  - [ ] `.guppi/guppi/pages.py`: a function `is_put_off(page)`, True when the page is an Estimate that stands `pending` and whose `deferred_by` holds at least one slug, read as `is_draft_core` reads a list field; its docstring names it the one judgment of a put-off Estimate, which `check_unread` of `.guppi/guppi/lint.py` imports; and a function `counted_estimates(page, by_slug)`, the Estimates that count for the status of a page: for each slug of its `estimates`, in order, the page `by_slug` gives when that page is of the category `estimates`, does not stand `archived` and is not accepted by `is_put_off`; its docstring names it the one judgment of the Estimates that count, which `cascade` of `.guppi/guppi/generate.py` and `check_status` of `.guppi/guppi/lint.py` import.
  - [ ] `.guppi/guppi/generate.py`: `cascade` takes the Estimates of a page from `counted_estimates`, imported, in place of its own filter of a missing slug and an archived Estimate; the paragraph of the cascade in the docstring says so, and that a `failed` one is counted.
  - [ ] `.guppi/tests/test_generate.py`: tests of the cascade — a page whose other Estimates passed and whose last one is `pending` with `deferred_by` becomes `built`; the same page with that one `failed` stays `draft`; a `built` page that gets a put-off `pending` Estimate stays `built`; a page whose only Estimate is put off keeps its status; a page whose `estimates` names a slug of a rule page, beside a passed Estimate, becomes `built`.
  - [ ] 🔍 read `estimate-generate-cascades`
- 🧩 **1097.2 — Lint does not count a put-off Estimate** · `vault/raw/2026-11-28/1722/cases/case-1097.md`
  - [ ] update `rule-lint` — a pending Estimate that a defer put off is not red and is not counted for a status
  - [ ] update `estimate-lint-checks-the-statuses` — the Criterion replaced whole — a pending Estimate that a defer put off is not counted for a status and earns no unread finding, and the counted Estimates come from the one judgment the cascade imports
  - [ ] update `rule-estimates-schema` — a pending Estimate that a defer put off keeps no page from built and earns no unread finding
  - [ ] update `entity-glossary` — the status rows of an Entity and a Rule: a pending Estimate that a defer put off keeps no page from built
  - [ ] `uv run --project .guppi guppi render`: `vault/wiki/estimates/schema.yaml`
  - [ ] `uv run --project .guppi guppi glossary`
  - [ ] `.guppi/guppi/lint.py`: `check_status` takes the Estimates of a page from `counted_estimates` of `.guppi/guppi/pages.py`, imported, in place of its own lookup, and `check_unread` gives no finding to an Estimate that `is_put_off` of the same module accepts, imported; the docstring of the classes `status` and `unread` says so, and that a `failed` one is counted and red.
  - [ ] `.guppi/tests/test_lint.py`: tests — a `built` page whose other Estimates passed and whose last one is put off earns no `status` finding; a `draft` page in that state earns `draft while every Estimate is passed` where `ship_stands` answers yes; a put-off `pending` Estimate whose `method` waits for nothing earns no `unread` finding; a put-off `failed` one earns its `unread` finding and keeps a `built` page a `status` finding; one test that runs the cascade of `guppi generate` and `check_status` over the same vault, once with each of the inputs where they parted before — an Estimate standing `archived` with its file still under `wiki/estimates/`, and a slug in `estimates` that names a rule page — and once with a put-off Estimate, each beside a passed Estimate, and asserts each time that the cascade sets the page `built` and `check_status` gives it no `status` finding; and one test that asserts `generate.counted_estimates` and `lint.counted_estimates` are `pages.counted_estimates`, and `lint.is_put_off` is `pages.is_put_off`.
  - [ ] 🔍 read `estimate-lint-checks-the-statuses`
- 🧩 **1097.3 — A milestone item ticks over a put-off Estimate** · `vault/raw/2026-11-28/1722/cases/case-1097.md`
  - [ ] update `rule-sprint` — a milestone item ticks over a page built over a put-off Estimate, and the Done when line of a put-off Estimate stays unticked
  - [ ] `.guppi/tests/test_sprint.py`: one test — a live sprint page whose current milestone names a page that stands `built` and lists a passed Estimate and a `pending` one with `deferred_by`, and whose own `estimates` lists a `pending` Estimate with `deferred_by`; `guppi sprint` writes the item `- [x]` with `built`, and the Done when line of the sprint page's put-off Estimate `- [ ]` with `pending`.
- 🧩 **1098 — The shipped texts name the main branch by its setting** · `vault/raw/2026-11-28/1722/cases/case-1098.md`
- 🧩 **1098.1 — The check of the setting names no fixed branch** · `vault/raw/2026-11-28/1722/cases/case-1098.md`
  - [ ] update `estimate-guppi-config-fills-the-main-branch` — the Criterion replaced whole — it names the main branch by its setting, not as main
  - [ ] 🔍 read `estimate-guppi-config-fills-the-main-branch`
- 🧩 **1098.2 — The check of the stops names no fixed branch** · `vault/raw/2026-11-28/1722/cases/case-1098.md`
  - [ ] update `estimate-where-to-stop-stops-only-on-its-conditions` — the Criterion replaced whole — it names the main branch by its setting, not as main
  - [ ] 🔍 read `estimate-where-to-stop-stops-only-on-its-conditions`
- 🧩 **1098.3 — The check of Work Mode names no fixed branch** · `vault/raw/2026-11-28/1722/cases/case-1098.md`
  - [ ] update `estimate-work-mode-runs-the-spec-on-a-branch-from-a-baseline` — the Criterion replaced whole — it names the main branch by its setting, not as main
  - [ ] 🔍 read `estimate-work-mode-runs-the-spec-on-a-branch-from-a-baseline`
- 🧩 **1098.4 — The check of the opening Case names no fixed branch** · `vault/raw/2026-11-28/1722/cases/case-1098.md`
  - [ ] update `estimate-skill-sprint-open-merges-the-closed-sprint-branch` — the Criterion replaced whole — it names the main branch by its setting, not as main
  - [ ] 🔍 read `estimate-skill-sprint-open-merges-the-closed-sprint-branch`
- 🧩 **1098.5 — The check of the closing session names no fixed branch** · `vault/raw/2026-11-28/1722/cases/case-1098.md`
  - [ ] update `estimate-skill-sprint-close-leads-the-closing-session` — the Criterion replaced whole — it names the main branch by its setting, not as main
  - [ ] 🔍 read `estimate-skill-sprint-close-leads-the-closing-session`
- 🧩 **1098.6 — The check of the step outside a git repository reads its text** · `vault/raw/2026-11-28/1722/cases/case-1098.md`
  - [ ] update `estimate-git-context-offers-git-init` — the Criterion replaced whole — it names the main branch by its setting, not as main, and its method reads the text of the step
  - [ ] 🔍 read `estimate-git-context-offers-git-init`
- 🧩 **1098.7 — The earlier trial shows the step outside a git repository** · `vault/raw/2026-11-28/1722/cases/case-1098.md`
  - [ ] create `estimate-sprint-plugin-git-init-step-read-from-the-earlier-trial` — Whether the saved transcript of the earlier trial install into a folder that was no git repository shows /hi telling the person to type ! git init -b main, the person's command making the repository in Plan Mode, and the next /hi printing main and going on
  - [ ] `uv run --project .guppi guppi sprint`
  - [ ] 🔍 read `estimate-sprint-plugin-git-init-step-read-from-the-earlier-trial` — Whether the saved transcript of the earlier trial install into a folder that was no git repository shows /hi telling the person to type ! git init -b main, the person's command making the repository in Plan Mode, and the next /hi printing main and going on
- 🧩 **1098.8 — A test finds a fixed main branch in the shipped pages** · `vault/raw/2026-11-28/1722/cases/case-1098.md`
  - [ ] create `estimate-clean-branch-pages-name-no-fixed-main-branch` — Whether a test of guppi test fails on a page that the clean version takes and that writes main as the fixed name of a branch, but for the name taken when no name is set and the value of the key in the Render of rule-guppi-config, and finds none once the pages of this change are applied
  - [ ] update `rule-clean-branch` — a test finds main written as the fixed name of a branch in the shipped pages, which name the main branch by its setting
  - [ ] update `rule-default-mode` — the git step names the main branch by its setting, not as main
  - [ ] update `rule-skill-hi` — the git step names the main branch by its setting, not as main
  - [ ] update `rule-guppi-config` — the Purpose names the main branch by its setting, not as main
  - [ ] update `rule-lessons-schema` — the example lesson names the main branch by its setting, not as main
  - [ ] `uv run --project .guppi guppi render`: `vault/wiki/lessons/schema.yaml`
  - [ ] `.guppi/tests/test_ship.py`: a test `test_the_shipped_pages_name_no_fixed_main_branch` that runs `ship.plan(REPO)` and, over the `purpose`, the `method` and each section but `## Result` and `## History` of each page it returns, asserts no place that writes `main` as the name of a branch — `main` in a code span of its own not followed by ` where`, `-b main`, `--base main`, `origin/main`, `commits/main`, `switch main`, or `"main"` outside the line `main_branch = "main"` of the `## Render` of `rule-guppi-config` — and names the page and the line of each; a list of the pages this Case rewords, the six Estimates of 1098.1 to 1098.6 and `rule-default-mode`, `rule-skill-hi`, `rule-guppi-config` and `rule-lessons-schema`, each passed by while its `## History` holds no line with `the main branch by its setting`, which a Case of a later session removes; a test `test_fixed_main_found_in_a_sample_page` over a sample tree under a temporary folder, where each form fails and the form followed by ` where` and the value line pass; both names hold `fixed_main`, and the module docstring names them with `estimate-clean-branch-pages-name-no-fixed-main-branch`.
  - [ ] 🔍 read `estimate-clean-branch-pages-name-no-fixed-main-branch` — Whether a test of guppi test fails on a page that the clean version takes and that writes main as the fixed name of a branch, but for the name taken when no name is set and the value of the key in the Render of rule-guppi-config, and finds none once the pages of this change are applied
- 🧩 **1099 — Retro and Work approve the commands they run as they load** · `vault/raw/2026-11-28/1722/cases/case-1099.md`
- 🧩 **1099.1 — Retro approves its three commands** · `vault/raw/2026-11-28/1722/cases/case-1099.md`
  - [ ] update `rule-retro` — the frontmatter of /retro approves its three commands by allowed-tools, so that they run as the skill loads in auto mode
  - [ ] create `estimate-retro-skill-approves-its-commands` — Whether the allowed-tools line of /retro names its three commands as its lines Tests, Style and Ledger write them, and no other command
  - [ ] `uv run --project .guppi guppi render`: `.claude/skills/retro/SKILL.md`
  - [ ] 🔍 read `estimate-retro-skill-approves-its-commands` — Whether the allowed-tools line of /retro names its three commands as its lines Tests, Style and Ledger write them, and no other command
- 🧩 **1099.2 — Work approves its two guppi commands** · `vault/raw/2026-11-28/1722/cases/case-1099.md`
  - [ ] update `rule-work-mode` — the frontmatter of /work approves its two guppi commands by allowed-tools, so that they run as the skill loads in auto mode
  - [ ] create `estimate-work-mode-skill-approves-its-commands` — Whether the allowed-tools line of /work names its two guppi commands as its lines Tests and Lint write them, and no other command
  - [ ] `uv run --project .guppi guppi render`: `.claude/skills/work/SKILL.md`
  - [ ] 🔍 read `estimate-work-mode-skill-approves-its-commands` — Whether the allowed-tools line of /work names its two guppi commands as its lines Tests and Lint write them, and no other command

## Case 1096 — The pull request check leaves the sprint plugin

> **context:**
> The sprint page `entity-sprint-plugin` is the Definition of done of the sprint `plugin`. Its Done-when paragraph names a pull request from another account, checked and reviewed on GitHub, and its `estimates` list `estimate-sprint-plugin-pull-requests-reviewed-on-github`, which stands `pending`; its `method` waits for a pull request from a second account in a session of the sprint before its close. The person expects no such pull request soon, so the sprint cannot be done while the Estimate stays. The close cannot carry an Estimate of the sprint page into the next sprint, as `estimate-sprint-close-settles-unread-estimates` states, so the person chose to delete the Estimate now and keep the check as a Backlog line of the sprint page. The `delete` of `generate.py` (function `delete`, read whole) sets the page `archived` and writes History, and does not touch the `estimates` of the target, so the `update` of the sprint page sets its `estimates` without the slug. A Grep of the pattern `estimate-sprint-plugin-pull-requests-reviewed-on-github|a pull request from another account is checked and reviewed on GitHub` over the root of the repository with the glob `{vault/wiki,.claude,.guppi}/**` printed four files: `vault/wiki/brief.md`, `vault/wiki/sprint.md`, `vault/wiki/log.md` and `vault/wiki/entities/entity-sprint-plugin.md`. The librarian writes `brief.md` and `log.md`, and `guppi sprint` writes `sprint.md`, so the sprint line of the tasks rewrites `sprint.md`. The `purpose` field and the first sentence of the Purpose of the sprint page still say that GUPPI stands on GitHub ready for pull requests from others. That clause stands. Case 794 set up the repository for pull requests, as the Closed line of the page records, and `rule-github-repository` governs that set-up. After the delete, no Estimate reads a pull request from another account. Case 1097 lets a `pending` Estimate whose `deferred_by` is not empty keep no page from `built` and from lint; its finished file, read whole, changes `rule-page-generation`, `rule-lint`, three schemas, `entity-glossary`, two Estimates and the code of the cascade and of lint, and none of the pages this Case changes. This Case does not use it, since the person chose the delete, and the two do not clash: the deleted Estimate stands `archived`, which the cascade does not count either way. A choice of form: the change is checked by a new one-off Estimate of the sprint page, since no Estimate of the page checks what it lists. The note of the check listed the pages and files that name `entity-sprint-plugin`. `estimate-sprint-plugin-done-counts-a-one-off-reading` speaks of the Done-when paragraph: it is a one-off Estimate that has passed, so it gets no `update`, and its Criterion speaks of one-off readings, which the new paragraph keeps. In `.guppi/guppi/lint.py`, `.guppi/tests/test_lint.py` and `.guppi/tests/test_prespec.py`, the slug stands only in a docstring, in method strings and in made-up vaults under a temporary folder, so they stand. The other listed pages and Estimates name the sprint page only as their target or as a link, and they stand. The finished files of Cases 1098 and 1099 were read at the lines that name `entity-sprint-plugin`: Case 1099 names it only in its `context`, and Case 1098.7 creates `estimate-sprint-plugin-git-init-step-read-from-the-earlier-trial` on it. A `create` adds its slug to the `estimates` of its target by the backlink of `generate.py`, which adds no slug that stands there already, so the `set` of this Case lists its own new Estimate, and the list keeps it and no slug twice whatever order the entries run in. The check of this file refuses a link in the `set` to the Estimate of 1098.7, a page another Case creates, so the `set` leaves it out: it holds only where this `update` applies before the `create` of 1098.7, as Case 1098 asks. No `error` lesson stands in the session's ledger.

> **problem:**
> An Estimate whose reading needs a pull request from a second account holds up the sprint `plugin`, and no such pull request will come soon.

> **recommend:**
> - **How the Estimate leaves the sprint `plugin`**
>   - Recommended: (a) delete it now and keep the idea in the Backlog.
>   - Answer: agreed, (a).
> - **Change**
>   - Asked: the person agreed with a finding of pre-spec that the `then` line on the Done-when paragraph reads as false, since the same paragraph keeps "ready for pull requests from others".
>   - Taken: the line now judges only the sentence that opens with "Done when", and a `－` line keeps the rest of the Purpose out of the reading.

> **given:**
> `entity-sprint-plugin`: the sprint page, its Done-when paragraph, its `estimates` and its Backlog.
> **＋** `estimate-sprint-plugin-pull-requests-reviewed-on-github`: the Estimate that is deleted.
> **＋** `estimate-sprint-plugin-review-check-left-the-sprint`: the new one-off check of the change.
> **＋** `rule-sprint-close`: an unread Estimate of the sprint page is read or archived at the close.
> **＋** `vault/wiki/estimates/`: the folder where the deleted Estimate stands `archived`.

> **when:**
> Someone reads `entity-sprint-plugin` and `vault/wiki/estimates/` after the librarian's run of the session that applies this change.

> **then:**
> `entity-sprint-plugin` does not list `estimate-sprint-plugin-pull-requests-reviewed-on-github` in `estimates`.
> **＋** The sentence of the Purpose of `entity-sprint-plugin` that opens with "Done when" does not name a pull request from another account.
> **－** The rest of the Purpose of `entity-sprint-plugin` is not judged for a pull request from another account.
> **＋** A Backlog line of `entity-sprint-plugin` keeps the check of a pull request from another account as later work.
> **＋** `estimate-sprint-plugin-pull-requests-reviewed-on-github` stands `archived`.

```then
create:
- slug: estimate-sprint-plugin-review-check-left-the-sprint
  ref: entity-sprint-plugin
  kind: QA
  once: true
  purpose: Whether the check of a pull request from another account has left the sprint plugin, kept only as a Backlog line of its page
  method: 'by hand, after the librarian''s run of this session: the live entity-sprint-plugin and vault/wiki/estimates/ read against the Criterion'
  tags:
  - sprint
  - github
update:
- slug: entity-sprint-plugin
  replace:
  - old: the README describes the project, a pull request from another account is checked and reviewed on GitHub, CI writes the clean branch
    new: the README describes the project, CI writes the clean branch
  - old: taken out of rule-spec-box (case 962)
    new: |-
      taken out of rule-spec-box (case 962)
      - The check of a pull request from another account: a pull request from a second account runs the checks of CI on GitHub and the owner reviews and merges it; taken out of the sprint, since no such pull request will come soon (case 1096)
  set:
    estimates:
    - '[[estimate-sprint-plugin-close-steps-run-from-the-line]]'
    - '[[estimate-sprint-plugin-readme-describes-the-project]]'
    - '[[estimate-sprint-plugin-ci-writes-a-clean-branch]]'
    - '[[estimate-sprint-plugin-installs-as-a-plugin]]'
    - '[[estimate-sprint-plugin-check-finds-no-bare-slug-link]]'
    - '[[estimate-sprint-plugin-lesson-root-cause-holds-no-bare-link]]'
    - '[[estimate-sprint-plugin-link-graph-is-gone]]'
    - '[[estimate-sprint-plugin-frontierguard-build-read-its-folders-readers]]'
    - '[[estimate-sprint-plugin-case-guppi-level-trial-decided]]'
    - '[[estimate-sprint-plugin-done-counts-a-one-off-reading]]'
    - '[[estimate-sprint-plugin-uv-build-range-holds-the-uv-of-the-machine]]'
    - '[[estimate-sprint-plugin-passed-one-off-estimate-is-not-read-again]]'
    - '[[estimate-sprint-plugin-skills-name-the-main-branch-by-its-setting]]'
    - '[[estimate-sprint-plugin-vault-writer-texts-name-the-main-branch]]'
    - '[[estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main]]'
    - '[[estimate-sprint-plugin-retro-loads-in-the-cli]]'
    - '[[estimate-sprint-plugin-plugin-milestone-holds-the-merge-and-the-close]]'
    - '[[estimate-sprint-plugin-code-mode-cost-measured]]'
    - '[[estimate-sprint-plugin-code-mode-hooks-answer-its-calls]]'
    - '[[estimate-sprint-plugin-edit-takes-a-file-a-hook-changed]]'
    - '[[estimate-sprint-plugin-first-sketch-picture-is-small]]'
    - '[[estimate-sprint-plugin-review-check-left-the-sprint]]'
  change: the check of a pull request from another account taken out of the sprint into its Backlog
delete:
- slug: estimate-sprint-plugin-pull-requests-reviewed-on-github
  impact: entity-sprint-plugin no longer lists it; the check is kept as a Backlog line of that page
```

```tasks
- [ ] delete `estimate-sprint-plugin-pull-requests-reviewed-on-github`
- [ ] update `entity-sprint-plugin`
- [ ] create `estimate-sprint-plugin-review-check-left-the-sprint`
- [ ] `uv run --project .guppi guppi sprint`
- [ ] read `estimate-sprint-plugin-review-check-left-the-sprint`
```

## Case 1097 — A put-off Estimate keeps no page from built

> **context:**
> A short `defer` Case can already put off an Estimate. `guppi generate` adds the Decision to the field `deferred_by` of the Estimate, `backlog.md` lists it, and the brief leaves its reading out of Work. A later Case that supersedes the defer takes it back. But the Estimate stays `pending`, and the readers that judge whether a page is done still count it. The function `cascade` of `.guppi/guppi/generate.py`, which I read whole, counts every Estimate of a page that has a page and does not stand `archived`. `check_status` of `.guppi/guppi/lint.py`, which I read whole with its caller `lint`, counts every Estimate that `by_slug` holds. `check_unread` gives a finding to every `pending` Estimate whose `method` waits for no later moment. So an Estimate that nobody can read soon keeps its page in `draft`, and keeps lint red, after the person has put it off. The person chose three things. The mark is the `deferred_by` that a defer already writes, and no new status. A put-off Estimate stops holding up the `built` of its page and lint, but not `sprint.md` or `guppi sprint-close`. Only a `pending` one stops holding things up, and a `failed` one holds its page up as before. Case 1097.1 changes the cascade and Case 1097.2 changes lint. After `/pre-spec`, the person chose two more things. The cascade and lint take the Estimates that count from one shared function. A milestone item whose page becomes `built` over a put-off Estimate ticks, and Case 1097.3 states it. The shared function is `counted_estimates`, and the put-off judgment is `is_put_off`, both new in `.guppi/guppi/pages.py`, which both modules already import from. A Grep of `.guppi/guppi/` for `deferred_by`, in the mode that prints the paths, printed 11 files: `ratified.py`, `casecheck.py`, `prespec.py`, `ledger.py`, `sprint_close.py`, `generate.py`, `lint.py`, `backlog.py`, `pages.py`, `sprint.py` and `materialize.py`. I read each hit around its line. No hit judges whether an Estimate holds up the status of its page, so the predicate is no second copy (`rule-one-judgment-one-implementation`). `deferred` of `.guppi/guppi/backlog.py`, which I read whole, judges something else: whether a page of any category and any status is listed. So it keeps its own test of the field. Before this Case, `cascade` and `check_status` part on two inputs. The cascade looks a slug up only among the pages of `wiki/estimates/` and passes by one that stands `archived` there. Lint looks a slug up among all the live pages that `lint` reads and passes by only a missing one. So an Estimate that stands `archived` with its file still under `wiki/estimates/`, and a slug that names a page of another category, are counted by lint and not by the cascade. Since neither of the two answers can be named as the shared one, I asked the person, who chose the answer of the cascade for both. `counted_estimates` gives that answer, and the test of 1097.2 runs both sides over each of the two inputs and over a put-off Estimate. Some readers stay as they are, by the person's choice. `render` of `.guppi/guppi/sprint.py` ticks a Done when line only on `passed`, so the Done when lines of a sprint page stay as they are, a put-off Estimate there included. `Close.judge_estimates` of `.guppi/guppi/sprint_close.py` still asks for a name on the close line. `is_draft_core` of `.guppi/guppi/pages.py` still blocks a page with `core: true` that has never been `built` or has a `failed` Estimate. `ships` of `.guppi/guppi/ship.py` writes only `passed` Estimates, and `shipped_page` drops from `estimates` each slug that the copy does not write. A page that the cascade now sets `built` over a put-off Estimate ticks its milestone item in `sprint.md`, by `plain_or_item`, which ticks an item whose pages stand `built`. Case 1097.3 states that tick and adds a test of it, with no change to the code of `guppi sprint`. Its check is `estimate-sprint-renders-the-backlog`, whose Criterion already ticks an item when each page it names stands `built`, `passed` or `archived`, so that Criterion stands and is not set `pending`. `rule-sprint`, read whole, says when an item is ticked in its Purpose, so it gets a pair there. Its sentence on Done when, that a line is ticked only when its Estimate is `passed`, stays true. A page whose only Estimate is put off keeps its status, the same as a page whose only Estimate is archived. A Grep for the texts that say a page is `built` once every Estimate passes, by the pattern `` (all|every one of) (of )?its (live )?Estimates (pass|are)|every (live )?Estimate (of it )?(passes|is passed|`passed`)|Estimates are all|built.{0,40}(once|when|only).{0,30}(Estimate|passes) `` over the root of the repository with the glob `{vault/wiki,.claude,.guppi/guppi}/**`, printed 15 files. `vault/wiki/glossary.md`, `vault/wiki/rules/schema.yaml`, `vault/wiki/entities/schema.yaml` and `vault/wiki/estimates/schema.yaml` are renders of the pages this Case changes. `rule-estimates-schema`, `rule-entities-schema`, `rule-rules-schema` and `entity-glossary` get a pair each where the text is now false. `rule-lint`, `estimate-lint-checks-the-statuses` and `estimate-generate-cascades` change in 1097.2 and 1097.1. `.guppi/guppi/generate.py` and `.guppi/guppi/lint.py` change their docstrings in the same tasks. `rule-clean-branch` and `estimate-clean-branch-refuses-a-draft-core-page` stand, since they state `is_draft_core`, which this Case does not change. In `rule-lint`, its Purpose sentence that a `pending` Estimate is red until its reading becomes false, and the pair of 1097.2 fixes it. In `rule-page-generation`, no sentence says what the cascade counts, so 1097.1 adds one. The row `deferred_by` of `entity-glossary` stands, since it says where the field is written and shown and nothing about `built`. A Grep of `.guppi/tests/` for `schema\.yaml` printed 10 files: `test_ratified.py`, `test_generate.py`, `test_prespec.py`, `test_lint.py`, `test_ship.py`, `test_casecheck.py`, `test_materialize.py`, `test_schemas.py`, `test_case_schema.py` and `test_orchestration.py`. Five of them read the live schema files. `test_schemas.py` reads their lists, `test_generate.py` copies them with their descriptions replaced, `copy_schemas` of `test_materialize.py` copies them for the keys they list, and `test_case_schema.py` and `test_orchestration.py` copy them whole. The live tests of `test_ship.py` build the copy from the working tree and run its tests, which this Case's tests join. This Case changes only the prose of three schemas, so no list changes and none of these tests fails. The Estimates of the changed pages were read by `purpose`. Only `estimate-generate-cascades` and `estimate-lint-checks-the-statuses` speak of what counts for a status, and their Criteria are replaced. The `purpose` of `estimate-generate-cascades` names no count, so it stands. The `purpose` of `estimate-lint-checks-the-statuses` names the `unread` finding of every `pending` Estimate, so it is set anew. Each new Criterion keeps the other lines of the old one word for word. Some lines change on purpose. In `estimate-generate-cascades`, the first line now counts only the counted Estimates, and the last line now says the page has no counted Estimate. In `estimate-lint-checks-the-statuses`, the `When` now reads `deferred_by`, and four lines change: the first `status` line, the `unread` line, the line on a project that installed GUPPI, and the line on a `failed` Estimate. The two sub-cases state one rule for two readers, the cascade and lint, so their `then` lines share most of their words. The test of 1097.2 asserts that the two answer alike. The check of this file listed the texts that name the pages and files this Case changes, and I judged them by their purpose lines. Four of them speak of a reader near this change, and each stands. `estimate-clean-branch-refuses-a-draft-core-page` states `is_draft_core`, `estimate-clean-branch-ships-the-passed-estimates` states `ships`, `estimate-backlog-renders` states `deferred` of the backlog, and `estimate-prespec-notes-a-page-the-cascade-archives` states the archive steps of the cascade. This Case changes none of them. The others speak of other things. The session's ledger holds no lesson line. After its build ended, I read the file of Case 1096, `vault/raw/2026-11-28/1722/cases/case-1096.md`, whole. It deletes `estimate-sprint-plugin-pull-requests-reviewed-on-github`, takes it out of the `estimates` of `entity-sprint-plugin`, keeps its check as a Backlog line of that page, and creates the one-off `estimate-sprint-plugin-review-check-left-the-sprint`. It changes none of the pages or files this Case changes, and it does not use the defer. So the two do not clash. The sprint page no longer lists the deleted Estimate in `estimates`, so neither the cascade nor lint counts it, with this Case or without it. The check named `vault/raw/2026-11-28/1722/cases/case-1098.md` and `vault/raw/2026-11-28/1722/cases/case-1099.md`. I did not read them, since Cases 1098 and 1099 are built at the same time as this one. Among the texts that name `rule-sprint`, `.guppi/guppi/sprint.py` or `guppi sprint`, judged by their purpose lines, only `estimate-sprint-ticks-a-read-one-off-estimate` speaks of what 1097.3 states. It leaves a `pending` Estimate unticked under Done when, which the `－` line of 1097.3 keeps, so it stands. The `then` of 1097.3 speaks of a page that stands `built`, as 1097.1 and 1097.2 do, so their lines share words while each states another reader.

> **problem:**
> An Estimate that the person has put off by a defer still keeps its page from `built` and keeps lint red, so a check that nobody can read soon holds up the work it checks.

> **recommend:**
> - **How a put-off Estimate is marked**
>   - Recommended: (a) the defer mark that exists, `deferred_by`; no new status.
>   - Answer: agreed, (a).
> - **What a put-off Estimate stops holding up**
>   - Recommended: (a) the `built` of its page, and lint; `sprint.md` and `guppi sprint-close` stay as they are.
>   - Answer: agreed, (a).
> - **A put-off Estimate that has failed**
>   - Recommended: (a) only a `pending` one stops holding up its page.
>   - Answer: agreed, (a).
> - **Which Estimates count for the status of a page, in the cascade and in lint**
>   - Recommended: (a) one shared judgment in `.guppi/guppi/pages.py` of the Estimates that count, used by the cascade and by lint, with a test over an archived Estimate, a slug of another category and a put-off Estimate.
>   - Answer: agreed, (a).
> - **A milestone item whose page becomes built over a put-off Estimate**
>   - Recommended: (a) it ticks, as for any built page, and the Case states the tick among its results.
>   - Answer: agreed, (a).

### Case 1097.1 — The cascade does not count a put-off Estimate

> **given:**
> `rule-page-generation`: the rule of `guppi generate` and its cascade.
> **＋** `estimate-generate-cascades`: its Criterion is replaced whole.
> **＋** `.guppi/guppi/pages.py`: the module that gets the one judgment of a put-off Estimate and of the Estimates that count for a page.
> **＋** `.guppi/guppi/generate.py`: the cascade.
> **＋** `.guppi/guppi/sprint_close.py`: the close of a sprint, which imports the judgment of the kept Decision pages.
> **＋** `.guppi/tests/test_generate.py`: the tests of the cascade.
> **＋** `rule-entities-schema`: the schema whose `status` text says when an Entity is built.
> **＋** `rule-rules-schema`: the schema whose `status` text says when a Rule is built.
> **＋** `vault/wiki/`: the live pages that the cascade reads, in the folders `vault/wiki/decisions/`, `wiki/estimates/` and `wiki/lessons/` among others.

> **when:**
> `uv run --project .guppi guppi generate` runs the cascade after all entries of a unit.

> **then:**
> An entity or rule whose counted Estimates are all `passed` becomes `built`; a `built` one with a counted Estimate not `passed` returns to `draft`; the counted Estimates are those that `counted_estimates` of `.guppi/guppi/pages.py` gives — each slug of `estimates` that names a page of `wiki/estimates/` that does not stand `archived` and that `is_put_off` of the same module does not accept, one that stands `pending` and whose `deferred_by` is not empty — so an Estimate standing `archived` with its file still under `wiki/estimates/`, a slug with no page or with a page of another category, and a put-off Estimate are not counted; History `status: a → b · cascade`.
> **＋** An Estimate that stands `failed` is counted whether its `deferred_by` is empty or not.
> **＋** A Decision page with `status: superseded` becomes `archived` with History `archived · superseded`, unless a page of `vault/wiki/` that is no Decision page and does not stand `archived` names it in `deferred_by` or `addressed_by`; `superseded_by` and `deferred_by` are not touched.
> **＋** Such a named Decision page stays `superseded` under `vault/wiki/decisions/`, and becomes `archived` at the first run after no such page names it.
> **＋** The pages that keep a Decision page are judged by one function and one list of fields of `.guppi/guppi/generate.py`, and `.guppi/guppi/sprint_close.py` imports both for the Decision pages it keeps at the close of a sprint.
> **＋** Every `clustered` child of an Insight with `status: actioned` becomes `archived` with History `archived · insight actioned`; the Insight's `children` does not change.
> **＋** The `severity` of every Insight is recounted: a child's status is read under `wiki/lessons/`, else in the archive; a child with no page counts live; an `open` Insight at 0 becomes `archived` with History `archived · no live child`, `children` kept; an `actioned` one at 0 stays.
> **－** A page with no counted Estimate keeps its status, and the cascade writes no section of any page.

```then
update:
- slug: rule-page-generation
  replace:
  - old: (as set in case 982.1). The script moves no line of the sprint page
    new: '(as set in case 982.1). An Estimate that stands `pending` and whose `deferred_by` is not empty, one that a `defer` put off, keeps no page from `built`: the cascade counts it no more than an archived one, and it counts a `failed` one whether a `defer` put it off or not (as set in case 1097.1). The script moves no line of the sprint page'
  change: the cascade does not count a pending Estimate that a defer put off
- slug: estimate-generate-cascades
  set:
    status: pending
  change: the Criterion replaced whole — a pending Estimate that a defer put off is not counted, a failed one is
- slug: rule-entities-schema
  replace:
  - old: '`status: built` follows from every Estimate having passed.'
    new: '`status: built` follows from every Estimate having passed, but for a `pending` one that a `defer` put off.'
  - old: an Entity is built only once all of its Estimates pass — a graph property.
    new: an Entity is built only once all of its Estimates pass, but for a `pending` one that a `defer` put off — a graph property.
  change: an Entity is built without the reading of a pending Estimate that a defer put off
- slug: rule-rules-schema
  replace:
  - old: Set by the cascade of `generate` once every Estimate passes, never by hand.
    new: Set by the cascade of `generate` once every Estimate passes, but for a `pending` one that a `defer` put off, never by hand.
  change: a Rule is built without the reading of a pending Estimate that a defer put off
```

```tasks
- [ ] update `rule-page-generation`
- [ ] update `estimate-generate-cascades`
- [ ] update `rule-entities-schema`
- [ ] update `rule-rules-schema`
- [ ] `uv run --project .guppi guppi render`: `vault/wiki/entities/schema.yaml`
- [ ] `uv run --project .guppi guppi render`: `vault/wiki/rules/schema.yaml`
- [x] `.guppi/guppi/pages.py`: a function `is_put_off(page)`, True when the page is an Estimate that stands `pending` and whose `deferred_by` holds at least one slug, read as `is_draft_core` reads a list field; its docstring names it the one judgment of a put-off Estimate, which `check_unread` of `.guppi/guppi/lint.py` imports; and a function `counted_estimates(page, by_slug)`, the Estimates that count for the status of a page: for each slug of its `estimates`, in order, the page `by_slug` gives when that page is of the category `estimates`, does not stand `archived` and is not accepted by `is_put_off`; its docstring names it the one judgment of the Estimates that count, which `cascade` of `.guppi/guppi/generate.py` and `check_status` of `.guppi/guppi/lint.py` import.
- [x] `.guppi/guppi/generate.py`: `cascade` takes the Estimates of a page from `counted_estimates`, imported, in place of its own filter of a missing slug and an archived Estimate; the paragraph of the cascade in the docstring says so, and that a `failed` one is counted.
- [x] `.guppi/tests/test_generate.py`: tests of the cascade — a page whose other Estimates passed and whose last one is `pending` with `deferred_by` becomes `built`; the same page with that one `failed` stays `draft`; a `built` page that gets a put-off `pending` Estimate stays `built`; a page whose only Estimate is put off keeps its status; a page whose `estimates` names a slug of a rule page, beside a passed Estimate, becomes `built`.
- [ ] read `estimate-generate-cascades`
```

### Case 1097.2 — Lint does not count a put-off Estimate

> **given:**
> `rule-lint`: the rule of `guppi lint`.
> **＋** `estimate-lint-checks-the-statuses`: its Criterion is replaced whole and its `purpose` set anew.
> **＋** `.guppi/guppi/lint.py`: `check_status` and `check_unread`.
> **＋** `.guppi/guppi/pages.py`: `counted_estimates`, `is_put_off`, `is_draft_core` and `ship_stands`, which lint imports.
> **＋** `.guppi/guppi/ledger.py`: `is_sprint_page`, the judgment of a sprint page.
> **＋** `.guppi/tests/test_lint.py`: the tests of lint.
> **＋** `rule-estimates-schema`: the schema whose `target` and `deferred_by` texts say what holds a page from built.
> **＋** `entity-glossary`: the terms, whose status rows of an Entity and a Rule say when a page is built.
> **＋** `vault/wiki/`: the live pages that lint reads, the folder `wiki/estimates/` and the sprint page `entity-sprint-<id>` among them.
> **＋** `/hi`: the start of a session, one of the later moments a `method` may wait for.

> **when:**
> `uv run --project .guppi guppi lint` reads the `status` of the live pages under `vault/wiki/`, and the `method`, the `target`, the `once` and the `deferred_by` of each Estimate.

> **then:**
> `status`: a `built` entity or rule with a counted Estimate not `passed`, a `draft` one with every counted Estimate `passed`; the counted Estimates are those that `counted_estimates` of `.guppi/guppi/pages.py` gives, so an Estimate standing `archived` with its file still under `wiki/estimates/`, a slug with no page or with a page of another category, and an Estimate that `is_put_off` of the same module accepts — one that stands `pending` and whose `deferred_by` is not empty — are not counted, and a page with no counted Estimate is not judged for these two.
> **＋** `check_status` and the cascade of `guppi generate` take the counted Estimates of a page from the same `counted_estimates`, so a page that the cascade sets `built` earns no `status` finding, whatever archived, foreign or put-off slug its `estimates` holds.
> **＋** `status`: where `ship_stands` of `.guppi/guppi/pages.py` finds the module of the command `ship`, each entity or rule that `is_draft_core` accepts — one with `core: true` that stands `draft` and whose `## History` holds no line that set it `built`, or one of whose Estimates stands `failed` — with Estimates or without, one finding each, and none on another `draft` page with `core: true`.
> **＋** `status`: an Estimate `passed` or `failed` without `## Result`; an Estimate whose `target` is not an entity or a rule, or does not list it in `estimates`.
> **＋** `status`: an Estimate with `once: true` whose `target` is not a sprint page `entity-sprint-<id>`, as `is_sprint_page` of `.guppi/guppi/ledger.py` judges it, one finding.
> **＋** `unread`: every Estimate `failed`, and every Estimate `pending` whose `method` does not wait for a later moment and that `is_put_off` does not accept, one finding each, `unread: <status>`.
> **＋** A `method` waits for a later moment when a part of it between two `;` opens with `after`, or with `by hand, after`, and names its event before a colon, or names a later session, the next session, a session after another, a session of a sprint, the session that closes one, the librarian or `/hi`.
> **＋** `deferred`: a placeholder — a rule or entity with `deferred_by` and none of `kind`, `estimates`, `tags` — earns one finding `deferred: <N> times since case <M>` in place of its `schema` findings on those fields and of `orphan`; a page with `deferred_by` whose fields are in place earns none.
> **－** `guppi lint` in a project that installed GUPPI, where `ship_stands` answers no, reports none of the pages that `is_draft_core` accepts, and no `draft` entity or rule with every counted Estimate `passed`, since the clean version keeps the `status` of a page and writes only its `passed` Estimates.
> **－** A `pending` Estimate whose `method` waits for a later moment earns no `unread` finding.
> **－** A `failed` Estimate earns its `unread` finding whatever its `method` says, and counts for `status` whether its `deferred_by` is empty or not.
> **－** An Estimate with `once: true` whose target is a sprint page, and an Estimate without `once`, earn no finding of a one-time Estimate.

```then
update:
- slug: rule-lint
  replace:
  - old: a `pending` Estimate is red until its reading, but for one whose `method` waits for a later moment
    new: a `pending` Estimate is red until its reading, but for one that a `defer` put off, whose `deferred_by` is not empty, since `backlog.md` lists it and it keeps no page from `built`, and one whose `method` waits for a later moment
  change: a pending Estimate that a defer put off is not red and is not counted for a status
- slug: estimate-lint-checks-the-statuses
  set:
    purpose: A status its counted Estimates do not support, counted by the judgment the cascade uses, where an archived Estimate, a slug of another category and a pending Estimate that a defer put off are not counted, a draft page with core true that blocks the clean build where the command ship stands, a failed Estimate, a pending Estimate whose reading does not wait for a later moment and that no defer put off, a one-time Estimate whose target is not a sprint page, and a placeholder are findings of lint, and a draft page with every counted Estimate passed is none where the command ship is missing
    status: pending
  change: the Criterion replaced whole — a pending Estimate that a defer put off is not counted for a status and earns no unread finding, and the counted Estimates come from the one judgment the cascade imports
- slug: rule-estimates-schema
  replace:
  - old: Without it the cascade — an Entity is `built` only once all its Estimates pass — cannot be computed.
    new: Without it the cascade — an Entity is `built` only once all its Estimates pass, but for a `pending` one that a `defer` put off — cannot be computed.
  - old: under the condition that `rule-case-protocol` sets, never by hand (case 781).
    new: under the condition that `rule-case-protocol` sets, never by hand (case 781). While the Estimate stands `pending` and the list is not empty, the cascade of `generate` and lint do not count it against its target, which can become `built` without its reading, and lint gives it no `unread` finding; a `failed` one counts whether the list is empty or not (as set in cases 1097.1 and 1097.2).
  change: a pending Estimate that a defer put off keeps no page from built and earns no unread finding
- slug: entity-glossary
  replace:
  - old: '| Entity (status) | `draft` / `built` / `archived`; `built` is set by the cascade of `generate` once every Estimate passes, never by hand |'
    new: '| Entity (status) | `draft` / `built` / `archived`; `built` is set by the cascade of `generate` once every Estimate passes, but for a `pending` one that a `defer` put off, never by hand |'
  - old: '| Rule (status) | `draft` / `built` / `archived`; `built` is set by the cascade of `generate` once every Estimate passes, never by hand |'
    new: '| Rule (status) | `draft` / `built` / `archived`; `built` is set by the cascade of `generate` once every Estimate passes, but for a `pending` one that a `defer` put off, never by hand |'
  change: 'the status rows of an Entity and a Rule: a pending Estimate that a defer put off keeps no page from built'
```

```tasks
- [ ] update `rule-lint`
- [ ] update `estimate-lint-checks-the-statuses`
- [ ] update `rule-estimates-schema`
- [ ] update `entity-glossary`
- [ ] `uv run --project .guppi guppi render`: `vault/wiki/estimates/schema.yaml`
- [ ] `uv run --project .guppi guppi glossary`
- [x] `.guppi/guppi/lint.py`: `check_status` takes the Estimates of a page from `counted_estimates` of `.guppi/guppi/pages.py`, imported, in place of its own lookup, and `check_unread` gives no finding to an Estimate that `is_put_off` of the same module accepts, imported; the docstring of the classes `status` and `unread` says so, and that a `failed` one is counted and red.
- [x] `.guppi/tests/test_lint.py`: tests — a `built` page whose other Estimates passed and whose last one is put off earns no `status` finding; a `draft` page in that state earns `draft while every Estimate is passed` where `ship_stands` answers yes; a put-off `pending` Estimate whose `method` waits for nothing earns no `unread` finding; a put-off `failed` one earns its `unread` finding and keeps a `built` page a `status` finding; one test that runs the cascade of `guppi generate` and `check_status` over the same vault, once with each of the inputs where they parted before — an Estimate standing `archived` with its file still under `wiki/estimates/`, and a slug in `estimates` that names a rule page — and once with a put-off Estimate, each beside a passed Estimate, and asserts each time that the cascade sets the page `built` and `check_status` gives it no `status` finding; and one test that asserts `generate.counted_estimates` and `lint.counted_estimates` are `pages.counted_estimates`, and `lint.is_put_off` is `pages.is_put_off`.
- [ ] read `estimate-lint-checks-the-statuses`
```

### Case 1097.3 — A milestone item ticks over a put-off Estimate

> **given:**
> `rule-sprint`: the rule of `guppi sprint` and of `vault/wiki/sprint.md`.
> **＋** `.guppi/guppi/sprint.py`: the render of `vault/wiki/sprint.md`, which this Case does not change.
> **＋** `.guppi/tests/test_sprint.py`: the tests of the render.
> **＋** `estimate-sprint-renders-the-backlog`: the check of the ticks of an item, whose Criterion stands.
> **＋** `entity-sprint-<id>`: the live sprint page, its `## Milestones` and its `estimates`.

> **when:**
> `uv run --project .guppi guppi sprint` writes `vault/wiki/sprint.md` from the live page `entity-sprint-<id>`, after the cascade of `guppi generate` set a page that an item of the current milestone names `built` over a `pending` Estimate whose `deferred_by` is not empty.

> **then:**
> The item stands `- [x]`, as for any page that stands `built`, its status `built` after ` · `.
> **－** A put-off Estimate that `entity-sprint-<id>` lists in `estimates` keeps its Done when line unticked, its status `pending` after ` · `.

```then
update:
- slug: rule-sprint
  replace:
  - old: is ticked when each of them is `built`, `passed` or `archived`, the statuses after ` · ` in the order of the slugs;
    new: is ticked when each of them is `built`, `passed` or `archived`, a page that the cascade set `built` over a `pending` Estimate that a `defer` put off too, the statuses after ` · ` in the order of the slugs;
  change: a milestone item ticks over a page built over a put-off Estimate, and the Done when line of a put-off Estimate stays unticked
```

```tasks
- [ ] update `rule-sprint`
- [x] `.guppi/tests/test_sprint.py`: one test — a live sprint page whose current milestone names a page that stands `built` and lists a passed Estimate and a `pending` one with `deferred_by`, and whose own `estimates` lists a `pending` Estimate with `deferred_by`; `guppi sprint` writes the item `- [x]` with `built`, and the Done when line of the sprint page's put-off Estimate `- [ ]` with `pending`.
```

## Case 1098 — The shipped texts name the main branch by its setting

> **context:**
> The setup Case of a new project writes the name of its main branch into the key `main_branch` of `guppi.toml`, and `guppi render` puts that name where a Render writes `{{main_branch}}` (case 1070). Six passed Estimates of the shipped core still write `main` as a fixed word. So in a project made by `git init -b master`, the setup Case took `master`, and at `/pre-spec` `ask-guppi` found these six false there: in the transcript `~/.claude/projects/C--PROJECTS-guppi-master-test/2f750b78-68d2-40eb-b075-2b8e41c04686.jsonl`, line 601, it names `estimate-guppi-config-fills-the-main-branch`, `estimate-where-to-stop-stops-only-on-its-conditions`, `estimate-work-mode-runs-the-spec-on-a-branch-from-a-baseline`, `estimate-skill-sprint-open-merges-the-closed-sprint-branch`, `estimate-skill-sprint-close-leads-the-closing-session` and `estimate-git-context-offers-git-init`. For example, the Criterion of the Work Mode Estimate says that the agent stops on the branch `main`, but `/work` rendered there says `master`. The person renamed the branch to `main` in that test. The reading line of `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` in this session's ledger, line 14 of `vault/raw/2026-11-28/1722/ledger.md`, says `failed`. The live page still stands `pending`, and that line sets it `failed` at the librarian's run. The person chose four things. The six Criteria name the main branch by the setting, and each is read again. Three sentences of shipped rule pages are reworded too. The step outside a git repository gets a lasting check that reads its text and a one-off check that reads the saved log of the earlier trial. A test guards the shipped pages against a new fixed `main`. `rule-skill-setup` does not change: once the Estimates name the branch by the setting, taking `master` from `/hi` is right. A Grep of `vault/wiki/estimates/` for `` `main`|-b main|base main|/main\b|switch main|branch `main|into `main|on `main|origin/main|commits/main `` printed 20 files. Besides the six, those that ship — `passed`, with a target that has `core: true`, as `ships` and `plan` of `.guppi/guppi/ship.py` take them, which I read whole — write `main` only as the name taken when no name is set (`estimate-morph-sets-up-the-project-at-the-first-hi`, `estimate-spec-box-refuses-a-stale-spec`) or in a `## Result` (`estimate-git-context-gitstate-exits-zero`). The others do not ship, since their target has no `core` or they are not `passed`. The same pattern with `"main"` over `vault/wiki/rules/` printed `rule-clean-branch`, `rule-default-mode`, `rule-git-context`, `rule-github-repository`, `rule-guppi-config`, `rule-lessons-schema`, `rule-morph`, `rule-skill-hi`, `rule-skill-merge-main`, `rule-skill-pr-review`, `rule-skill-setup` and `rule-skill-sprint-close`. Of those with `core: true`, `rule-default-mode`, `rule-skill-hi` and `rule-guppi-config` get a pair, as the person chose. `rule-lessons-schema` gets one in its example lesson, which the new test would refuse. `rule-git-context` and `rule-skill-sprint-close` write `main` only in History, and `rule-morph` and `rule-skill-setup` only as the name taken when none is set. Over `vault/wiki/entities/` it printed `entity-guppi-repository` and `entity-sprint-plugin`, neither with `core: true`. Over `.guppi/guppi/` it printed `box.py`, `config.py` and `ledger.py`, where `main` is the name taken when none is set or the main agent. `plan` takes each page of every category of `CATEGORIES` of `.guppi/guppi/pages.py` that `is_core` accepts, lessons, insights and Decision pages included. A Grep of `vault/wiki/lessons/` and `vault/wiki/insights/` for `^core:` printed 0. `.guppi/guppi/generate.py`, which writes the Decision pages, holds no word `core`, and `vault/wiki/decisions/schema.yaml` names no field `core`, so no Decision page that the script writes carries it, and the test reads none. The Grep of `.guppi/guppi/` above is also the one behind the claim that the test adds no second copy of a judgment: no function of `.guppi/guppi/` judges whether a text names a branch; `branch_of` of `config.py` judges a value. Choices of form: one sub-case per Estimate, since each has a promise of its own. The Criteria of `estimate-skill-sprint-open-merges-the-closed-sprint-branch`, `estimate-skill-sprint-close-leads-the-closing-session` and `estimate-git-context-offers-git-init` write `<main>` for the main branch in their commands. The rule of case 1071.1 binds an Estimate that gets a new Criterion: one whose target is no sprint page reads no transcript. So `estimate-git-context-offers-git-init` keeps the lines that its text sets and gets a method that reads that text. Its lines on what Claude Code does with the person's command and on the next `/hi` go to the one-off `estimate-sprint-plugin-git-init-step-read-from-the-earlier-trial`. That one reads `~/.claude/projects/C--tmp-guppi-1055-p1-code/e3d24d1f-917e-441b-b0ff-4f7de6f018ec.jsonl`, which still stands: its lines 11, 50 and 64 hold the step that tells the person to type `! git init -b main`, the reply and the person's `git init -b main`. That trial predates the key: the last reading of `estimate-git-context-offers-git-init` is dated 2026-11-25, and `estimate-guppi-config-fills-the-main-branch` was created on 2026-11-26. `DEFAULT_BRANCH` of `config.py` is `main`. The guard test goes into `.guppi/tests/test_ship.py`, since `guppi ship` does not write that file and the test imports `ship`, which the clean version does not hold. Its Estimate stands on `rule-clean-branch`, which lists that file in `implementation_ref`. The test reads the live vault, and the pages change only at the librarian's run. So, as case 868 sets it, it passes by each page this Case rewords until that page's `## History` holds the line of this change, and a Case of a later session removes that list. `estimate-clean-branch-ships-neutral-texts` speaks of texts that hold only in the repository of GUPPI. Its Criterion stands, since this Case makes no sentence of it false, and the new test checks one kind of such text by a pattern. `estimate-clean-branch-writes-the-session-files` names the reading of `estimate-git-context-offers-git-init` in its `method`, only where that reading runs at the same commit. It stands, since its target has no `core` and that reading now runs on the text. This Case gives `estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main` no `update`, so it stands `failed` after the librarian's run of this session, as its reading line sets it. A new trial on `master`, from a copy written after the librarian's run of this session, reads it again: that trial is the outside check of this Case. A rule page whose Estimate goes `pending` here was `built` before, so it does not block the clean build, as `rule-clean-branch` sets it for `is_draft_core`. Case 1096 sets the whole `estimates` of `entity-sprint-plugin`. The `create` of 1098.7 adds its slug to that list, as `generate.py` does for a new Estimate (its lines 919 to 929, read), and it adds no slug that stands there already. The `set` of Case 1096 leaves that slug out, since no page of it stands yet, so the slug stays on the list only where the `set` applies before the `create`. That order holds by the ledger. `.guppi/guppi/materialize.py` writes one entry per record line of the ledger, in ledger order (its docstring, line 11), and `apply` of `.guppi/guppi/generate.py` runs the entries in that order (its loop at line 1613, read). In `vault/raw/2026-11-28/1722/ledger.md`, the `update` of `entity-sprint-plugin` of Case 1096 stands at line 4 and the `create` of 1098.7 at line 22. So the `set` runs first and the `create` then adds the slug. Were the order ever reversed, lint would report an Estimate that its target does not list, as Case 1097.2 states it. Case 1097 changes none of these pages. After its last build ended, I read the file of Case 1099, `vault/raw/2026-11-28/1722/cases/case-1099.md`, whole, and the file of Case 1096, `vault/raw/2026-11-28/1722/cases/case-1096.md`, whole. Case 1096 changes none of the pages this Case changes but `entity-sprint-plugin`, on whose `estimates` it asks the order that the sentences above show to hold. The new sentences of Case 1099 on `allowed-tools` state what was seen in the Claude Code CLI 2.1.332, and none of them names a branch. It adds an `allowed-tools` line to the frontmatter in the Renders of `rule-retro` and `rule-work-mode`, adds a sentence to each, and creates `estimate-retro-skill-approves-its-commands` and `estimate-work-mode-skill-approves-its-commands`. It names `estimate-work-mode-runs-the-spec-on-a-branch-from-a-baseline` and leaves its Criterion as it stands, since its line on Tests and Lint is what 1099.2 makes hold in auto mode. 1098.3 keeps that line and the line on `guppi render --check` word for word, and the reading of 1098.3 at Retro finds the file equal to the live Render, which 1099.2 changes only at the librarian's run. It names `estimate-git-context-offers-git-init` only for the `allowed-tools` of `/hi`, which neither Case changes, and the line of 1098.6 that `allowed-tools` of `/hi` names no `git init` stays true. No new text of Case 1099 writes `main` as a fixed branch name, so the test of 1098.8 finds nothing in it. The two Cases do not clash. The check also listed the texts that name the pages and files this Case changes. `rule-where-to-stop`, `rule-work-mode`, `rule-skill-sprint-close`, `rule-git-context`, `rule-skill-sprint-open` and `rule-guppi-config` name the six Estimates only in their `estimates`, and they stand. `estimate-sprint-plugin-close-steps-run-from-the-line` names `estimate-skill-sprint-close-leads-the-closing-session` as the holder of the steps of the skill, which stays true. `.guppi/tests/test_config.py` and `.guppi/tests/test_render.py` name `estimate-guppi-config-fills-the-main-branch` in a comment. Their tests whose names hold `main_branch` (read by a Grep of each file) write their own `guppi.toml` and pages under a temporary folder, and none reads the value `main` of the live `guppi.toml`, so the Criterion line that this Case drops leaves them true. `rule-skill-merge-main` names `rule-default-mode` for the rule that nothing is written before a Case, which this Case keeps. The other listed texts speak of other things. Each new text in a page with `core: true` keeps its pointer in a bracket at the end of its sentence. The session's ledger holds no `error` lesson. The lesson `lesson-setup-main-branch-taken-from-the-current-branch` stands in the ledger of the test project, not of this session, so this Case marks it with nothing.

> **problem:**
> GUPPI's shipped texts name its own main branch, `main`, as a fixed word, so a project whose setup sets another name finds six passed checks false and cannot keep that name.

> **recommend:**
> - **How the shipped texts stop breaking under another name**
>   - Recommended: (a) reword the six checks once, in GUPPI, by the key `main_branch`.
>   - Answer: agreed, (a).
> - **Which other shipped texts are reworded**
>   - Recommended: (a) the three sentences too, of `rule-default-mode`, `rule-skill-hi` and `rule-guppi-config`; `rule-skill-setup` stays.
>   - Answer: agreed, (a).
> - **How the check of the step outside a git repository is read again**
>   - Recommended: (a) the lasting check reads the texts at this Retro, and a new one-time check of the sprint page reads the saved log of the earlier trial.
>   - Answer: agreed, (a).
> - **A guard against a new fixed `main`**
>   - Recommended: (b) a test over the shipped pages, with a new Estimate, and the example lesson of `rule-lessons-schema` reworded.
>   - Answer: agreed, (b).

### Case 1098.1 — The check of the setting names no fixed branch

> **given:**
> `estimate-guppi-config-fills-the-main-branch`: its Criterion is replaced whole and its `method` set anew.
> **＋** `rule-guppi-config`: the page of the key `main_branch`, rendered into `guppi.toml`.
> **＋** `.guppi/guppi/config.py`: `main_branch` and the one judgment of the value.
> **＋** `guppi render`: the command that writes the governed files.

> **when:**
> `guppi render` builds the governed files from the `## Render` of the render pages, or a script of `.guppi/guppi/` asks `main_branch` of `.guppi/guppi/config.py` for the name of the main branch of the project.

> **then:**
> Each `{{main_branch}}` in the `## Render` of a render page becomes, in the file it governs, the value of the key `main_branch` that the `## Render` of `rule-guppi-config` sets, as it stands.
> **＋** The page keeps the placeholder, so the next render after a changed name writes the new name.
> **＋** `main_branch` of `.guppi/guppi/config.py` gives the value of the key `main_branch` of `guppi.toml` at the root of the project, and `main` where the file is missing, does not parse or holds no such key.
> **＋** The render and `main_branch` judge the value by one function of `.guppi/guppi/config.py`: a value that is not a string, is empty or holds a space is an error that names its source and the key.
> **＋** A `{{main_branch}}` while the `## Render` of `rule-guppi-config` holds no key `main_branch`, or a value that function refuses, stops the run: nothing is written, the page and the key go to stderr, `guppi render` exits 1, and `guppi render --sync` exits 0 with the same line.
> **＋** After the render, `guppi.toml` holds the value of the key `main_branch` that the `## Render` of `rule-guppi-config` sets.
> **－** A run in which no `## Render` holds a placeholder reads no `rule-guppi-config` and needs none.
> **－** The render reads the name from the `## Render` of `rule-guppi-config`, never from `guppi.toml`, which is its own output.

```then
update:
- slug: estimate-guppi-config-fills-the-main-branch
  set:
    status: pending
    method: 'uv run --project .guppi pytest .guppi/tests/test_config.py -k main_branch and uv run --project .guppi pytest .guppi/tests/test_render.py -k main_branch; by hand: guppi.toml read for the value of main_branch that the Render of rule-guppi-config sets, and the output of uv run --project .guppi guppi render --check, recorded in the estimate line'
  change: the Criterion replaced whole — it names the main branch by its setting, not as main
```

```tasks
- [ ] update `estimate-guppi-config-fills-the-main-branch`
- [ ] read `estimate-guppi-config-fills-the-main-branch`
```

### Case 1098.2 — The check of the stops names no fixed branch

> **given:**
> `estimate-where-to-stop-stops-only-on-its-conditions`: its Criterion is replaced whole.
> **＋** `rule-where-to-stop`: the conditions of a stop, rendered into `vault/wiki/where-to-stop.md`.
> **＋** `.claude/skills/work/SKILL.md` and `.claude/skills/box/SKILL.md`: the skills that load that text.
> **＋** `guppi.toml`: the key `main_branch`, the name of the main branch.
> **＋** `raw/<date>/<hi HHMM>/spec.md`, `raw/<date>/<hi HHMM>/work.md` and `raw/<date>/<hi HHMM>/handoff.md`: the Spec, the baseline and the handoff of a session.
> **＋** `.claude/skills/sprint-open/SKILL.md`: the skill that sets the merge and branch tasks of the opening Case.
> **＋** `/retro`: the review step after Work Mode.
> **＋** `vault/wiki/case-schema.md`: the form of a Case and of a task line that opens with `stop:`.

> **when:**
> The agent calls `/work` on `PreToolUse Skill` after the person picked it at the fork of `ExitPlanMode`, or the person types `/work` on `UserPromptSubmit`, and the run goes from the tasks of `raw/<date>/<hi HHMM>/spec.md` to the librarian's report.
> **＋** Or the agent calls `/box` on `PreToolUse Skill`, and the run goes from its first step to the librarian's report.

> **then:**
> The context of `/work` holds the text of `vault/wiki/where-to-stop.md`, rendered from `rule-where-to-stop`.
> **＋** The context of `/box`, from `.claude/skills/box/SKILL.md`, holds the same text.
> **＋** The agent ends a reply with a question to the person on a fork that changes a contract, on a hook refusal whose text gives no step it can follow or says that it is a stop, and before an action that git in the repository cannot undo.
> **＋** A fork that changes a contract is a choice that no ratified Case makes, or a ratified Case that turns out wrong: by a text the agent finds wrong or too narrow, or by a finding of `uv run --project .guppi guppi prespec --check` on the plan after a Case ratified in Work Mode.
> **＋** Before a task of `raw/<date>/<hi HHMM>/spec.md` whose text opens with `stop:`, the agent stops and asks; the task runs after the person's word.
> **＋** On the main branch, the name that the key `main_branch` of `guppi.toml` sets, the agent stops and says so: Work Mode does not start there.
> **＋** A Spec that holds the opening Case of a sprint whose first task line runs `git switch -c <id>` is no stop on the main branch: the agent runs that line first and goes on on the branch `<id>`.
> **＋** In a run of `/box`, the agent stops and asks when `uv run --project .guppi guppi box --check` prints a line, or when a `git merge --ff-only` of `/box` refuses.
> **＋** In the merge and branch tasks that the opening Case of a sprint holds by `.claude/skills/sprint-open/SKILL.md`, the agent stops, shows what stopped it and asks when a `git` or `gh` command refuses.
> **＋** When the full `uv run --project .guppi guppi test` run of `/work` after its last task finds a failing test that `## Baseline` of `raw/<date>/<hi HHMM>/work.md` does not hold, and its fix needs a choice that no ratified Case makes, the agent ends a reply with a question to the person that names the test and its failure.
> **＋** When the auto mode classifier of Claude Code refuses a tool call that the run needs, the agent ends a reply with a question to the person that gives the shell command doing what the refused call would do, for the person to type after `!` in the prompt.
> **＋** A reply that stops from the call of `/retro` until `raw/<date>/<hi HHMM>/handoff.md` stands opens with `STOP:`.
> **＋** After the person's answer the run goes on from where it stopped.
> **＋** After the person has run the command that a refusal of the auto mode classifier gave, the run goes on from where it stopped.
> **＋** `vault/wiki/case-schema.md` names a task line that opens with `stop:` as a task that waits for the person's word.
> **－** No other point stops the run, but a stop that a skill the project holds sets in the tasks of its own Case: any other red test, at `/retro` too, a reading that only the person can take, an observation or a doubt ends as a lesson or a line of `raw/<date>/<hi HHMM>/handoff.md`.

```then
update:
- slug: estimate-where-to-stop-stops-only-on-its-conditions
  set:
    status: pending
  change: the Criterion replaced whole — it names the main branch by its setting, not as main
```

```tasks
- [ ] update `estimate-where-to-stop-stops-only-on-its-conditions`
- [ ] read `estimate-where-to-stop-stops-only-on-its-conditions`
```

### Case 1098.3 — The check of Work Mode names no fixed branch

> **given:**
> `estimate-work-mode-runs-the-spec-on-a-branch-from-a-baseline`: its Criterion is replaced whole.
> **＋** `rule-work-mode`: the skill `/work`, rendered into `.claude/skills/work/SKILL.md`.
> **＋** `rule-spec-box`: the run of `/box`, which calls `/work` with a conserved Spec.
> **＋** `vault/wiki/where-to-stop.md`: the conditions of a stop.
> **＋** `guppi.toml`: the key `main_branch`, the name of the main branch.
> **＋** `raw/<date>/<hi HHMM>/spec.md`, `raw/<date>/<hi HHMM>/work.md` and `raw/<date>/<hi HHMM>/handoff.md`: the Spec, the baseline and the handoff of a session.
> **＋** `vault/raw/<date>/<HHMM>/`: the folder of a conserved Spec.
> **＋** `rule-prespec-onward`: the hook that sends the reply on after a ratification.
> **＋** `/retro`: the review step after Work Mode.

> **when:**
> The agent calls `/work` on `PreToolUse Skill` after the person picked it at the fork of `ExitPlanMode`, or the person types `/work` on `UserPromptSubmit`, after `uv run --project .guppi guppi render` wrote `.claude/skills/work/SKILL.md` from `rule-work-mode`.
> **＋** Or `/box` calls `/work` with the folder `vault/raw/<date>/<HHMM>/` of a conserved Spec.
> **＋** Or, while the run of `/work` goes on, the person ratifies a Case built in Work Mode.

> **then:**
> `uv run --project .guppi guppi render --check` exits 0: `.claude/skills/work/SKILL.md` equals the Render of `rule-work-mode`.
> **＋** The skill loads while `uv run --project .guppi guppi check` or `uv run --project .guppi guppi test` finds something: its lines Tests and Lint run both commands with `--exit-zero`, and each line comes back with the output of its command and a last line that names the exit code of its run.
> **＋** On the main branch, the name that the key `main_branch` of `guppi.toml` sets, when `raw/<date>/<hi HHMM>/spec.md` holds the opening Case of a sprint, Case `<id>-1`, whose first task line runs `git switch -c <id>`, the agent runs that line before any other task and before it writes `work.md`, ticks its box, and runs the rest of the Spec on the branch `<id>`.
> **＋** On the main branch with any other Spec, the skill stops and says so, and nothing is written or changed.
> **＋** On another branch, before the first change, the agent writes `raw/<date>/<hi HHMM>/work.md`: under `## Baseline` the exit code of `uv run --project .guppi guppi test` and of `uv run --project .guppi guppi check`, as the last line of Tests and of Lint names it, with each failing test and each lint finding line as printed, and an empty `## Expected red`.
> **＋** When `work.md` already stands, its `## Baseline` stays as it is.
> **＋** The agent runs the tasks of `raw/<date>/<hi HHMM>/spec.md` in the order the Spec holds them, and ticks each box of code, a test, a migration or a `by hand` check in the reply that finishes the task; a task line that opens with a code span holding `guppi sprint-close` it neither runs nor ticks, since the librarian runs it.
> **＋** The reply that acknowledges a Case ratified in Work Mode ends the turn, since the hook of `rule-prespec-onward` sends nothing on once `raw/<date>/<hi HHMM>/spec.md` stands; at the person's next message the run goes on from where it stopped.
> **＋** After the reply that acknowledges a Case ratified in Work Mode, and before the first task of that Case, the agent runs `uv run --project .guppi guppi prespec --check` on the plan file of the session, with the session id of its `hi:` line.
> **＋** When that check prints a line that does not open with `note:`, the agent stops as the first condition of `vault/wiki/where-to-stop.md` sets it and sends the finding to the `case-guppi` of that Case; the run goes on after the person ratifies the fixed Case and the check prints no such line.
> **＋** A task of that Case whose work already stands, done under the sub-case the Case replaces, is ticked in `raw/<date>/<hi HHMM>/spec.md` and not run again.
> **＋** A task that changes `uv run --project .guppi guppi check`, one of its steps or a hook of the working tree that reads a page or a governed file the same Spec updates adds one line under `## Expected red` in the same reply: the check, and the page or file it waits for.
> **＋** When the last task of `raw/<date>/<hi HHMM>/spec.md` is done, before the Work readings, the agent runs `uv run --project .guppi guppi test` in full and holds each failing test against `## Baseline` of `raw/<date>/<hi HHMM>/work.md`.
> **＋** A failing test that `## Baseline` holds goes on, and a new one whose fix finishes ratified work is fixed.
> **＋** With a folder from `/box`, `work.md` holds a third section, `## Conserved Spec`, naming the folder; the tasks run and ticked are those of that folder's `spec.md`; and the agent deletes that folder's `carry.md` when the last task is done, before the Work readings.
> **－** The skill writes no page of `vault/wiki/`, and it ticks no line of a page, a render, the sprint, the glossary or a reading.
> **－** A new failing test whose fix needs a choice that no ratified Case makes is not fixed in that step: it is a stop of `vault/wiki/where-to-stop.md`.
> **－** Any other new failing test goes on to `/retro`, which fixes it or reverts it into a patch.
> **－** In a `/work` that `/box` calls no Case is ratified, so the check of the plan does not run there: a fork stops the run, as `rule-spec-box` sets it, and the choice goes to `raw/<date>/<hi HHMM>/handoff.md` as a line.

```then
update:
- slug: estimate-work-mode-runs-the-spec-on-a-branch-from-a-baseline
  set:
    status: pending
  change: the Criterion replaced whole — it names the main branch by its setting, not as main
```

```tasks
- [ ] update `estimate-work-mode-runs-the-spec-on-a-branch-from-a-baseline`
- [ ] read `estimate-work-mode-runs-the-spec-on-a-branch-from-a-baseline`
```

### Case 1098.4 — The check of the opening Case names no fixed branch

> **given:**
> `estimate-skill-sprint-open-merges-the-closed-sprint-branch`: its Criterion is replaced whole.
> **＋** `rule-skill-sprint-open`: the skill `/sprint-open`, rendered into `.claude/skills/sprint-open/SKILL.md`.
> **＋** `.claude/skills/hi/SKILL.md`: the skill `/hi`, whose line `Branch:` names the current branch.
> **＋** `vault/wiki/where-to-stop.md`: the conditions of a stop.
> **＋** `guppi.toml`: the key `main_branch`, the name of the main branch.
> **＋** `raw/<date>/<hi HHMM>/spec.md`: the Spec of the session.
> **＋** `entity-sprint-<id>`: the sprint page that the opening Case writes, with its close line of `/sprint-close`.
> **＋** `/merge-main` of `.claude/skills/merge-main/SKILL.md` and `/pr-review` of `.claude/skills/pr-review/SKILL.md`: skills that a project may hold.
> **＋** `git merge --ff-only origin/<main>`: the command that brings the local main branch up to GitHub.

> **when:**
> The main agent starts `/sprint-open` of `.claude/skills/sprint-open/SKILL.md`, rendered from `rule-skill-sprint-open`, and dispatches `case-guppi` for the opening Case of the next sprint; Work Mode then runs the tasks of `raw/<date>/<hi HHMM>/spec.md`.

> **then:**
> The prompt of the call names the branch that `/hi` printed under `Branch:` from `.claude/skills/hi/SKILL.md`, and whether the person is the owner of the repository: the login that `gh api user --jq .login` prints is the one that `gh repo view --json owner --jq .owner.login` prints.
> **＋** In these lines `<main>` is the main branch, the name that the key `main_branch` of `guppi.toml` sets.
> **＋** The opening Case writes the line ``- the close of `<id>` — `/sprint-close`, a session of its own`` as the last item of the last milestone of `entity-sprint-<id>`.
> **＋** Where `.claude/skills/merge-main/SKILL.md` stands in the project, the opening Case writes just before that close line the line ``- the merge of `<main>` into `<id>` — `/merge-main`, a session of its own``.
> **＋** When that branch is not `<main>` and the person is the owner, the opening Case holds as its first tasks, in this order, one task that opens with `stop:` and runs `git push -u origin <branch>`, `gh pr create --base <main> --fill`, `gh pr checks <branch> --watch` and `gh pr merge <branch> --merge`; then `git fetch origin`, `git switch <main>`, `git merge --ff-only origin/<main>`, `git switch -c <id>` and `git branch -d <branch>`, `<id>` the id of the new sprint.
> **＋** When that branch is not `<main>` and the person is not the owner, the opening Case holds as its first tasks one task that opens with `stop:` and runs `git push -u origin <branch>` and, when `gh pr view <branch>` shows no open pull request, `gh pr create --base <main> --fill`; then `git switch -c <id>` and `git branch -d <branch>`, so that the branch `<id>` starts from the closed branch and keeps its work until the owner merges it, by `/pr-review` where the project holds `.claude/skills/pr-review/SKILL.md`.
> **＋** When that branch is `<main>`, the opening Case holds as its first task line one line that runs `git switch -c <id>`, which opens with no `stop:`.
> **＋** Work Mode runs these tasks before any other task of the Spec, stops before the task that opens with `stop:`, on the fourth condition of `vault/wiki/where-to-stop.md`, runs it after the person's word, and runs the rest of the Spec on the branch `<id>`.
> **－** Where `.claude/skills/merge-main/SKILL.md` does not stand, the opening Case writes no line that names `/merge-main`.
> **－** The owner's pull request is merged only after its checks pass, with a merge commit and never with `--admin`, and no Case reviews it: each of its changes was ratified in its own session.
> **－** The opening Case does not merge `<main>` into the closed branch.
> **－** When a `git` or `gh` command of these tasks refuses, among them `gh pr checks --watch` on a red check and `gh pr merge` on a pull request that cannot be merged, the agent stops on the sixth condition of `vault/wiki/where-to-stop.md`, shows what stopped it, and goes on from where it stopped after the person's answer.
> **－** When that branch is `<main>`, the opening Case holds no merge or deletion task.
> **－** The opening Case puts no question on the merge or the branch to the person.

```then
update:
- slug: estimate-skill-sprint-open-merges-the-closed-sprint-branch
  set:
    status: pending
  change: the Criterion replaced whole — it names the main branch by its setting, not as main
```

```tasks
- [ ] update `estimate-skill-sprint-open-merges-the-closed-sprint-branch`
- [ ] read `estimate-skill-sprint-open-merges-the-closed-sprint-branch`
```

### Case 1098.5 — The check of the closing session names no fixed branch

> **given:**
> `estimate-skill-sprint-close-leads-the-closing-session`: its Criterion is replaced whole.
> **＋** `rule-skill-sprint-close`: the skill `/sprint-close`, rendered into `.claude/skills/sprint-close/SKILL.md`.
> **＋** `vault/wiki/orchestration.md`: the steps of the main agent, which name the two sprint skills.
> **＋** `.claude/skills/sprint-open/SKILL.md`: the skill that holds the merge of the closed sprint.
> **＋** `guppi.toml`: the key `main_branch`, the name of the main branch.
> **＋** `gh api repos/{owner}/{repo}/commits/<main> --jq .sha`: the command that reads the commit of the main branch on GitHub.
> **＋** `.claude/agents/librarian-guppi.md`: the librarian, who runs the close line.

> **when:**
> The person takes up on the Frontier the line of the sprint that names `/sprint-close`, and the main agent starts the skill `/sprint-close` of `.claude/skills/sprint-close/SKILL.md`, rendered from `rule-skill-sprint-close`, on `PreToolUse Skill`, or the person types `/sprint-close` on `UserPromptSubmit`.

> **then:**
> Writing nothing into `.git`, the main agent first runs `gh api repos/{owner}/{repo}/commits/<main> --jq .sha`, `<main>` the main branch, the name that the key `main_branch` of `guppi.toml` sets, which prints `<hash>`, and `git merge-base --is-ancestor <hash> HEAD`. When the second exits other than 0, it closes the close line `[-] … · sprint · defer`, tells the person to bring the branch up to `<main>` first, in a session of its own, and the skill stops. When `gh api` fails, it shows the output and the skill stops the same way.
> **＋** When the session's ledger holds a decision line other than a `defer`, the main agent closes the close line `[-] … · sprint · defer`, tells the person that the close needs a session of its own, and the skill stops.
> **＋** Otherwise the main agent closes each other open line under `## Cases` of `frontier.md` by the closer of its source put off, the person's pick of the close line standing as the words that ratify each short-form defer, leaves the lines under `## Work` and `## Ask` open, and shows the Frontier.
> **＋** It sorts the Estimates that stand `pending` or `failed` into groups by the kind of moment their `method` names and dispatches `case-guppi` for the closing Case with the groups in the prompt, and the closing Case names the groups in its `context`, holds one `by hand` task per moment that Work Mode sets up and one `read` line per Estimate, and holds the task line `uv run --project .guppi guppi sprint-close --sprint <id> --apply` with the person's choice for each Estimate still unread.
> **＋** Work Mode takes each reading whose moment came and neither runs nor ticks the close line; the librarian runs it, as `.claude/agents/librarian-guppi.md` sets it.
> **＋** `vault/wiki/orchestration.md` holds no paragraph on the closing session, names the two skills in one sentence, and counts the start of `/sprint-close` among the moments of a short-form defer.
> **－** Besides the closing Case, the session ratifies only the Cases that prepare its readings.
> **－** The closing Case holds no task line for the merge of the sprint's branch into `<main>`: the opening Case of the next sprint holds the merge, as `.claude/skills/sprint-open/SKILL.md` sets it.

```then
update:
- slug: estimate-skill-sprint-close-leads-the-closing-session
  set:
    status: pending
  change: the Criterion replaced whole — it names the main branch by its setting, not as main
```

```tasks
- [ ] update `estimate-skill-sprint-close-leads-the-closing-session`
- [ ] read `estimate-skill-sprint-close-leads-the-closing-session`
```

### Case 1098.6 — The check of the step outside a git repository reads its text

> **given:**
> `estimate-git-context-offers-git-init`: its Criterion is replaced whole, and its `purpose` and `method` set anew.
> **＋** `rule-git-context`: the step of `/hi` outside a git repository, rendered into `.claude/skills/hi/SKILL.md`.
> **＋** `rule-default-mode`: nothing is written before a ratified Case.
> **＋** `uv run --project .guppi guppi gitstate`: the command of the line `Branch:`.
> **＋** `guppi.toml`: the key `main_branch`, the name of the main branch.
> **＋** `/sprint-open` and `raw/<date>/<hi HHMM>/frontier.md`: the opening of a sprint and the Frontier, which the step does not start.

> **when:**
> The person types `/hi` of `.claude/skills/hi/SKILL.md` in a project folder in Plan Mode, and its `Branch:` line, which runs `uv run --project .guppi guppi gitstate` of `rule-git-context`, reads `none: this folder is no git repository`.

> **then:**
> Before `/sprint-open` and before the Frontier, the agent says that GUPPI works only in a git repository, tells the person to type `! git init -b <main>`, `<main>` the main branch, the name that the key `main_branch` of `guppi.toml` sets, which names the first branch `<main>`, and then `/hi` again, and ends the reply.
> **－** That `/hi` asks the person no question, starts no `/sprint-open` and writes no `raw/<date>/<hi HHMM>/frontier.md`.
> **－** The agent runs no `git init` and writes nothing, as `rule-default-mode` sets it, and `allowed-tools` of `.claude/skills/hi/SKILL.md` does not name `git init`.

```then
update:
- slug: estimate-git-context-offers-git-init
  set:
    status: pending
    purpose: Whether /hi in a folder that is no git repository tells the person to type ! git init -b and the name of the main branch that guppi.toml sets, then /hi again, asks no question, runs no write of its own, opens no sprint and writes no Frontier
    method: 'by hand, at the Retro of the session that sets this method: the Render of rule-git-context, the file .claude/skills/hi/SKILL.md rendered from it with its allowed-tools, and the key main_branch of guppi.toml read against the Criterion, recorded in the estimate line'
  change: the Criterion replaced whole — it names the main branch by its setting, not as main, and its method reads the text of the step
```

```tasks
- [ ] update `estimate-git-context-offers-git-init`
- [ ] read `estimate-git-context-offers-git-init`
```

### Case 1098.7 — The earlier trial shows the step outside a git repository

> **given:**
> `estimate-sprint-plugin-git-init-step-read-from-the-earlier-trial`: the new one-off check of the sprint page.
> **＋** `entity-sprint-plugin`: the sprint page, the target of the check.
> **＋** `~/.claude/projects/C--tmp-guppi-1055-p1-code/e3d24d1f-917e-441b-b0ff-4f7de6f018ec.jsonl`: the saved transcript of the earlier trial install.
> **＋** `rule-git-context`: the step of `/hi` outside a git repository.
> **＋** `rule-skill-hi`: what `/hi` does on a branch.
> **＋** `/sprint-open`: the opening of a sprint, which the step does not start.

> **when:**
> Someone reads the saved transcript `~/.claude/projects/C--tmp-guppi-1055-p1-code/e3d24d1f-917e-441b-b0ff-4f7de6f018ec.jsonl` of a trial install of the plugin `guppi` into a folder that was no git repository, where the name of the main branch is `main`, the name taken when no name is set.

> **then:**
> In that transcript, the first `/hi` prints `Branch: none: this folder is no git repository`, and its reply tells the person to type `! git init -b main` and then `/hi` again, asks no question and starts no `/sprint-open`.
> **＋** The person's `! git init -b main` runs in Plan Mode as the person's own shell command and makes the repository.
> **＋** The next `/hi` prints `main` under `Branch:` and goes on as `rule-skill-hi` sets it.
> **－** The agent runs no `git init` itself.

```then
create:
- slug: estimate-sprint-plugin-git-init-step-read-from-the-earlier-trial
  ref: entity-sprint-plugin
  kind: QA
  once: true
  purpose: Whether the saved transcript of the earlier trial install into a folder that was no git repository shows /hi telling the person to type ! git init -b main, the person's command making the repository in Plan Mode, and the next /hi printing main and going on
  method: 'by hand, at the Retro of the session that sets this method: the transcript ~/.claude/projects/C--tmp-guppi-1055-p1-code/e3d24d1f-917e-441b-b0ff-4f7de6f018ec.jsonl read against the Criterion by a Grep with lines of context, recorded in the estimate line'
  tags:
  - sprint
  - git
  - plugin
```

```tasks
- [ ] create `estimate-sprint-plugin-git-init-step-read-from-the-earlier-trial`
- [ ] `uv run --project .guppi guppi sprint`
- [ ] read `estimate-sprint-plugin-git-init-step-read-from-the-earlier-trial`
```

### Case 1098.8 — A test finds a fixed main branch in the shipped pages

> **given:**
> `estimate-clean-branch-pages-name-no-fixed-main-branch`: the new check of the guard.
> **＋** `rule-clean-branch`: the rule of the clean version, whose Purpose states the guard.
> **＋** `.guppi/guppi/ship.py`: `plan`, the pages that the clean version takes.
> **＋** `.guppi/tests/test_ship.py`: the tests of `guppi ship`, where the guard test stands.
> **＋** `rule-default-mode`, `rule-skill-hi` and `rule-guppi-config`: shipped pages whose sentence on the main branch is reworded.
> **＋** `rule-lessons-schema`: the schema of a lesson, whose example lesson is reworded, rendered into `vault/wiki/lessons/schema.yaml`.
> **＋** `uv run --project .guppi guppi test`: the full test run.
> **＋** `origin/main` and `commits/main`: forms of a fixed branch name that the test refuses.

> **when:**
> `uv run --project .guppi guppi test` runs the tests of `.guppi/tests/test_ship.py` over the working tree of the repository of GUPPI.

> **then:**
> A test reads each page that `plan` of `.guppi/guppi/ship.py` takes into the clean version: the `purpose` and the `method` of each, and each section but `## Result` and `## History`.
> **＋** It fails, and names the page and the line, on each place that writes `main` as the name of a branch: `main` in a code span of its own, `-b main`, `--base main`, `origin/main`, `commits/main`, `switch main`, or `main` in double quotes.
> **＋** It passes `main` in a code span of its own followed by the word `where`, the name taken when no name is set, and the line `main_branch = "main"` of the `## Render` of `rule-guppi-config`.
> **＋** Until the librarian's run that applies the pages of this change, it passes by each page that this change rewords while the `## History` of that page holds no line with the words `the main branch by its setting`.
> **＋** After that run, `rule-default-mode`, `rule-skill-hi`, `rule-guppi-config`, `rule-lessons-schema` and the shipped Estimates name the main branch in words, by `<main>` or by the key `main_branch`, and the test finds no such place.
> **－** The files that `guppi render` writes from those pages are not read, since in the repository of GUPPI they write `main` from `{{main_branch}}`.

```then
create:
- slug: estimate-clean-branch-pages-name-no-fixed-main-branch
  ref: rule-clean-branch
  kind: QA
  purpose: Whether a test of guppi test fails on a page that the clean version takes and that writes main as the fixed name of a branch, but for the name taken when no name is set and the value of the key in the Render of rule-guppi-config, and finds none once the pages of this change are applied
  method: 'uv run --project .guppi pytest .guppi/tests/test_ship.py -k fixed_main; by hand, after the librarian''s run of the session that sets this method: the same command, recorded in the estimate line'
  tags:
  - plugin
  - git
  - ci
update:
- slug: rule-clean-branch
  replace:
  - old: until a Case moves it to pytest (case 822).
    new: 'until a Case moves it to pytest (case 822). A page that the clean version holds names the main branch of the project in words, by `{{main_branch}}` in a Render or by the key `main_branch` of `guppi.toml`, since the setup Case of a project may set another name than `main`: a test of `.guppi/tests/test_ship.py` that `uv run --project .guppi guppi test` runs reads each page that `plan` takes, its `purpose`, its `method` and each section but `## Result` and `## History`, and fails on `main` written as the name of a branch in a code span or a command, but for `main` followed by `where`, the name taken when no name is set, and the value of the key in the Render of `rule-guppi-config` (as set in case 1098.8).'
  change: a test finds main written as the fixed name of a branch in the shipped pages, which name the main branch by its setting
- slug: rule-default-mode
  replace:
  - old: the person types `! git init -b main`, which Claude Code runs
    new: the person types `! git init -b` and the name of the main branch that the key `main_branch` of `guppi.toml` sets, which Claude Code runs
  change: the git step names the main branch by its setting, not as main
- slug: rule-skill-hi
  replace:
  - old: and not `git init -b main`, which the person types as `! git init -b main` in a folder that is no git repository
    new: and no `git init`, which the person types after `!` in a folder that is no git repository, with the name of the main branch that the key `main_branch` of `guppi.toml` sets
  change: the git step names the main branch by its setting, not as main
- slug: rule-guppi-config
  replace:
  - old: this Render holds `main`, the clean version ships it, and the setup Case of a project writes the name of its own main branch (as set in case 1070.1).
    new: the clean version ships the name of the main branch of the repository of GUPPI, and the setup Case of a project writes here the name of its own main branch; every other text of a page names the main branch in words, by `{{main_branch}}` in a Render or by this key, so that it holds under any name (as set in cases 1070.1 and 1098.8).
  change: the Purpose names the main branch by its setting, not as main
- slug: rule-lessons-schema
  replace:
  - old: The first ratified decision of the session was written to `main` instead of the session
    new: The first ratified decision of the session was written to the main branch instead of the session
  change: the example lesson names the main branch by its setting, not as main
```

```tasks
- [ ] create `estimate-clean-branch-pages-name-no-fixed-main-branch`
- [ ] update `rule-clean-branch`
- [ ] update `rule-default-mode`
- [ ] update `rule-skill-hi`
- [ ] update `rule-guppi-config`
- [ ] update `rule-lessons-schema`
- [ ] `uv run --project .guppi guppi render`: `vault/wiki/lessons/schema.yaml`
- [x] `.guppi/tests/test_ship.py`: a test `test_the_shipped_pages_name_no_fixed_main_branch` that runs `ship.plan(REPO)` and, over the `purpose`, the `method` and each section but `## Result` and `## History` of each page it returns, asserts no place that writes `main` as the name of a branch — `main` in a code span of its own not followed by ` where`, `-b main`, `--base main`, `origin/main`, `commits/main`, `switch main`, or `"main"` outside the line `main_branch = "main"` of the `## Render` of `rule-guppi-config` — and names the page and the line of each; a list of the pages this Case rewords, the six Estimates of 1098.1 to 1098.6 and `rule-default-mode`, `rule-skill-hi`, `rule-guppi-config` and `rule-lessons-schema`, each passed by while its `## History` holds no line with `the main branch by its setting`, which a Case of a later session removes; a test `test_fixed_main_found_in_a_sample_page` over a sample tree under a temporary folder, where each form fails and the form followed by ` where` and the value line pass; both names hold `fixed_main`, and the module docstring names them with `estimate-clean-branch-pages-name-no-fixed-main-branch`.
- [ ] read `estimate-clean-branch-pages-name-no-fixed-main-branch`
```

## Case 1099 — Retro and Work approve the commands they run as they load

> **context:**
> `/retro` and `/work` each have lines that run a command when the skill loads. They are Tests, Style and Ledger in `/retro`, and Branch, Tests and Lint in `/work`. Claude Code puts the output of each command into the skill text before the agent reads it. In session 2026-11-28/1755 of the test project `C:\PROJECTS\guppi-master-test`, run in the Claude Code CLI (client 2.1.332), the transcript `2f750b78-68d2-40eb-b075-2b8e41c04686.jsonl` under `~/.claude/projects/C--PROJECTS-guppi-master-test/` shows the cause. Its `permissionMode` is `plan` up to line 882 and `auto` from line 911. The agent's call of `/work` (lines 932 and 937) loaded with an instruction to run its two `guppi` commands first. Its call of `/retro` (line 1020) loaded with an instruction to run its three commands first, and each line held a placeholder in place of output. The agent then ran the commands itself, and their `exit code:` lines stand at line 1033. `/handoff` (line 1120) got no such instruction: its only command is a read-only `git status --porcelain`. The skills page of the Claude Code docs, https://code.claude.com/docs/en/skills, in its part on the permission checks of injected commands, says that in auto mode a command that would otherwise need approval does not abort the load: the skill loads with an instruction to run the command first. It also says that outside auto mode such a command aborts the load, and that `allowed-tools` approves a command in advance. The page https://code.claude.com/docs/en/permission-modes says that in auto mode an action that matches an allow rule resolves at once, before the classifier, and that read-only actions are approved. No permission rule allows the `guppi` commands: the `permissions.allow` lists of `.claude/settings.json` in both projects name only Edit, Write and Read paths, and `~/.claude/settings.json` sets only `defaultMode`. `/hi` already approves its own three commands by `allowed-tools` (case 439, as `rule-skill-hi` records it), and the archived `lesson-hi-substitution-gets-no-verdict-from-the-server-side-classifier` states that a matching rule in the skill's `allowed-tools` needs no classifier. The docs have no single sentence that says `allowed-tools` holds in auto mode. It follows from the two sentences of the skills page, and the next reading of the one-off check in the CLI confirms it. The person chose to approve the commands in each skill's own frontmatter: the three commands of `/retro` (Case 1099.1) and the two `guppi` commands of `/work` (Case 1099.2), whose `git branch --show-current` is read-only and ran. The rule that governs both options is the Purpose of `rule-retro`: the tests and the style check load before the first turn of the skill. The chosen option keeps that sentence true, and each sub-case adds a sentence to the Purpose that says why `allowed-tools` stands. `rule-work-mode` also gets that sentence in the paragraph of its Render on `--exit-zero`. A choice of form: the change splits into two sub-cases, one per skill, since each one can fail on its own. Each sub-case is checked by a new lasting Estimate on its rule that reads the frontmatter of the rendered skill, or the Render in the Spec at Retro, as `estimate-retro-loads-on-a-red-command` reads the lines of the same skill. The load in the CLI is checked by the one-off `estimate-sprint-plugin-retro-loads-in-the-cli`. This session's reading has set it `failed`, and its Criterion stands, since output with an `exit code: <n>` line under Tests and Style is what this Case brings. A later session of the sprint, with the change installed in the test project, reads it again. No one-off check is created for `/work`: it takes the same frontmatter field, so that reading proves the same mechanism. The estimates of `rule-retro` were read by their `purpose` lines. `estimate-retro-loads-on-a-red-command` speaks of the lines Tests, Style and Ledger and their `--exit-zero` flag; its Criterion stands, since those lines run the same commands. `estimate-retro-loads` has no `purpose`; its Criterion speaks of readings and stands. The others speak of the handoff, the red checks, the Baseline and superseded Cases. For `rule-work-mode`, `estimate-work-mode-runs-the-spec-on-a-branch-from-a-baseline` promises in its Criterion that Tests and Lint come back with their output and an exit code line. This Case makes that line hold in auto mode, so the Criterion stands. I read the finished file of Case 1098 whole. Its Case 1098.3 replaces that Criterion so that it names the main branch by its setting. It keeps the line on Tests and Lint word for word, so the two Cases agree. Case 1098 changes no Render of `rule-work-mode` or `rule-retro`. Its Cases 1098.6 and 1098.8 change `estimate-git-context-offers-git-init` and `rule-skill-hi` only on the `git init` step. The `allowed-tools` of `/hi` still names its three commands, so what this Case says of `/hi` stays true. The test of Case 1098.8 refuses `main` written as a fixed branch name in the shipped pages, and no new text of this Case writes it. `estimate-work-mode-takes-the-work-readings` and `estimate-work-mode-runs-the-style-check-before-a-stop` speak of other steps. A Grep of the repository root with the glob `{vault/wiki,.claude,.guppi/guppi,.guppi/tests}/**` for `allowed-tools` printed `.claude/skills/hi/SKILL.md`, `estimate-git-context-offers-git-init.md`, `estimate-hi-no-read-calls.md`, `log.md` and `rule-skill-hi.md`. Each of these speaks of `/hi` alone, and stands. A Grep for the file names of the two pages, with the pattern `skills/retro|skills/work|rule-retro|rule-work-mode|retro/SKILL|work/SKILL` over `.guppi` outside `.venv`, printed `gate.py`, `onward.py`, `test_gate.py`, `test_glossary.py`, `test_onward.py` and `test_sprint.py`. Their hits name `rule-retro-commit` or `rule-retro-onward`, or a `rule-work-mode` of a made-up vault, so no test reads either live skill or page. A Grep for an existing key of a skill frontmatter, `disable-model-invocation`, over `{vault/wiki,.claude,.guppi/guppi}/**` printed seven files. They are the skills `hi` and `approve-spec`, the pages `rule-skill-hi`, `rule-skill-approve-spec`, `rule-plugin-install` and `rule-retro`, and `log.md`. Each holds that key in a frontmatter or in a History line, and none lists the keys a skill may hold. `lesson-vs-code-extension-hands-the-skill-preamble-to-the-agent` says that the CLI runs the commands. It also says that a reading of how a skill loads holds only for the client it was taken in. It records an earlier session and stands. By that lesson, and by `/pre-spec` (finding 4), the new sentences of the two pages state only what was seen in the Claude Code CLI 2.1.332 in auto mode and what the skills page of the docs says for the other modes. They do not state how every client of Claude Code loads a skill. `rule-work-mode` carries `deferred_by` `decision-case-1080`, the line of `vault/wiki/backlog.md` that puts off the rest of Work Mode. Its Purpose names that rest as subagents in Work Mode, the test of each Estimate written first, and the rest of the model. Case 1099.2 takes up none of it. It changes only the frontmatter of `/work` and the two sentences on why that frontmatter stands, so it carries no `{supersedes}` mark and the defer stands (`/pre-spec`, finding 5). A Grep of this session's `frontier.md` for `rule-work-mode` printed no line, so no open Frontier line of that item asks to be closed. Case 1096 changes `entity-sprint-plugin`, which this Case does not change. No `error` lesson stands in the session's ledger. The check of this file listed the pages and files that name `rule-retro`, `rule-work-mode`, `SKILL.md`, `/retro` or `/work`. Of these, three speak of what this Case changes, and they were read. `rule-permissions` keeps the allow list of `.claude/settings.json` to the session's own files and transcripts. It stands, since this Case approves the commands in the skills' own frontmatter, for the turn that loads each skill, and adds nothing to that list. `insight-harness-skill-refused-when-a-preamble-command-exits-non-zero` says that a command of a skill that exits non-zero stops the skill from loading. It stands, since `--exit-zero` stays on each line. `.claude/skills/work/SKILL.md` is the Render of `rule-work-mode` as written, and Case 1099.2 changes it at the render. The other listed files speak of other steps of `/hi`, `/handoff`, the librarian, `case-guppi`, `/pre-spec`, the glossary and the clean version, or name these pages only as a link, and they stand. The `then` lines of the two sub-cases share their wording on purpose. Each states the same form for a different skill and a different set of commands, so nothing is signed twice.

> **problem:**
> In auto mode, `/retro` and `/work` load without the output of their commands, because no rule approves those commands, and the agent has to run them itself.

> **recommend:**
> - **What changes so that /retro gets the output of its commands**
>   - Recommended: (a) the skill approves its own three commands by an `allowed-tools` line in the Render of `rule-retro`.
>   - Answer: agreed, (a).
> - **Whether /work takes the same change in this Case**
>   - Recommended: (a) yes, a second part of this Case: an `allowed-tools` line in the Render of `rule-work-mode` that names its two `guppi` commands.
>   - Answer: agreed, (a).

### Case 1099.1 — Retro approves its three commands

> **given:**
> `rule-retro`: the rule whose Render writes `/retro`, its frontmatter included.
> **＋** `.claude/skills/retro/SKILL.md`: the skill rendered from it.
> **＋** `estimate-retro-skill-approves-its-commands`: the new check of the `allowed-tools` line.
> **＋** `estimate-sprint-plugin-retro-loads-in-the-cli`: the one-off check of the load in the CLI, read again in a later session.

> **when:**
> Someone reads the frontmatter of `.claude/skills/retro/SKILL.md` after `uv run --project .guppi guppi render` writes it from the Render of `rule-retro`.

> **then:**
> The frontmatter holds an `allowed-tools` line that names `Bash(uv run --project .guppi guppi test --exit-zero)`, `Bash(uv run --project .guppi guppi style --exit-zero)` and `Bash(uv run --project .guppi guppi tail)`.
> **＋** Each command it names is written as the line Tests, Style or Ledger of the skill writes it.
> **－** The line names no other command.

```then
create:
- slug: estimate-retro-skill-approves-its-commands
  ref: rule-retro
  kind: QA
  purpose: Whether the allowed-tools line of /retro names its three commands as its lines Tests, Style and Ledger write them, and no other command
  method: 'by hand: the frontmatter of .claude/skills/retro/SKILL.md as rendered, or, at the Retro of the session that changes it, the new Render of rule-retro in the Spec, read against the Criterion, recorded in the estimate line'
  tags:
  - session
  - workflow
  - harness
update:
- slug: rule-retro
  replace:
  - old: so a red test does not stop the skill from loading (as set in case 1003.4).
    new: 'so a red test does not stop the skill from loading (as set in case 1003.4). The skill names these three commands in `allowed-tools`, since a `!` command that no permission rule allows did not run as the skill loaded: in the Claude Code CLI 2.1.332 in auto mode, the skill loaded with an instruction to run each such command in place of its output, and the skills page of the Claude Code docs says that outside auto mode such a command stops the skill from loading and that `allowed-tools` approves a command in advance (as set in case 1099.1).'
  - old: 'description: Review this session''s work — tests, style, readings, lessons — commit it and go on to /handoff, in the turn that /work runs, with no stop for the person.'
    new: |-
      description: Review this session's work — tests, style, readings, lessons — commit it and go on to /handoff, in the turn that /work runs, with no stop for the person.
      allowed-tools: Bash(uv run --project .guppi guppi test --exit-zero), Bash(uv run --project .guppi guppi style --exit-zero), Bash(uv run --project .guppi guppi tail)
  change: the frontmatter of /retro approves its three commands by allowed-tools, so that they run as the skill loads in auto mode
```

```tasks
- [ ] update `rule-retro`
- [ ] create `estimate-retro-skill-approves-its-commands`
- [ ] `uv run --project .guppi guppi render`: `.claude/skills/retro/SKILL.md`
- [ ] read `estimate-retro-skill-approves-its-commands`
```

### Case 1099.2 — Work approves its two guppi commands

> **given:**
> `rule-work-mode`: the rule whose Render writes `/work`, its frontmatter included.
> **＋** `.claude/skills/work/SKILL.md`: the skill rendered from it.
> **＋** `estimate-work-mode-skill-approves-its-commands`: the new check of the `allowed-tools` line.

> **when:**
> Someone reads the frontmatter of `.claude/skills/work/SKILL.md` after `uv run --project .guppi guppi render` writes it from the Render of `rule-work-mode`.

> **then:**
> The frontmatter holds an `allowed-tools` line that names `Bash(uv run --project .guppi guppi test --exit-zero)` and `Bash(uv run --project .guppi guppi check --exit-zero)`.
> **＋** Each command it names is written as the line Tests or Lint of the skill writes it.
> **－** The line names no other command, `git branch --show-current` of the line Branch included.

```then
create:
- slug: estimate-work-mode-skill-approves-its-commands
  ref: rule-work-mode
  kind: QA
  purpose: Whether the allowed-tools line of /work names its two guppi commands as its lines Tests and Lint write them, and no other command
  method: 'by hand: the frontmatter of .claude/skills/work/SKILL.md as rendered, or, at the Retro of the session that changes it, the new Render of rule-work-mode in the Spec, read against the Criterion, recorded in the estimate line'
  tags:
  - session
  - workflow
  - harness
update:
- slug: rule-work-mode
  replace:
  - old: '`uv run --project .guppi guppi check --exit-zero`, which print the exit code of their run on a last line and exit 0, since Claude Code refuses to load a skill whose `!` command exits non-zero (as set in case 1003.3).'
    new: '`uv run --project .guppi guppi check --exit-zero`, which print the exit code of their run on a last line and exit 0, since Claude Code refuses to load a skill whose `!` command exits non-zero (as set in case 1003.3). The skill names these two commands in `allowed-tools`, since a `!` command that no permission rule allows did not run as the skill loaded: in the Claude Code CLI 2.1.332 in auto mode, the skill loaded with an instruction to run each such command in place of its output, and the skills page of the Claude Code docs says that outside auto mode such a command stops the skill from loading and that `allowed-tools` approves a command in advance (as set in case 1099.2).'
  - old: and its last line names the exit code of its run, since Claude Code refuses to load a skill whose `!` command exits non-zero (as set in case 1003.3).
    new: and its last line names the exit code of its run, since Claude Code refuses to load a skill whose `!` command exits non-zero (as set in case 1003.3). The skill names both commands in `allowed-tools`, since in the Claude Code CLI 2.1.332 in auto mode a command that no rule allowed came to you as an instruction to run it, in place of its output (as set in case 1099.2).
  - old: 'description: Work Mode on the approved Spec — check the branch, write the baseline, run the tasks in order and tick each box. The agent calls it when the person picks /work at the fork printed after the approval of the Spec, by ExitPlanMode or by /approve-spec; the person types it to resume; /box calls it with the folder of a conserved Spec.'
    new: |-
      description: Work Mode on the approved Spec — check the branch, write the baseline, run the tasks in order and tick each box. The agent calls it when the person picks /work at the fork printed after the approval of the Spec, by ExitPlanMode or by /approve-spec; the person types it to resume; /box calls it with the folder of a conserved Spec.
      allowed-tools: Bash(uv run --project .guppi guppi test --exit-zero), Bash(uv run --project .guppi guppi check --exit-zero)
  change: the frontmatter of /work approves its two guppi commands by allowed-tools, so that they run as the skill loads in auto mode
```

```tasks
- [ ] update `rule-work-mode`
- [ ] create `estimate-work-mode-skill-approves-its-commands`
- [ ] `uv run --project .guppi guppi render`: `.claude/skills/work/SKILL.md`
- [ ] read `estimate-work-mode-skill-approves-its-commands`
```

"""`guppi sprint`: `vault/wiki/sprint.md` written from the sprint page, one tick per item
by the status of the page it names, the current milestone whole and the others one line
(cases 209.1, 229.2, `estimate-sprint-renders-the-backlog`); `--check` names the file when
it differs and writes nothing (case 227, `estimate-sprint-checks-the-file`)."""

import io

import pytest

from guppi import sprint

SPRINT_PAGE = """---
type: entity
kind: MOC
purpose: The repository works by the model
status: draft
estimates: ["[[estimate-sprint-migration-lint-clean]]", "[[estimate-sprint-migration-merges]]"]
origin: raw/2026-09-16/2238/ledger.md#case-209.2
sprint: migration
created: 2026-09-16
tags: [sprint]
---

## Purpose

Open since 2026-09-09. The repository works by the model.

## Milestones

### Slice 3b — Work Mode

- [[rule-work-mode]] — Work Mode, the Spec as tasks
- [[rule-subagent-guppi]] — the subagent and the fork

### Slice 4 — conversion

- [[estimate-sprint-migration-lint-clean]] — lint exit 0

### Slice 5 — closing

- [[rule-old-thing]] — an archived rule
- [[rule-done]] — a rule built

### Slice 6 — nothing yet

## Backlog

- the categories as data of the project
- [[rule-subagent-guppi]] — also here, by mistake

## Closed

Slices 0–3d closed by 2026-09-16.

## History

- 2026-09-16 created
"""


def page(props, body="## History\n\n- x\n"):
    front = "\n".join(f"{k}: {v}" for k, v in props.items())
    return f"---\n{front}\n---\n\n{body}"


def seed(tmp_path, sprint_page=SPRINT_PAGE):
    wiki = tmp_path / "vault" / "wiki"
    for category in ("entities", "rules", "estimates"):
        (wiki / category).mkdir(parents=True)
    (wiki / "sprint.md").write_text("# Sprint\n\n## migration — by hand\n", encoding="utf-8")
    (wiki / "entities" / "entity-sprint-migration.md").write_text(
        sprint_page, encoding="utf-8", newline="\n"
    )
    write = lambda category, slug, props: (wiki / category / f"{slug}.md").write_text(
        page(props), encoding="utf-8", newline="\n"
    )
    write(
        "rules",
        "rule-work-mode",
        {
            "type": "rule",
            "status": "draft",
            "deferred_by": '["[[decision-case-183]]", "[[decision-case-206]]"]',
        },
    )
    write("rules", "rule-subagent-guppi", {"type": "rule", "status": "draft"})
    write("rules", "rule-done", {"type": "rule", "status": "built"})
    write(
        "estimates",
        "estimate-sprint-migration-lint-clean",
        {"type": "estimate", "status": "pending", "purpose": "make lint exits 0"},
    )
    write(
        "estimates",
        "estimate-sprint-migration-merges",
        {"type": "estimate", "status": "passed", "purpose": "the branch merged"},
    )
    archive = tmp_path / "vault" / "archive" / "migration" / "2026-09-10" / "rules"
    archive.mkdir(parents=True)
    (archive / "rule-old-thing.md").write_text(
        page({"type": "rule", "status": "archived"}), encoding="utf-8"
    )
    return tmp_path


def run(project_dir):
    out, err = io.StringIO(), io.StringIO()
    code = sprint.run([], stdout=out, stderr=err, project_dir=project_dir)
    return code, out.getvalue(), err.getvalue()


def rendered(project_dir):
    return (project_dir / "vault" / "wiki" / "sprint.md").read_text(encoding="utf-8")


EXPECTED = """# Sprint

## migration

Open since 2026-09-09. The repository works by the model.

**Done when**

- [ ] make lint exits 0 · pending
- [x] the branch merged · passed

## Milestones

### [ ] Slice 3b — Work Mode

- [ ] [[rule-work-mode]] — Work Mode, the Spec as tasks · draft · decision-case-183, decision-case-206
- [ ] [[rule-subagent-guppi]] — the subagent and the fork · draft

### [ ] Slice 4 — conversion — 1 item: [[estimate-sprint-migration-lint-clean]]

### [x] Slice 5 — closing

### [ ] Slice 6 — nothing yet — 0 items

## Closed

Slices 0–3d closed by 2026-09-16.
"""


def test_the_file_is_written_from_the_page_with_one_tick_per_item(tmp_path):
    seed(tmp_path)
    assert run(tmp_path) == (0, "", "")
    assert rendered(tmp_path) == EXPECTED


def test_a_failed_one_off_estimate_stays_unticked_and_keeps_its_status(tmp_path):
    four = (
        'estimates: ["[[estimate-sprint-migration-lint-clean]]", '
        '"[[estimate-sprint-migration-merges]]", "[[estimate-sprint-migration-once]]", '
        '"[[estimate-sprint-migration-lasting]]"]'
    )
    estimates_line = next(
        line for line in SPRINT_PAGE.splitlines() if line.startswith("estimates:")
    )
    seed(tmp_path, SPRINT_PAGE.replace(estimates_line, four))
    folder = tmp_path / "vault" / "wiki" / "estimates"
    once = {"type": "estimate", "status": "failed", "once": "true", "purpose": "read once"}
    lasting = {"type": "estimate", "status": "failed", "purpose": "a lasting check"}
    for slug, props in (("once", once), ("lasting", lasting)):
        (folder / f"estimate-sprint-migration-{slug}.md").write_text(
            page(props), encoding="utf-8", newline="\n"
        )
    assert run(tmp_path) == (0, "", "")
    text = rendered(tmp_path)
    done_when = text.split("**Done when**\n\n", 1)[1].split("\n\n", 1)[0].splitlines()
    assert done_when == [
        "- [ ] make lint exits 0 · pending",
        "- [x] the branch merged · passed",
        "- [ ] read once · failed",
        "- [ ] a lasting check · failed",
    ]


PUT_OFF_PAGE = """---
type: entity
kind: Leaf
purpose: A sprint with a put-off check
status: draft
estimates: ["[[estimate-sprint-migration-later]]"]
origin: raw/2026-09-16/2238/ledger.md#case-209.2
sprint: migration
created: 2026-09-16
tags: [sprint]
---

## Purpose

A sprint with a put-off check.

## Milestones

### Slice 1 — the put-off check

- [[rule-put]] — a rule built over a put-off Estimate

## History

- 2026-09-16 created
"""


def test_a_milestone_item_ticks_over_a_page_built_over_a_put_off_estimate(tmp_path):
    # the cascade sets a page `built` over a `pending` Estimate a `defer` put off, and
    # `guppi sprint` ticks its item as for any built page, while the Done when line of a
    # put-off Estimate of the sprint page stays unticked with `pending` (case 1097.3)
    seed(tmp_path, PUT_OFF_PAGE)
    wiki = tmp_path / "vault" / "wiki"
    deferred = '["[[decision-case-9]]"]'
    for category, slug, props in (
        (
            "rules",
            "rule-put",
            {
                "type": "rule",
                "status": "built",
                "estimates": '["[[estimate-put-holds]]", "[[estimate-put-later]]"]',
            },
        ),
        ("estimates", "estimate-put-holds", {"type": "estimate", "status": "passed"}),
        (
            "estimates",
            "estimate-put-later",
            {"type": "estimate", "status": "pending", "deferred_by": deferred},
        ),
        (
            "estimates",
            "estimate-sprint-migration-later",
            {
                "type": "estimate",
                "status": "pending",
                "purpose": "a put-off check of the sprint",
                "deferred_by": deferred,
            },
        ),
    ):
        (wiki / category / f"{slug}.md").write_text(page(props), encoding="utf-8", newline="\n")
    assert run(tmp_path) == (0, "", "")
    text = rendered(tmp_path)
    assert "- [ ] a put-off check of the sprint · pending" in text
    # its one item ticked, the milestone stands closed, written as its one heading line
    assert "### [x] Slice 1 — the put-off check\n" in text


def test_the_first_heading_keeps_the_sprint_id(tmp_path):
    from guppi.materialize import sprint_id

    seed(tmp_path)
    run(tmp_path)
    assert sprint_id(tmp_path) == "migration"


def test_an_item_without_a_page_is_an_error_and_nothing_is_written(tmp_path):
    seed(tmp_path, SPRINT_PAGE.replace("[[rule-done]]", "[[rule-nowhere]]"))
    code, out, err = run(tmp_path)
    assert code == 1 and out == ""
    assert err.strip() == "sprint: rule-nowhere: no live or archived page"
    assert rendered(tmp_path) == "# Sprint\n\n## migration — by hand\n"


# --- the closed form (case 743.5, `estimate-sprint-marks-a-closed-sprint`) -------------

CLOSED = "# Sprint\n\n## migration — closed\n\nNo sprint is open since the close of migration.\n"


def close_sprint(tmp_path):
    (tmp_path / "vault" / "wiki" / "entities" / "entity-sprint-migration.md").unlink()


def test_closed_form_written_with_the_id_of_the_earlier_file_and_exit_0(tmp_path):
    seed(tmp_path)
    close_sprint(tmp_path)
    assert run(tmp_path) == (0, "", "")
    assert rendered(tmp_path) == CLOSED


def test_closed_file_keeps_its_id_and_sprint_id_reads_it(tmp_path):
    from guppi.materialize import sprint_id

    seed(tmp_path)
    close_sprint(tmp_path)
    run(tmp_path)
    assert run(tmp_path) == (0, "", "")
    assert rendered(tmp_path) == CLOSED
    assert sprint_id(tmp_path) == "migration"
    assert sprint.closed_id(rendered(tmp_path)) == "migration"
    assert sprint.closed_id(EXPECTED) is None


def test_closed_no_page_and_no_file_is_exit_1_and_ticks_nothing(tmp_path):
    seed(tmp_path)
    close_sprint(tmp_path)
    spec = raw_unit(tmp_path, "2026-09-18/1957")
    (tmp_path / "vault" / "wiki" / "sprint.md").unlink()
    code, out, err = run(tmp_path)
    assert (code, out) == (1, "")
    assert err.strip() == "sprint: no live entity-sprint-<id> page and no vault/wiki/sprint.md"
    assert not (tmp_path / "vault" / "wiki" / "sprint.md").exists()
    assert spec.read_text(encoding="utf-8") == SPRINT_SPEC


def test_closed_run_ticks_the_sprint_line_of_an_applied_spec(tmp_path):
    seed(tmp_path)
    close_sprint(tmp_path)
    spec = raw_unit(tmp_path, "2026-09-18/1957")
    assert run(tmp_path) == (0, "", "")
    assert "- [x] `uv run --project .guppi guppi sprint` at the librarian's run" in spec.read_text(
        encoding="utf-8"
    )


def test_two_sprint_pages_are_an_error_and_nothing_is_written(tmp_path):
    seed(tmp_path)
    (tmp_path / "vault" / "wiki" / "entities" / "entity-sprint-next.md").write_text(
        SPRINT_PAGE, encoding="utf-8", newline="\n"
    )
    code, _, err = run(tmp_path)
    assert code == 1 and err.strip() == "sprint: 2 live entity-sprint-<id> pages"
    assert rendered(tmp_path) == "# Sprint\n\n## migration — by hand\n"


def test_check_is_silent_on_a_closed_file_that_matches(tmp_path):
    """With no live sprint page `--check` compares the closed form (case 743.9)."""
    seed(tmp_path)
    close_sprint(tmp_path)
    run(tmp_path)
    assert check(tmp_path) == (0, "", "")


def test_check_names_a_file_that_differs_from_the_closed_form(tmp_path):
    seed(tmp_path)
    close_sprint(tmp_path)
    code, out, err = check(tmp_path)
    assert (code, err) == (1, "")
    assert out.strip() == "sprint: vault/wiki/sprint.md differs from the closed form of migration"
    assert rendered(tmp_path) == "# Sprint\n\n## migration — by hand\n"


# --- the hook on /hi (case 743.7, `estimate-skill-sprint-open-starts-at-hi`) ----------


def hi(project_dir, prompt):
    import json

    out, err = io.StringIO(), io.StringIO()
    payload = io.StringIO(json.dumps({"prompt": prompt}))
    code = sprint.run(["--hi"], stdin=payload, stdout=out, stderr=err, project_dir=project_dir)
    return code, out.getvalue(), err.getvalue()


def test_hi_with_a_closed_heading_prints_the_line(tmp_path):
    seed(tmp_path)
    (tmp_path / "vault" / "wiki" / "sprint.md").write_text(CLOSED, encoding="utf-8")
    code, out, err = hi(tmp_path, "/hi")
    assert (code, err) == (0, "")
    # the clean version removes the bracket of the pointer from the code (case 822)
    assert out.strip().removesuffix(" (rule-skill-sprint-open, case 743.7)") == (
        "sprint: no sprint is open since the close of migration: start the skill "
        "/sprint-open before the Frontier"
    )


def test_hi_prints_nothing_on_an_open_heading_another_prompt_or_no_file(tmp_path):
    seed(tmp_path)
    run(tmp_path)  # the open heading
    assert hi(tmp_path, "/hi") == (0, "", "")
    (tmp_path / "vault" / "wiki" / "sprint.md").write_text(CLOSED, encoding="utf-8")
    assert hi(tmp_path, "let us go on") == (0, "", "")
    (tmp_path / "vault" / "wiki" / "sprint.md").unlink()
    assert hi(tmp_path, "/hi") == (0, "", "")


# --- the setup line on /hi (case 1017.3, `estimate-skill-setup-starts-at-hi`) -------------

SETUP_LINE = (
    "setup: the setup of this project is not done, guppi.toml holds setup_done = false: "
    "start the skill /setup before /sprint-open and before the Frontier"
)


def settings(root, line: str) -> None:
    text = 'documentation_lang = "en"\nchat_lang = "ru"\n' + line
    (root / "guppi.toml").write_text(text, encoding="utf-8", newline="\n")


def test_hi_setup_pending_prints_the_setup_line_before_the_sprint_line(tmp_path):
    seed(tmp_path)
    (tmp_path / "vault" / "wiki" / "sprint.md").write_text(CLOSED, encoding="utf-8")
    settings(tmp_path, "setup_done = false\n")
    code, out, err = hi(tmp_path, "/hi")
    assert (code, err) == (0, "")
    first, second = out.strip().split("\n")
    # the clean version removes the bracket of the pointer from the code (case 822)
    assert first.removesuffix(" (rule-skill-setup, case 1017.3)") == SETUP_LINE
    assert second.startswith("sprint: no sprint is open since the close of migration")


@pytest.mark.parametrize("line", ["setup_done = true\n", "", None])
def test_hi_setup_done_no_key_or_no_file_prints_no_setup_line(tmp_path, line):
    seed(tmp_path)
    (tmp_path / "vault" / "wiki" / "sprint.md").write_text(CLOSED, encoding="utf-8")
    if line is not None:
        settings(tmp_path, line)
    code, out, err = hi(tmp_path, "/hi")
    assert (code, err) == (0, "")
    assert "setup:" not in out and out.startswith("sprint: no sprint is open")


def test_hi_setup_pending_prints_nothing_on_an_open_heading_or_another_prompt(tmp_path):
    seed(tmp_path)
    settings(tmp_path, "setup_done = false\n")
    run(tmp_path)  # the open heading
    assert hi(tmp_path, "/hi") == (0, "", "")
    (tmp_path / "vault" / "wiki" / "sprint.md").write_text(CLOSED, encoding="utf-8")
    assert hi(tmp_path, "let us go on") == (0, "", "")


def test_the_cli_knows_the_command(monkeypatch, tmp_path, capsys):
    from guppi import cli

    seed(tmp_path)
    monkeypatch.setenv("CLAUDE_PROJECT_DIR", str(tmp_path))
    assert cli.main(["sprint"]) == 0
    assert rendered(tmp_path) == EXPECTED


# --- the current milestone, the plain line (case 229.2) ---------------------------------


def test_a_closed_first_milestone_makes_the_next_one_current(tmp_path):
    seed(
        tmp_path,
        SPRINT_PAGE.replace("[[rule-work-mode]]", "[[rule-done]]").replace(
            "[[rule-subagent-guppi]] — the subagent", "[[rule-old-thing]] — the subagent"
        ),
    )
    assert run(tmp_path) == (0, "", "")
    text = rendered(tmp_path)
    assert (
        "### [x] Slice 3b — Work Mode\n\n### [ ] Slice 4 — conversion\n\n- [ ] [[estimate-sprint-migration-lint-clean]] — lint exit 0 · pending\n\n### [x] Slice 5 — closing\n"
        in text
    )


def test_an_empty_first_milestone_is_current_and_a_plain_line_never_closes_one(tmp_path):
    seed(
        tmp_path,
        SPRINT_PAGE.replace(
            "### Slice 3b — Work Mode\n", "### Slice 3a — empty\n\n### Slice 3b — Work Mode\n"
        ).replace(
            "- [[rule-done]] — a rule built", "- [[rule-done]] — a rule built\n- a plain task"
        ),
    )
    assert run(tmp_path) == (0, "", "")
    text = rendered(tmp_path)
    assert (
        "### [ ] Slice 3a — empty\n\n### [ ] Slice 3b — Work Mode — 2 items: "
        "[[rule-work-mode]], [[rule-subagent-guppi]]\n\n" in text
    )
    # the plain line keeps it open, and the collapsed line names it by its text (case 236)
    assert (
        "### [ ] Slice 5 — closing — 3 items: [[rule-old-thing]], [[rule-done]], a plain task\n"
        in text
    )


def test_a_page_entity_sprint_beside_the_sprint_by_id_is_not_the_sprint_page(tmp_path):
    seed(tmp_path)  # the MOC `entity-sprint` does not match the prefix (case 241)
    (tmp_path / "vault" / "wiki" / "entities" / "entity-sprint.md").write_text(
        page({"type": "entity", "kind": "MOC", "status": "draft"}), encoding="utf-8"
    )
    assert run(tmp_path) == (0, "", "")
    assert rendered(tmp_path) == EXPECTED


# --- `--check` (case 227) ----------------------------------------------------------------


def check(project_dir):
    out, err = io.StringIO(), io.StringIO()
    code = sprint.run(["--check"], stdout=out, stderr=err, project_dir=project_dir)
    return code, out.getvalue(), err.getvalue()


def test_check_names_a_drifted_file_and_writes_nothing(tmp_path):
    seed(tmp_path)
    code, out, err = check(tmp_path)
    assert (code, err) == (1, "")
    assert out.strip() == "sprint: vault/wiki/sprint.md differs from entity-sprint-migration"
    assert rendered(tmp_path) == "# Sprint\n\n## migration — by hand\n"


def test_check_is_silent_on_the_rendered_file(tmp_path):
    seed(tmp_path)
    run(tmp_path)
    assert check(tmp_path) == (0, "", "")


def test_check_reports_a_render_error_like_the_write(tmp_path):
    seed(tmp_path, SPRINT_PAGE.replace("[[rule-done]]", "[[rule-nowhere]]"))
    code, out, err = check(tmp_path)
    assert code == 1 and out == ""
    assert err.strip() == "sprint: rule-nowhere: no live or archived page"


# --- the tick of the `guppi sprint` lines (case 250.2, `estimate-sprint-ticks-the-spec`) --


SPRINT_SPEC = """# Spec

## Case 5 — x

```tasks
- [ ] update `entity-sprint-migration`: one item
- [ ] `uv run --project .guppi guppi sprint` at the librarian's run
- [ ] `guppi sprint`; `sprint --check` exit 0
- [ ] `uv run --project .guppi guppi render` at the librarian's run
- [ ] read `estimate-sprint-ticks-the-spec`: pytest, plus the `guppi sprint` lines of this Spec
```
"""


def raw_unit(tmp_path, unit, applied=True, carry=False):
    import yaml

    folder = tmp_path / "vault" / "raw" / unit
    folder.mkdir(parents=True)
    entry = {"line": 1, "kind": "update", "slug": "entity-sprint-migration", "case": "5"}
    if applied:
        entry["applied"] = "10:00:00"
    data = {"date": unit.split("/")[0], "entries": [entry], "decisions": []}
    (folder / "materialize.yaml").write_text(yaml.safe_dump(data), encoding="utf-8")
    (folder / "spec.md").write_text(SPRINT_SPEC, encoding="utf-8", newline="\n")
    if carry:
        (folder / "carry.md").write_text("carried\n", encoding="utf-8")
    return folder / "spec.md"


def test_a_plain_sprint_ticks_the_sprint_lines_of_every_applied_unit(tmp_path):
    seed(tmp_path)
    session = raw_unit(tmp_path, "2026-09-18/1957")
    date_level = raw_unit(tmp_path, "2026-09-16")
    assert run(tmp_path) == (0, "", "")
    for spec in (session, date_level):
        text = spec.read_text(encoding="utf-8")
        assert "- [x] `uv run --project .guppi guppi sprint` at the librarian's run" in text
        assert "- [x] `guppi sprint`; `sprint --check` exit 0" in text
        assert "- [ ] update `entity-sprint-migration`: one item" in text
        assert "- [ ] `uv run --project .guppi guppi render` at the librarian's run" in text
        # the command in a later code span is not a sprint line (case 235)
        assert (
            "- [ ] read `estimate-sprint-ticks-the-spec`: pytest, plus the `guppi sprint`" in text
        )


def test_a_sprint_close_line_is_left_beside_a_ticked_sprint_line(tmp_path):
    """`guppi sprint` does not match a `guppi sprint-close` line; that command
    ticks it itself (case 628.5)."""
    seed(tmp_path)
    spec = raw_unit(tmp_path, "2026-10-05/1200")
    close = "- [ ] `uv run --project .guppi guppi sprint-close --sprint migration --apply` in the librarian's run\n"
    spec.write_text(SPRINT_SPEC + close, encoding="utf-8", newline="\n")
    assert run(tmp_path) == (0, "", "")
    text = spec.read_text(encoding="utf-8")
    assert "- [x] `uv run --project .guppi guppi sprint` at the librarian's run" in text
    assert close in text


def test_check_and_an_exit_1_tick_nothing(tmp_path):
    seed(tmp_path)
    spec = raw_unit(tmp_path, "2026-09-18/1957")
    assert check(tmp_path)[0] == 1
    assert spec.read_text(encoding="utf-8") == SPRINT_SPEC
    (tmp_path / "vault" / "wiki" / "entities" / "entity-sprint-migration.md").write_text(
        SPRINT_PAGE.replace("[[rule-done]]", "[[rule-nowhere]]"), encoding="utf-8", newline="\n"
    )
    assert run(tmp_path)[0] == 1
    assert spec.read_text(encoding="utf-8") == SPRINT_SPEC


# --- an item of several pages, and a note (case 313) ----------------------------------


def test_an_item_of_two_pages_waits_for_both(tmp_path):
    seed(
        tmp_path,
        SPRINT_PAGE.replace(
            "- [[rule-subagent-guppi]] — the subagent and the fork",
            "- [[rule-done]], [[rule-work-mode]] — two pages, one item",
        ),
    )
    assert run(tmp_path) == (0, "", "")
    text = rendered(tmp_path)
    assert (
        "- [ ] [[rule-done]], [[rule-work-mode]] — two pages, one item · built, draft"
        " · decision-case-183, decision-case-206\n" in text
    )


def test_an_item_of_two_done_pages_is_ticked(tmp_path):
    seed(
        tmp_path,
        SPRINT_PAGE.replace(
            "- [[rule-subagent-guppi]] — the subagent and the fork",
            "- [[rule-done]], [[rule-old-thing]] — two pages, both done",
        ),
    )
    assert run(tmp_path) == (0, "", "")
    assert (
        "- [x] [[rule-done]], [[rule-old-thing]] — two pages, both done · built, archived\n"
        in rendered(tmp_path)
    )


def test_a_wikilink_after_the_dash_is_text(tmp_path):
    seed(
        tmp_path,
        SPRINT_PAGE.replace(
            "- [[rule-subagent-guppi]] — the subagent and the fork",
            "- [[rule-done]] — a rule built, with [[rule-work-mode]] in its text",
        ),
    )
    assert run(tmp_path) == (0, "", "")
    assert (
        "- [x] [[rule-done]] — a rule built, with [[rule-work-mode]] in its text · built\n"
        in rendered(tmp_path)
    )


def test_a_note_keeps_its_box_and_is_never_ticked(tmp_path):
    seed(
        tmp_path,
        SPRINT_PAGE.replace(
            "- [[rule-subagent-guppi]] — the subagent and the fork",
            "- [[rule-subagent-guppi]] — the subagent and the fork\n- a note not yet cut",
        ),
    )
    assert run(tmp_path) == (0, "", "")
    text = rendered(tmp_path)
    assert "- [ ] a note not yet cut\n" in text
    assert "a note not yet cut ·" not in text


# --- the Backlog is not rendered (case 451.6, `estimate-sprint-renders-the-backlog`) ------


def test_the_backlog_of_the_page_is_not_written_into_the_file(tmp_path):
    seed(tmp_path)
    assert run(tmp_path) == (0, "", "")
    text = rendered(tmp_path)
    assert "## Backlog" not in text
    assert "the categories as data of the project" not in text
    assert "also here, by mistake" not in text


def test_a_backlog_slug_without_a_page_is_no_error(tmp_path):
    seed(
        tmp_path,
        SPRINT_PAGE.replace(
            "- [[rule-subagent-guppi]] — also here, by mistake",
            "- [[rule-nowhere]] — a slug of the Backlog with no page",
        ),
    )
    assert run(tmp_path) == (0, "", "")
    assert rendered(tmp_path) == EXPECTED
    assert check(tmp_path) == (0, "", "")


def test_an_unapplied_and_a_carried_over_unit_are_not_touched(tmp_path):
    seed(tmp_path)
    unapplied = raw_unit(tmp_path, "2026-09-18/1000", applied=False)
    carried = raw_unit(tmp_path, "2026-09-18/1100", carry=True)
    no_yaml = tmp_path / "vault" / "raw" / "2026-09-18" / "1200"
    no_yaml.mkdir(parents=True)
    (no_yaml / "spec.md").write_text(SPRINT_SPEC, encoding="utf-8", newline="\n")
    assert run(tmp_path) == (0, "", "")
    for spec in (unapplied, carried, no_yaml / "spec.md"):
        assert spec.read_text(encoding="utf-8") == SPRINT_SPEC

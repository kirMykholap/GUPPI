"""`guppi ship` over a sample tree, `estimate-clean-branch-writes-a-clean-copy` (cases 804.6,
807.1, 808.1): only the code, the harness and the pages with `core: true` are written, each
bracket that holds a pointer goes whole, a link to a page left out becomes its slug, samples
stay, the shipped values are written, a pointer outside a bracket and a bare case number in a
comment or a docstring of a Python file exit 1, and `--review` and `--check` work as the rule
sets them. The sample tree is a git repository whose history carries a tag `prod-x.y.z`: the
copy holds the manifest and the catalogue of the plugin, the manifest with the version of the
highest such tag, and exits 1 with none (case 816); it writes the skills of `plugin/skills/`
under `skills/` (case 818). The code is written under `.guppi/`, without its Python
environment, a cache folder or the root `pyproject.toml` and `uv.lock`, and `.guppi/uv.lock`
is not cleaned (case 819.3). The copy holds `.guppi/guppi/pointers.py` and no
`.guppi/guppi/ship.py`, so its `guppi` lists no command `ship`, and `--check` does not judge
that module; `estimate-clean-branch-ships-no-ship-command` runs the tests whose names hold
`ship_command` (case 820.5). The copy holds each passed Estimate of a page it writes, with
`core: true` and a Result of one line, and no other, by the tests whose names hold
`estimate`; the tests but those of `ship`, their comments and docstrings cleaned and their
other strings kept as samples, by the tests whose names hold `tests`; and the session files
as skeletons that their own checks pass, by the tests whose names hold `skeleton`; the CI of
the checks, cleaned, and no other file of `.github/`, by the tests whose names hold
`checks_workflow`; no build while a page with `core: true` is draft but with `--allow-draft`,
by the tests whose names hold `draft_core`; and a blank description of the project in
`CLAUDE.md` and in the Render of `rule-claude-md`, by the tests whose names hold `description`
(case 822). The icon of the plugin, `.guppi/icon.png`, copied as it stands, judged by neither
the build nor `--check` and named by the field `icon` of the manifest, by the tests whose
names hold `icon`, `estimate-clean-branch-ships-the-plugin-icon` (case 1016). The Render of
`rule-guppi-config` in the copy with `setup_done = false`, whether the working tree holds the
key or not, by the tests whose names hold `setup`,
`estimate-clean-branch-ships-the-setup-not-done` (case 1017.1). The two source pictures of the
icon under `plugin/assets/`, which the copy holds at no path and `--check` judges not, and which
this repository keeps there with no folder `guppi-assets/`, by the tests whose names hold
`source_pictures`, `estimate-clean-branch-leaves-out-the-source-pictures` (case 1020). No
empty comment and no line of spaces where a bracket went, a copy formatted with no
`.ruff_cache/` in it, and the commands of the key `style` of `guppi.toml` passing over the
copy of this repository, by the tests whose names hold `own_style`, among them
`test_own_style_passes_over_the_copy`, which `guppi test` runs; the commands of the key `test`
passing over it, by `test_own_tests_pass_over_the_copy`, marked `live`;
`estimate-clean-branch-copy-passes-its-style-and-tests` (case 1030.1). The registration of
`guppi codewrite` removed in each form of its command, by the tests whose names hold
`no_code_write_hook` (case 1032.1). The text of the root `LICENSE` at `LICENSE` and at
`.guppi/LICENSE` of the copy, and neither file where the tree holds no `LICENSE`, by the tests
whose names hold `license`, `estimate-clean-branch-ships-the-license` (case 1049.1). The
`guppi lint` of the copy of this repository, run there after its own `guppi render --sync` as a
project that installs GUPPI runs both, printing no line, and the render printing nothing on
stderr, by `test_own_lint_passes_over_the_copy`, which `guppi test` runs; a `children` list
that keeps none of its pages written as an empty list, by `test_it_writes_the_shipped_values`;
`estimate-clean-branch-copy-passes-its-lint` (case 1112)."""

import io
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from datetime import UTC, date, datetime
from pathlib import Path

import pytest

from guppi import backlog, glossary, lint, ship, sprint
from guppi.pages import read_page

NOW = datetime(2026, 10, 13, 18, 0, tzinfo=UTC)
SCHEMA = "properties:\n  required: [type]\n"
REPO = Path(__file__).resolve().parents[2]
DESCRIPTION = (
    "A Claude Code harness governed by ratified decisions, and the Obsidian vault it compiles into"
)
SKILL = "---\nname: install\n---\n\nInstall GUPPI (case 818).\n"
GLOSSARY_PAGE = (
    "---\ntype: entity\nkind: Leaf\npurpose: Prevents x\nstatus: built\n"
    "origin: raw/2026-09-10/1610/ledger.md#case-1\nsprint: plugin\ncreated: 2026-09-10\n"
    "core: true\n---\n\n## Terms\n\n| term | meaning | where |\n|---|---|---|\n"
    "| Glossary | the terms (case 306) | [[entity-glossary]] |\n\n"
    "## History\n\n- 2026-09-10 created\n"
)
# the CI of the checks, which the copy writes cleaned, and the workflow that writes `prod`,
# which it neither writes nor judges, so its pointer outside a bracket prints nothing
CHECKS_WORKFLOW = "# The checks of a pull request (case 787).\non: push\n"
PROD_WORKFLOW = "# since case 804 it writes prod\non: push\n"
# the lines that keep the daily event logs out of git, which the copy writes as they stand
VAULT_IGNORE = "# The daily event logs.\nraw/*/event_log.md\narchive/*/*/event_log.md\n"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def page(kind: str, slug: str, *, core=True, extra="", body="x", render=None) -> str:
    props = [
        f"type: {kind}",
        "kind: Leaf",
        "purpose: Prevents x (case 12)",
        "status: built",
        f"origin: raw/2026-09-10/1610/ledger.md#case-{slug[-1]}",
        "sprint: plugin",
        "created: 2026-09-10",
    ]
    if core:
        props.append("core: true")
    sections = f"## Purpose\n\n{body}\n"
    if render:
        sections += f"\n## Render\n\n<!-- {slug} -->\n{render}\n<!-- /{slug} -->\n"
    front = "\n".join(props + ([extra] if extra else []))
    return f"---\n{front}\n---\n\n{sections}\n## History\n\n- 2026-09-10 created\n"


def git(root: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)


def commit(root: Path, *tags: str) -> None:
    """Commits the whole tree and places each tag on that commit."""
    git(root, "add", "-A")
    git(root, "commit", "-q", "--allow-empty", "-m", "x")
    for tag in tags:
        git(root, "tag", tag)


def tree(root: Path, tags: tuple[str, ...] = ("prod-0.2.0",), **pages: str) -> None:
    """A project with code, a harness, the templates and the skill of the plugin, session
    records and the pages given by slug, committed in a git repository with `tags`."""
    write(root / "CLAUDE.md", "# Project\n\nKeep the facts (case 59.8).\n")
    write(root / "Makefile", "test:\n\tuv run --project .guppi pytest\n")
    write(root / "pyproject.toml", "[project]\nname = 'x'\n")
    write(root / "uv.lock", "version = 1\n")
    write(root / ".gitattributes", "* text=auto\n")
    write(root / ".guppi" / "guppi" / "x.py", "# reads a page (case 787)\nX = 1\n")
    write(root / ".guppi" / "guppi" / "__pycache__" / "x.cpython-312.pyc", "junk")
    write(root / ".guppi" / "pyproject.toml", "[project]\nname = 'guppi'\n")
    write(root / ".guppi" / "uv.lock", "version = 1\n")
    write(root / ".guppi" / ".gitignore", ".venv/\n")
    # the environment and a cache folder hold pointers, so a judgment of them would print
    write(root / ".guppi" / ".venv" / "lib" / "site.py", "# since case 5 it reads\n")
    write(root / ".guppi" / ".pytest_cache" / "README.md", "Since case 7 it caches.\n")
    write(root / ".claude" / "settings.json", "{}\n")
    write(root / ".claude" / "settings.local.json", "{}\n")
    write(root / "guppi.toml", "documentation_lang = 'en'\n")
    write(root / ".github" / "workflows" / "checks.yml", CHECKS_WORKFLOW)
    write(root / ".github" / "workflows" / "prod.yml", PROD_WORKFLOW)
    write(root / "vault" / ".gitignore", VAULT_IGNORE)
    write(root / "vault" / "raw" / "2026-10-13" / "1753" / "frontier.md", "# Frontier\n")
    write(root / "vault" / "archive" / "plugin" / "x.md", "# old\n")
    wiki = root / "vault" / "wiki"
    for name in ("sprint", "backlog", "brief", "log"):
        write(wiki / f"{name}.md", f"# {name}\n")
    write(wiki / "tags.md", "# Tags\n")
    for category in ("entities", "rules", "estimates", "lessons", "insights", "decisions"):
        write(wiki / category / "schema.yaml", SCHEMA)
    write(wiki / "entities" / "entity-glossary.md", GLOSSARY_PAGE)
    folders = {"rule": "rules", "entity": "entities", "estimate": "estimates"}
    for slug, text in pages.items():
        write(wiki / folders[slug.split("_")[0]] / f"{slug.replace('_', '-')}.md", text)
    for name in ("plugin.json", "marketplace.json"):
        write(root / "plugin" / name, (REPO / "plugin" / name).read_text(encoding="utf-8"))
    write(root / "plugin" / "skills" / "install" / "SKILL.md", SKILL)
    git(root, "init", "-q")
    git(root, "config", "user.email", "t@example.com")
    git(root, "config", "user.name", "t")
    commit(root, *tags)


def run(root: Path, out: Path) -> tuple[int, list[str]]:
    stdout, stderr = io.StringIO(), io.StringIO()
    code = ship.run([str(out)], stdout=stdout, stderr=stderr, project_dir=root, now=NOW)
    return code, stdout.getvalue().splitlines()


def written(out: Path) -> set[str]:
    return {p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_file()}


def test_it_writes_the_code_the_harness_and_the_core_pages_only(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(
        root,
        rule_a=page("rule", "rule-a"),
        rule_b=page("rule", "rule-b", core=False),
        entity_x=page("entity", "entity-x"),
        estimate_x=page("estimate", "estimate-x", core=False),
    )
    code, lines = run(root, out)
    assert (code, lines) == (0, [])
    assert written(out) == {
        "CLAUDE.md",
        ".gitattributes",
        ".guppi/guppi/x.py",
        ".guppi/pyproject.toml",
        ".guppi/uv.lock",
        ".guppi/.gitignore",
        ".claude/settings.json",
        ".github/workflows/checks.yml",
        "vault/.gitignore",
        ".claude-plugin/plugin.json",
        ".claude-plugin/marketplace.json",
        "skills/install/SKILL.md",
        "vault/wiki/tags.md",
        *(f"vault/wiki/{c}/schema.yaml" for c in lint.CATEGORIES),
        *ship.SKELETONS,
        "vault/wiki/rules/rule-a.md",
        "vault/wiki/entities/entity-x.md",
        "vault/wiki/entities/entity-glossary.md",
    }


def test_the_copy_carries_the_license_at_its_root_and_in_guppi(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    text = (REPO / "LICENSE").read_text(encoding="utf-8")
    write(root / "LICENSE", text)
    commit(root)
    assert run(root, out) == (0, [])
    assert (out / "LICENSE").read_text(encoding="utf-8") == text
    assert (out / ".guppi" / "LICENSE").read_text(encoding="utf-8") == text
    stdout = io.StringIO()
    code = ship.run(["--check"], stdout=stdout, stderr=io.StringIO(), project_dir=root, now=NOW)
    assert (code, stdout.getvalue()) == (0, "")


def test_a_tree_with_no_license_gives_a_copy_with_no_license(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    assert run(root, out) == (0, [])
    assert "LICENSE" not in written(out)
    assert ".guppi/LICENSE" not in written(out)


def test_it_writes_the_lines_that_keep_the_event_logs_out_of_git(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    assert run(root, out) == (0, [])
    assert (out / "vault" / ".gitignore").read_text(encoding="utf-8") == VAULT_IGNORE


def test_it_writes_a_file_a_core_page_renders_and_not_one_a_loose_page_renders(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    render = "enforcement: render\nrender_mode: full\ngoverns: {}"
    tree(
        root,
        rule_a=page(
            "rule", "rule-a", extra=render.format("vault/wiki/ratification.md"), render="R"
        ),
        rule_b=page(
            "rule",
            "rule-b",
            core=False,
            extra=render.format(".claude/skills/b/SKILL.md"),
            render="B",
        ),
        rule_c=page("rule", "rule-c", extra=render.format("guppi.toml"), render="T"),
    )
    write(root / "vault" / "wiki" / "ratification.md", "R\n")
    write(root / ".claude" / "skills" / "b" / "SKILL.md", "B\n")
    code, _ = run(root, out)
    assert code == 0
    files = written(out)
    assert "vault/wiki/ratification.md" in files
    assert ".claude/skills/b/SKILL.md" not in files
    assert "guppi.toml" not in files


def test_it_writes_no_session_record_and_no_file_of_this_project(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    run(root, out)
    files = written(out)
    for name in files:
        assert not name.startswith(("vault/raw/", "vault/archive/"))
    assert [name for name in files if name.startswith(".github/")] == [ship.CI]
    for name in ("sprint", "backlog", "brief", "log"):  # a skeleton, not the file of the tree
        assert (out / "vault" / "wiki" / f"{name}.md").read_text(encoding="utf-8") != f"# {name}\n"
    assert "guppi.toml" not in files
    assert ".claude/settings.local.json" not in files


def test_it_removes_each_bracket_that_holds_a_pointer_whole(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    body = (
        "One (case 12). Two (cases 3.1, 4 and kir-plugin-5). "
        "Three (`rule-a`, case 628.4). Four (as set in case 9). Five [[decision-case-7]]. "
        "Six (measured 2026-09-25, session 0051). Seven (see decision-case-3). "
        "Eight (across\nlines, case 2). Nine (a plain aside) stays."
    )
    tree(root, rule_a=page("rule", "rule-a", body=body))
    code, lines = run(root, out)
    assert (code, lines) == (0, [])
    text = (out / "vault" / "wiki" / "rules" / "rule-a.md").read_text(encoding="utf-8")
    assert "One. Two. Three. Four. Five. Six. Seven. Eight. Nine (a plain aside) stays." in text
    assert "purpose: Prevents x\n" in text
    assert (out / ".guppi" / "guppi" / "x.py").read_text(
        encoding="utf-8"
    ) == "# reads a page\nX = 1\n"
    assert (out / "CLAUDE.md").read_text(encoding="utf-8").endswith("Keep the facts.\n")


def test_a_bracket_that_opens_a_line_leaves_no_mark_alone(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    write(root / ".guppi" / "guppi" / "y.py", '"""It reads the page\n    (case 714)."""\n')
    code, lines = run(root, out)
    assert (code, lines) == (0, [])
    assert (out / ".guppi" / "guppi" / "y.py").read_text(
        encoding="utf-8"
    ) == '"""It reads the page."""\n'


def test_a_link_to_a_page_left_out_is_written_as_its_slug(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    body = "It links [[rule-b]], [[rule-a]] and [[brief|the brief]]."
    tree(root, rule_a=page("rule", "rule-a", body=body), rule_b=page("rule", "rule-b", core=False))
    code, lines = run(root, out)
    assert (code, lines) == (0, [])
    text = (out / "vault" / "wiki" / "rules" / "rule-a.md").read_text(encoding="utf-8")
    assert "It links `rule-b`, [[rule-a]] and `brief`." in text


def test_it_writes_the_shipped_values(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    links = (
        'parent: "[[rule-a]]"\nestimates: ["[[estimate-x]]"]\ndeferred_by: ["[[decision-case-3]]"]'
        '\nchildren: ["[[rule-c]]"]'
    )
    tree(
        root,
        rule_a=page("rule", "rule-a"),
        rule_b=page("rule", "rule-b", extra=links),
        estimate_x=page("estimate", "estimate-x", core=False),
        rule_c=page("rule", "rule-c", core=False),
    )
    run(root, out)
    shipped = read_page(out / "vault" / "wiki" / "rules" / "rule-b.md", "rules")
    assert shipped.props["origin"] == "guppi"
    assert shipped.props["sprint"] == "guppi"
    assert str(shipped.props["created"]) == "2026-10-13"
    assert shipped.props["core"] is True
    assert shipped.props["parent"] == "rule-a"
    assert shipped.props["estimates"] == []
    assert shipped.props["children"] == []
    assert "deferred_by" not in shipped.props
    assert shipped.sections["## History"] == "- 2026-10-13 shipped with GUPPI"


def test_a_pointer_outside_a_bracket_exits_1(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    body = "Since case 239 it reads.\n\nIn session 0051 it broke, and in sessions 1237 and 1441."
    tree(root, rule_a=page("rule", "rule-a", body=body))
    write(root / ".guppi" / "guppi" / "y.py", "# decision-case-616 stays open\n")
    code, lines = run(root, out)
    assert code == 1
    assert "ship: .guppi/guppi/y.py:1: a reference to a decision: decision-case-616" in lines
    assert any(
        l.startswith("ship: vault/wiki/rules/rule-a.md:") and "a reference to a case: case 239" in l
        for l in lines
    )
    assert any("a mention of a session: session 0051" in l for l in lines)
    assert any("a mention of a session: sessions 1237 and 1441" in l for l in lines)


def test_a_sample_is_no_pointer(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    fenced = "Before.\n\n````showing\n## Case 7 — A sample (case 3)\n````\n\nAfter."
    render = "enforcement: render\nrender_mode: full\ngoverns: vault/wiki/case-example.md"
    example_case = "Cart (case 717.1).\n\n````case\n## Case 1 — x (case 3)\n````"
    tree(
        root,
        rule_a=page("rule", "rule-a", body=fenced),
        rule_case_example=page("rule", "rule-case-example", extra=render, render=example_case),
    )
    write(root / "vault" / "wiki" / "case-example.md", example_case + "\n")
    write(
        root / "vault" / "wiki" / "decisions" / "schema.yaml",
        "description: |\n  A slug `decision-case-18.1`.\n  ```\n  case 4\n  ```\n",
    )
    code, lines = run(root, out)
    assert (code, lines) == (0, [])
    text = (out / "vault" / "wiki" / "rules" / "rule-a.md").read_text(encoding="utf-8")
    assert "## Case 7 — A sample (case 3)" in text
    example = (out / "vault" / "wiki" / "case-example.md").read_text(encoding="utf-8")
    assert example == "Cart.\n\n````case\n## Case 1 — x (case 3)\n````\n"
    rule = (out / "vault" / "wiki" / "rules" / "rule-case-example.md").read_text(encoding="utf-8")
    assert "## Case 1 — x (case 3)" in rule
    assert "(case 717.1)" not in rule
    assert "Cart.\n" in rule


def test_a_pointer_in_the_prose_of_the_example_file_exits_1(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    render = "enforcement: render\nrender_mode: full\ngoverns: vault/wiki/case-example.md"
    tree(root, rule_case_example=page("rule", "rule-case-example", extra=render, render="x"))
    text = "Since case 717.1 the cart stands.\n\n````case\n## Case 1 — x\n````\n"
    write(root / "vault" / "wiki" / "case-example.md", text)
    code, lines = run(root, out)
    assert code == 1
    assert [line for line in lines if line.startswith("ship: vault/wiki/case-example.md:1:")]


def test_review_lists_a_bracket_with_words_and_sets_no_exit_code(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    body = "One (case 12). Two (the folder, case 73)."
    tree(root, rule_a=page("rule", "rule-a", body=body))
    stdout = io.StringIO()
    code = ship.run(
        ["--review", str(out)], stdout=stdout, stderr=io.StringIO(), project_dir=root, now=NOW
    )
    lines = stdout.getvalue().splitlines()
    assert code == 0
    assert len(lines) == 1
    assert lines[0].startswith("ship: vault/wiki/rules/rule-a.md:")
    assert lines[0].endswith("a bracket with words: (the folder, case 73)")


def test_check_judges_the_files_outside_the_vault_in_place(tmp_path):
    root = tmp_path / "p"
    body = "Since case 239 it reads."
    tree(root, rule_a=page("rule", "rule-a", body=body))
    write(
        root / ".guppi" / "guppi" / "y.py", "# since case 5 it reads\n# a note (as set in case 6)\n"
    )
    write(root / ".guppi" / "uv.lock", "case 9\n")
    write(root / "pyproject.toml", "# since case 8, the root project\n")
    before = written(root)
    stdout = io.StringIO()
    code = ship.run(["--check"], stdout=stdout, stderr=io.StringIO(), project_dir=root, now=NOW)
    assert code == 1
    assert stdout.getvalue().splitlines() == [
        "ship: .guppi/guppi/y.py:1: a reference to a case: case 5"
    ]
    assert written(root) == before
    assert (
        (root / ".guppi" / "guppi" / "y.py")
        .read_text(encoding="utf-8")
        .endswith("(as set in case 6)\n")
    )


BARE = '''"""75.2: the frontier (513, 544.7)."""

X = 1  # not the records (274.1)
# 169.1: the reason is for the person
Y = 2  # 786


def f():
    """Reads a page (280–281)."""
    return 3
'''


def test_a_bare_case_number_in_a_comment_or_a_docstring_exits_1_and_stays(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    write(root / ".guppi" / "guppi" / "y.py", BARE)
    code, lines = run(root, out)
    assert code == 1
    assert lines == [
        "ship: .guppi/guppi/y.py:1: a bare case number: (513, 544.7)",
        "ship: .guppi/guppi/y.py:1: a bare case number: 75.2:",
        "ship: .guppi/guppi/y.py:3: a bare case number: (274.1)",
        "ship: .guppi/guppi/y.py:4: a bare case number: 169.1:",
        "ship: .guppi/guppi/y.py:5: a bare case number: 786",
        "ship: .guppi/guppi/y.py:9: a bare case number: (280–281)",
    ]
    assert (out / ".guppi" / "guppi" / "y.py").read_text(encoding="utf-8") == BARE


BARE_LIST = '''"""387.4, 445.4 and 476.3: the frontier."""

# 387.4; 445.4: the reason is for the person
X = 1  # 387.4, 445.4
Y = 2  # 280–281
Z = 3  # 3, 4 tries
'''


def test_a_list_of_bare_case_numbers_at_an_opening_or_alone_exits_1_and_stays(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    write(root / ".guppi" / "guppi" / "y.py", BARE_LIST)
    code, lines = run(root, out)
    assert code == 1
    assert lines == [
        "ship: .guppi/guppi/y.py:1: a bare case number: 387.4, 445.4 and 476.3:",
        "ship: .guppi/guppi/y.py:3: a bare case number: 387.4; 445.4:",
        "ship: .guppi/guppi/y.py:4: a bare case number: 387.4, 445.4",
        "ship: .guppi/guppi/y.py:5: a bare case number: 280–281",
    ]
    assert (out / ".guppi" / "guppi" / "y.py").read_text(encoding="utf-8") == BARE_LIST


def test_check_reports_a_bare_case_number_in_place(tmp_path):
    root = tmp_path / "p"
    tree(root, rule_a=page("rule", "rule-a"))
    write(root / ".guppi" / "guppi" / "y.py", "X = 1  # not the records (274.1)\n")
    stdout = io.StringIO()
    code = ship.run(["--check"], stdout=stdout, stderr=io.StringIO(), project_dir=root, now=NOW)
    assert code == 1
    assert stdout.getvalue().splitlines() == [
        "ship: .guppi/guppi/y.py:1: a bare case number: (274.1)"
    ]


def test_code_and_a_count_are_no_bare_case_number(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    code_text = (
        '"""Reads a page, measured (2026-09-25)."""\n'
        "N = m.group(1) + f(274.1)  # 3 tries, as in m.group(2)\n"
        'S = "(274.1)"\n'
        "call(\n"
        '    "75.2: a string argument",\n'
        ")\n"
    )
    write(root / ".guppi" / "guppi" / "y.py", code_text)
    write(root / ".guppi" / "pyproject.toml", "# 786\n[project]\nname = 'guppi'\n")
    code, lines = run(root, out)
    assert (code, lines) == (0, [])


def test_a_section_of_a_loose_page_exits_1(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"), rule_b=page("rule", "rule-b", core=False))
    write(
        root / ".claude" / "skills" / "hi" / "SKILL.md",
        "Hi\n<!-- rule-b -->\nB\n<!-- /rule-b -->\n",
    )
    code, lines = run(root, out)
    assert code == 1
    assert lines == [
        "ship: .claude/skills/hi/SKILL.md:2: a section of rule-b, a page without core: true",
        "ship: .claude/skills/hi/SKILL.md:4: a section of rule-b, a page without core: true",
    ]


def test_the_form_of_a_line_is_no_reference(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    body = "A line `- decision[case 7.1][update][rule-a]` and `(case 3)`.\n\nThe origin #case-4 and {supersedes:case 5}."
    tree(root, rule_a=page("rule", "rule-a", body=body))
    write(root / ".guppi" / "guppi" / "z.py", 'LINE = "- decision[case 1][create][rule-a]"\n')
    code, lines = run(root, out)
    assert (code, lines) == (0, [])
    text = (out / "vault" / "wiki" / "rules" / "rule-a.md").read_text(encoding="utf-8")
    assert "`(case 3)`" in text


def test_a_folder_that_is_not_empty_writes_nothing(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    write(out / "x.txt", "x")
    stderr = io.StringIO()
    code = ship.run([str(out)], stdout=io.StringIO(), stderr=stderr, project_dir=root, now=NOW)
    assert code == 2
    assert written(out) == {"x.txt"}


def test_lint_finds_no_origin_on_a_page_ship_wrote(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    run(root, out)
    shipped = read_page(out / "vault" / "wiki" / "rules" / "rule-a.md", "rules")
    assert lint.check_origin(shipped, out) == []


def manifest_of(out: Path) -> dict:
    return json.loads((out / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))


def test_it_writes_the_manifest_and_the_catalogue_of_the_plugin(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    code, lines = run(root, out)
    assert (code, lines) == (0, [])
    assert manifest_of(out) == {
        "name": "guppi",
        "version": "0.2.0",
        "description": DESCRIPTION,
        "author": {"name": "kirMykholap"},
        "repository": "https://github.com/kirMykholap/GUPPI",
        "icon": "./.guppi/icon.png",
    }
    catalogue = (out / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8")
    assert json.loads(catalogue) == {
        "name": "guppi-marketplace",
        "owner": {"name": "kirMykholap"},
        "plugins": [{"name": "guppi", "source": "./", "description": DESCRIPTION}],
    }
    assert "version" not in json.loads((REPO / "plugin" / "plugin.json").read_text("utf-8"))


# a picture that is no UTF-8 text: the signature of a PNG, a NUL byte and a pointer outside a
# bracket, which a judgment of the file would print
ICON = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR since case 5 it draws\xff\xfe"


def test_the_icon_is_copied_byte_for_byte_with_no_line(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    (root / ".guppi" / "icon.png").write_bytes(ICON)
    commit(root)
    assert run(root, out) == (0, [])
    assert (out / ".guppi" / "icon.png").read_bytes() == ICON
    assert manifest_of(out)["icon"] == "./.guppi/icon.png"


def test_check_prints_no_line_on_the_icon(tmp_path):
    root = tmp_path / "p"
    tree(root, rule_a=page("rule", "rule-a"))
    (root / ".guppi" / "icon.png").write_bytes(ICON)
    stdout = io.StringIO()
    code = ship.run(["--check"], stdout=stdout, stderr=io.StringIO(), project_dir=root, now=NOW)
    assert (code, stdout.getvalue()) == (0, "")


def test_the_live_icon_is_a_png_of_512_by_512_named_by_the_manifest():
    field = json.loads((REPO / "plugin" / "plugin.json").read_text("utf-8"))["icon"]
    assert field == "./.guppi/icon.png"
    head = (REPO / field).read_bytes()[:24]
    assert head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR"
    assert (int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")) == (512, 512)


SOURCE_PICTURES = ("icon_guppi.png", "logo_guppi.png")


def test_the_copy_holds_none_of_the_source_pictures_at_any_path(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    for name in SOURCE_PICTURES:
        (root / "plugin" / "assets").mkdir(parents=True, exist_ok=True)
        (root / "plugin" / "assets" / name).write_bytes(ICON)
    commit(root)
    assert run(root, out) == (0, [])
    files = written(out)
    assert not [f for f in files if f.split("/")[-1] in SOURCE_PICTURES or "assets/" in f]


def test_check_prints_no_line_on_the_source_pictures(tmp_path):
    root = tmp_path / "p"
    tree(root, rule_a=page("rule", "rule-a"))
    for name in SOURCE_PICTURES:
        (root / "plugin" / "assets").mkdir(parents=True, exist_ok=True)
        (root / "plugin" / "assets" / name).write_bytes(ICON)
    stdout = io.StringIO()
    code = ship.run(["--check"], stdout=stdout, stderr=io.StringIO(), project_dir=root, now=NOW)
    assert (code, stdout.getvalue()) == (0, "")


def test_the_repository_keeps_the_source_pictures_in_plugin_assets():
    for name in SOURCE_PICTURES:
        assert (REPO / "plugin" / "assets" / name).read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"
    assert not (REPO / "guppi-assets").exists()


def test_the_version_is_the_highest_tag_prod_x_y_z_in_the_history(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, ("prod-0.9.0",), rule_a=page("rule", "rule-a"))
    write(root / ".guppi" / "guppi" / "y.py", "Y = 1\n")
    commit(root, "prod-0.10.0")
    git(root, "switch", "-q", "-c", "other")
    commit(root, "prod-1.0.0")
    git(root, "switch", "-q", "-")
    code, _ = run(root, out)
    assert code == 0
    assert manifest_of(out)["version"] == "0.10.0"


def test_a_tag_of_another_form_gives_no_version(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, ("prod-0.2.0", "prod-2", "prod-3.0", "prod-4.0.0.1"), rule_a=page("rule", "rule-a"))
    code, _ = run(root, out)
    assert code == 0
    assert manifest_of(out)["version"] == "0.2.0"


def test_no_tag_prod_x_y_z_in_the_history_exits_1_and_writes_nothing(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, ("prod-1", "prod-2"), rule_a=page("rule", "rule-a"))
    stderr = io.StringIO()
    code = ship.run([str(out)], stdout=io.StringIO(), stderr=stderr, project_dir=root, now=NOW)
    assert code == 1
    assert stderr.getvalue().startswith("ship: no tag prod-x.y.z")
    assert not out.exists()


def test_check_reads_no_tag(tmp_path):
    root = tmp_path / "p"
    tree(root, (), rule_a=page("rule", "rule-a"))
    stdout = io.StringIO()
    code = ship.run(["--check"], stdout=stdout, stderr=io.StringIO(), project_dir=root, now=NOW)
    assert (code, stdout.getvalue()) == (0, "")


def test_the_plugin_skill_is_written_under_skills_without_its_pointer(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    code, lines = run(root, out)
    assert (code, lines) == (0, [])
    skill = (out / "skills" / "install" / "SKILL.md").read_text(encoding="utf-8")
    assert skill == "---\nname: install\n---\n\nInstall GUPPI.\n"
    assert not (out / "plugin").exists()


def test_check_judges_the_plugin_skill_in_place(tmp_path):
    root = tmp_path / "p"
    tree(root, rule_a=page("rule", "rule-a"))
    write(root / "plugin" / "skills" / "install" / "SKILL.md", "Since case 818 it installs.\n")
    stdout = io.StringIO()
    code = ship.run(["--check"], stdout=stdout, stderr=io.StringIO(), project_dir=root, now=NOW)
    assert code == 1
    assert stdout.getvalue().splitlines() == [
        "ship: plugin/skills/install/SKILL.md:1: a reference to a case: case 818"
    ]


# --- case 820.5: the clean version holds no command ship; each test name holds ship_command --

PACKAGE = Path(ship.__file__).resolve().parent


def guppi_of(code: Path, *argv: str) -> subprocess.CompletedProcess:
    """`guppi` run from the package under `code`, in a process of its own."""
    return subprocess.run(
        [sys.executable, "-P", "-m", "guppi.cli", *argv],
        check=False,
        cwd=code,
        env=dict(os.environ, PYTHONPATH=str(code)),
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=120,
    )


def commands_listed(done: subprocess.CompletedProcess) -> list[str]:
    return done.stderr.split("commands: ", 1)[1].strip().split(", ")


def test_the_clean_version_holds_pointers_and_no_ship_command(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    shutil.copytree(
        PACKAGE,
        root / ".guppi" / "guppi",
        ignore=shutil.ignore_patterns("__pycache__"),
        dirs_exist_ok=True,
    )
    run(root, out)
    assert (out / ".guppi" / "guppi" / "pointers.py").is_file()
    assert not (out / ".guppi" / "guppi" / "ship.py").exists()
    listed = guppi_of(out / ".guppi")
    assert listed.returncode == 2, listed.stderr
    assert "ship" not in commands_listed(listed)
    assert "check" in commands_listed(listed)
    unknown = guppi_of(out / ".guppi", "ship", "--check")
    assert unknown.returncode == 2
    assert unknown.stderr.splitlines() == ["guppi: unknown command 'ship'"]


def test_this_repository_lists_the_ship_command():
    assert "ship" in commands_listed(guppi_of(PACKAGE.parent))


def test_check_judges_no_line_of_the_module_of_the_ship_command(tmp_path):
    root = tmp_path / "p"
    tree(root, rule_a=page("rule", "rule-a"))
    write(root / ".guppi" / "guppi" / "ship.py", "# since case 5 it ships\n")
    stdout = io.StringIO()
    code = ship.run(["--check"], stdout=stdout, stderr=io.StringIO(), project_dir=root, now=NOW)
    assert (code, stdout.getvalue()) == (0, "")


def test_the_ship_command_judges_a_pointer_by_the_module_of_pointers():
    from guppi import pointers

    assert ship.outside is pointers.outside
    for name in ("masked", "removed", "unmasked", "DECISION_LINK"):
        assert getattr(ship, name) is getattr(pointers, name), name
    source = Path(ship.__file__).read_text(encoding="utf-8")
    for definition in ("def outside(", "def masked(", "def removed(", "\nREFS =", "\nBRACKET ="):
        assert definition not in source, definition


# --- the passed Estimates of the pages it writes; each test name holds estimate (case 822) ---


def estimate(
    slug: str,
    target: str,
    status: str = "passed",
    method: str = "uv run --project .guppi pytest .guppi/tests/test_x.py",
    checked: str | None = "2026-10-01",
    criterion: str = "When:\nIt runs.\n\nThen:\nIt holds (case 12).",
    result: str = "2026-10-01, uv run pytest tests/test_x.py in session 1610: 3 passed.",
) -> str:
    props = [
        "type: estimate",
        "kind: QA",
        f"status: {status}",
        f'target: "[[{target}]]"',
        "purpose: Whether it holds (case 12)",
        f"method: {method}",
        *([f"checked: {checked}"] if checked else []),
        f"origin: raw/2026-09-10/1610/ledger.md#case-{slug[-1]}",
        "sprint: plugin",
        "created: 2026-09-10",
    ]
    body = f"## Criterion\n\n{criterion}\n\n## Result\n\n{result}\n\n## History\n\n- 2026-09-10 x\n"
    return "---\n" + "\n".join(props) + "\n---\n\n" + body


ESTIMATES = 'estimates: ["[[estimate-a]]", "[[estimate-p]]", "[[estimate-f]]", "[[estimate-m]]"]'


def estimate_tree(root: Path, **pages: str) -> None:
    """A page with `core: true` with a passed, a pending and a failed Estimate and a passed
    one whose method names a make target, and a page without it with a passed Estimate."""
    sample = {
        "rule_a": page("rule", "rule-a", extra=ESTIMATES),
        "rule_b": page("rule", "rule-b", core=False, extra='estimates: ["[[estimate-b]]"]'),
        "estimate_a": estimate("estimate-a", "rule-a"),
        "estimate_p": estimate("estimate-p", "rule-a", status="pending"),
        "estimate_f": estimate("estimate-f", "rule-a", status="failed"),
        "estimate_m": estimate("estimate-m", "rule-a", method="`make test-x`"),
        "estimate_b": estimate("estimate-b", "rule-b"),
    }
    tree(root, **(sample | pages))


def test_it_writes_each_passed_estimate_of_a_page_it_writes_and_no_other(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    estimate_tree(root)
    code, lines = run(root, out)
    assert (code, lines) == (0, [])
    shipped = {p.name for p in (out / "vault" / "wiki" / "estimates").glob("estimate-*.md")}
    assert shipped == {"estimate-a.md"}
    rule = read_page(out / "vault" / "wiki" / "rules" / "rule-a.md", "rules")
    assert rule.props["estimates"] == ["estimate-a"]


def test_a_shipped_estimate_carries_core_and_a_result_of_one_line(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    estimate_tree(root)
    run(root, out)
    shipped = read_page(out / "vault" / "wiki" / "estimates" / "estimate-a.md", "estimates")
    assert shipped.props["core"] is True
    assert (shipped.props["origin"], shipped.props["sprint"]) == ("guppi", "guppi")
    assert (shipped.props["status"], str(shipped.props["checked"])) == ("passed", "2026-10-01")
    assert shipped.props["purpose"] == "Whether it holds"
    assert shipped.props["method"] == "uv run --project .guppi pytest .guppi/tests/test_x.py"
    assert shipped.sections["## Criterion"] == "When:\nIt runs.\n\nThen:\nIt holds."
    assert shipped.sections["## Result"] == "2026-10-01, passed in the repository of GUPPI."
    assert shipped.sections["## History"] == "- 2026-10-13 shipped with GUPPI"
    assert lint.check_origin(shipped, out) == []


def test_an_estimate_without_checked_takes_the_date_its_result_opens_with(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    estimate_tree(root, estimate_a=estimate("estimate-a", "rule-a", checked=None))
    run(root, out)
    shipped = read_page(out / "vault" / "wiki" / "estimates" / "estimate-a.md", "estimates")
    assert shipped.sections["## Result"] == "2026-10-01, passed in the repository of GUPPI."


def test_a_pointer_outside_a_bracket_in_a_shipped_estimate_exits_1(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    criterion = "When:\nIt runs.\n\nThen:\nSince case 12 it holds."
    estimate_tree(root, estimate_a=estimate("estimate-a", "rule-a", criterion=criterion))
    code, lines = run(root, out)
    assert code == 1
    (line,) = [line for line in lines if "estimate-a.md" in line]
    assert line.startswith("ship: vault/wiki/estimates/estimate-a.md:")
    assert line.endswith(": a reference to a case: case 12")


# --- the tests with their samples; each test name holds tests (case 822) --------------------

TEST_FILE = '''"""Reads a page (case 12)."""

LINE = "- decision[case 10][create][rule-a]"
NOTE = "a bracket (case 320) in a sample"
FORMS = (
    "uv run guppi",  # the old form (before case 819.1)
    "uv run --project .guppi guppi",
)


def test_x():
    # it reads a page (case 9)
    assert LINE and NOTE and FORMS
'''


def test_the_copy_holds_the_tests_with_their_samples_and_not_the_tests_of_ship(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    write(root / ".guppi" / "tests" / "test_x.py", TEST_FILE)
    write(root / ".guppi" / "tests" / "test_ship.py", "X = 1\n")
    write(root / ".guppi" / "tests" / "__pycache__" / "test_x.cpython-312.pyc", "junk")
    code, lines = run(root, out)
    assert (code, lines) == (0, [])
    files = written(out)
    assert ".guppi/tests/test_x.py" in files
    assert ".guppi/tests/test_ship.py" not in files
    assert not any(name.startswith(".guppi/tests/__pycache__") for name in files)
    text = (out / ".guppi" / "tests" / "test_x.py").read_text(encoding="utf-8")
    assert text == (
        TEST_FILE.replace(" (case 12)", "")
        .replace(" (before case 819.1)", "")
        .replace(" (case 9)", "")
    )
    assert 'LINE = "- decision[case 10][create][rule-a]"' in text
    assert 'NOTE = "a bracket (case 320) in a sample"' in text


def test_check_judges_the_comments_of_the_tests_and_not_their_strings(tmp_path):
    root = tmp_path / "p"
    tree(root, rule_a=page("rule", "rule-a"))
    write(
        root / ".guppi" / "tests" / "test_y.py",
        '# since case 5 it reads\nS = "since case 6 it reads"\n"""Since case 7 it reads."""\n',
    )
    write(root / ".guppi" / "tests" / "test_ship.py", "# since case 4 it ships\n")
    write(root / ".guppi" / "guppi" / "z.py", 'S = "since case 8 it reads"\n')
    stdout = io.StringIO()
    code = ship.run(["--check"], stdout=stdout, stderr=io.StringIO(), project_dir=root, now=NOW)
    assert code == 1
    assert stdout.getvalue().splitlines() == [
        "ship: .guppi/guppi/z.py:1: a reference to a case: case 8",
        "ship: .guppi/tests/test_y.py:1: a reference to a case: case 5",
        "ship: .guppi/tests/test_y.py:3: a reference to a case: case 7",
    ]


# --- the code and the tests of .guppi/, judged with no read of the vault; each test name
# holds live_code (case 919.2) ---------------------------------------------------------------


def live_code_lines(root: Path) -> list[str]:
    """The `ship:` lines of each file under `.guppi/` of `root` that the copy takes, judged
    by `ship.judged` with no slug known or loose, so that no page is read."""
    lines = []
    for name in ship.tree_files(root, ".guppi"):
        text = ship.read_text(root / name)
        if text is None:
            continue
        # the one judgment of the live code, which the hook `guppi codewrite` runs too
        lines += ship.live_code(name, text)
    return lines


def test_the_live_code_holds_no_pointer_outside_a_bracket():
    assert live_code_lines(REPO) == []


def test_the_live_code_check_finds_a_docstring_that_opens_with_a_case(tmp_path):
    write(
        tmp_path / ".guppi" / "tests" / "test_z.py",
        'def test_z():\n    """Case 5: it reads."""\n',
    )
    assert live_code_lines(tmp_path) == [
        "ship: .guppi/tests/test_z.py:2: a reference to a case: Case 5"
    ]


# --- the session files as skeletons; each test name holds skeleton (case 822) ---------------


def test_the_copy_holds_the_session_files_as_skeletons(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    code, lines = run(root, out)
    assert (code, lines) == (0, [])
    wiki = out / "vault" / "wiki"
    assert (wiki / "sprint.md").read_text(encoding="utf-8") == sprint.closed_form("guppi")
    brief = (wiki / "brief.md").read_text(encoding="utf-8")
    cases = brief.split("### Cases\n\n", 1)[1]
    assert cases.splitlines()[0] == (
        "- open the next sprint — no sprint is open since the close of guppi"
    )
    assert (wiki / "log.md").read_text(encoding="utf-8") == (
        "# Log\n\nEvery page change, one line each, appended by a hook and never by an agent "
        "following an\ninstruction. The global feed; a page's own `## History` is the per-page "
        "view.\n"
    )
    assert (wiki / "backlog.md").read_text(encoding="utf-8").startswith("# Backlog\n\n0 items\n")
    assert "| Glossary | the terms | [[entity-glossary]] |" in (wiki / "glossary.md").read_text(
        encoding="utf-8"
    )


def test_the_checks_of_the_session_files_pass_over_the_skeleton_copy(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    run(root, out)
    for module in (sprint, backlog, glossary):
        stdout = io.StringIO()
        code = module.run(["--check"], stdout=stdout, stderr=io.StringIO(), project_dir=out)
        assert (code, stdout.getvalue()) == (0, ""), module.__name__


def test_a_writer_that_refuses_its_skeleton_exits_1(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    (root / "vault" / "wiki" / "entities" / "entity-glossary.md").unlink()
    code, lines = run(root, out)
    assert code == 1
    assert lines == ["ship: vault/wiki/glossary.md: glossary: no live entity-glossary page"]
    assert not (out / "vault" / "wiki" / "glossary.md").exists()


# --- the CI of the checks; each test name holds checks_workflow (case 822) -------------------


def test_the_copy_holds_the_checks_workflow_cleaned_and_no_other_file_of_github(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    code, lines = run(root, out)
    assert (code, lines) == (0, [])
    workflow = (out / ".github" / "workflows" / "checks.yml").read_text(encoding="utf-8")
    assert workflow == "# The checks of a pull request.\non: push\n"
    assert not (out / ".github" / "workflows" / "prod.yml").exists()
    assert [name for name in written(out) if name.startswith(".github/")] == [ship.CI]


def test_check_judges_the_checks_workflow_in_place_and_no_other_file_of_github(tmp_path):
    root = tmp_path / "p"
    tree(root, rule_a=page("rule", "rule-a"))
    write(root / ".github" / "workflows" / "checks.yml", "# since case 787 it checks\non: push\n")
    stdout = io.StringIO()
    code = ship.run(["--check"], stdout=stdout, stderr=io.StringIO(), project_dir=root, now=NOW)
    assert code == 1
    assert stdout.getvalue().splitlines() == [
        "ship: .github/workflows/checks.yml:1: a reference to a case: case 787"
    ]


def test_the_checks_workflow_of_this_repository_names_no_page_the_copy_does_not_hold():
    text = (REPO / ship.CI).read_text(encoding="utf-8")
    comment = "\n".join(line for line in text.splitlines() if line.startswith("#"))
    assert "rule-github-repository" not in comment
    assert "Makefile" not in comment
    assert "[[" not in comment


# --- a draft page with core: true; each test name holds draft_core (case 822) ----------------


def draft(text: str) -> str:
    return text.replace("status: built", "status: draft")


def test_a_draft_core_page_exits_1_with_its_line_and_writes_nothing(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(
        root,
        rule_a=draft(page("rule", "rule-a")),
        rule_b=draft(page("rule", "rule-b", core=False)),
        entity_x=draft(page("entity", "entity-x")),
    )
    code, lines = run(root, out)
    assert code == 1
    assert lines == [
        "ship: vault/wiki/entities/entity-x.md: a page with core: true that is draft",
        "ship: vault/wiki/rules/rule-a.md: a page with core: true that is draft",
    ]
    assert not out.exists()


def test_allow_draft_writes_the_copy_of_a_draft_core_page_and_exits_0(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=draft(page("rule", "rule-a")))
    stdout = io.StringIO()
    code = ship.run(
        ["--allow-draft", str(out)], stdout=stdout, stderr=io.StringIO(), project_dir=root, now=NOW
    )
    assert code == 0
    assert stdout.getvalue().splitlines() == [
        "ship: vault/wiki/rules/rule-a.md: a page with core: true that is draft"
    ]
    assert "vault/wiki/rules/rule-a.md" in written(out)


def test_check_prints_no_line_on_a_draft_core_page(tmp_path):
    root = tmp_path / "p"
    tree(root, rule_a=draft(page("rule", "rule-a")))
    stdout = io.StringIO()
    code = ship.run(["--check"], stdout=stdout, stderr=io.StringIO(), project_dir=root, now=NOW)
    assert (code, stdout.getvalue()) == (0, "")


def built_before(estimate_status: str) -> dict[str, str]:
    """A draft page with `core: true` whose History set it `built` before, and its one
    Estimate in `estimate_status` (case 996.1)."""
    rule = draft(page("rule", "rule-a", extra='estimates: ["[[estimate-a]]"]')).replace(
        "- 2026-09-10 created\n",
        "- 2026-09-10 created\n- 2026-10-01 status: draft → built · cascade\n",
    )
    return {"rule_a": rule, "estimate_a": estimate("estimate-a", "rule-a", status=estimate_status)}


def test_a_draft_core_page_built_before_with_a_pending_estimate_is_written_and_exits_0(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, **built_before("pending"))
    code, lines = run(root, out)
    assert (code, lines) == (0, [])
    assert "vault/wiki/rules/rule-a.md" in written(out)


def test_a_draft_core_page_built_before_with_a_failed_estimate_exits_1_and_writes_nothing(
    tmp_path,
):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, **built_before("failed"))
    code, lines = run(root, out)
    assert code == 1
    assert lines == ["ship: vault/wiki/rules/rule-a.md: a page with core: true that is draft"]
    assert not out.exists()


def test_the_build_judges_a_draft_core_page_by_the_one_judgment_of_pages():
    from guppi import pages

    assert ship.is_draft_core is pages.is_draft_core
    assert "def is_draft_core(" not in Path(ship.__file__).read_text(encoding="utf-8")


# --- the blank description of the project; each test name holds description (case 822) -----

DESCRIBED = (
    "<!-- project-description -->\n# GUPPI\n\nA harness and a vault.\n"
    "<!-- /project-description -->\n\nThe vault is `vault/`."
)
BLANK = (
    "<!-- project-description -->\n# Project\n\nProject description: not set yet.\n"
    "<!-- /project-description -->\n\nThe vault is `vault/`."
)


def described_tree(root: Path) -> None:
    """A tree whose `rule-claude-md`, with `core: true`, renders `CLAUDE.md` in full, both
    with the block of the description."""
    render = "enforcement: render\nrender_mode: full\ngoverns: CLAUDE.md"
    tree(root, rule_claude_md=page("rule", "rule-claude-md", extra=render, render=DESCRIBED))
    write(root / "CLAUDE.md", DESCRIBED + "\n")


def test_the_copy_holds_a_blank_description_in_claude_md_and_its_page(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    described_tree(root)
    code, lines = run(root, out)
    assert (code, lines) == (0, [])
    assert (out / "CLAUDE.md").read_text(encoding="utf-8") == BLANK + "\n"
    shipped = read_page(out / "vault" / "wiki" / "rules" / "rule-claude-md.md", "rules")
    assert shipped.sections["## Render"] == (
        f"<!-- rule-claude-md -->\n{BLANK}\n<!-- /rule-claude-md -->"
    )
    source = read_page(root / "vault" / "wiki" / "rules" / "rule-claude-md.md", "rules")
    assert DESCRIBED in source.sections["## Render"]
    assert (root / "CLAUDE.md").read_text(encoding="utf-8") == DESCRIBED + "\n"


def test_the_render_check_passes_over_the_copy_with_a_blank_description(tmp_path):
    from guppi import render

    root, out = tmp_path / "p", tmp_path / "out"
    described_tree(root)
    run(root, out)
    stdout = io.StringIO()
    code = render.run(["--check"], stdout=stdout, stderr=io.StringIO(), project_dir=out)
    assert (code, stdout.getvalue()) == (0, "")


SETTINGS_RENDER = (
    '# guppi settings\ndocumentation_lang = "en"\nchat_lang = "ru"\n'
    'test = ["uv run --project .guppi pytest -q .guppi/tests"]'
)


@pytest.mark.parametrize("key_line", ["\nsetup_done = true", ""])
def test_the_copy_ships_setup_not_done_in_the_render_of_the_settings(tmp_path, key_line):
    from guppi import config

    root, out = tmp_path / "p", tmp_path / "out"
    render = "enforcement: render\nrender_mode: full\ngoverns: guppi.toml"
    held = SETTINGS_RENDER + key_line
    tree(root, rule_guppi_config=page("rule", "rule-guppi-config", extra=render, render=held))
    code, lines = run(root, out)
    assert (code, lines) == (0, [])
    shipped = read_page(out / "vault" / "wiki" / "rules" / "rule-guppi-config.md", "rules")
    assert shipped.sections["## Render"] == (
        f"<!-- rule-guppi-config -->\n{SETTINGS_RENDER}\nsetup_done = false\n"
        "<!-- /rule-guppi-config -->"
    )
    settings = out / "guppi.toml"
    body = shipped.sections["## Render"].split("\n")[1:-1]
    settings.write_text("\n".join(body) + "\n", encoding="utf-8", newline="\n")
    assert config.setup_pending(out) is True


def test_a_render_without_the_closing_line_keeps_no_setup_line():
    assert ship.setup_not_done("x = 1\n") == "x = 1\n"


def test_a_text_without_both_marker_lines_keeps_its_description():
    opening, closing = ship.DESCRIPTION_MARKERS
    for text in ("# GUPPI\n\nx\n", f"{opening}\n# GUPPI\n", f"{closing}\n# GUPPI\n{opening}\n"):
        assert ship.blank_description(text) == text


@pytest.mark.live
def test_live_build_of_this_repository_prints_no_line_on_a_shipped_page_of_the_checks(tmp_path):
    # the build of this repository from its working tree, with a version the test passes, so
    # no tag is read; a line on a page with `core: true` is the business of its own check
    lines, _ = ship.ship(REPO, tmp_path, date(2001, 1, 1), "0.0.0")
    assert [line for line in lines if "vault/wiki/estimates/" in line] == []


# --- the hook guppi codewrite names a pointer at the write; each test name holds
# code_write_names, `estimate-clean-branch-names-a-pointer-at-the-write` (case 1028.1) ------

POINTER_CODE = 'S = "since case 8 it reads"\n'
POINTER_LINE = "ship: .guppi/guppi/z.py:1: a reference to a case: case 8"


def code_write(root: Path, payload) -> tuple[int, str, str]:
    """`guppi codewrite` over `payload` in the project `root`: its exit code, stdout, stderr."""
    from guppi import codewrite

    text = payload if isinstance(payload, str) else json.dumps(payload)
    stdout, stderr = io.StringIO(), io.StringIO()
    code = codewrite.run(
        [], stdin=io.StringIO(text), stdout=stdout, stderr=stderr, project_dir=root
    )
    return code, stdout.getvalue(), stderr.getvalue()


def written_by(tool: str, path: Path) -> dict:
    return {"tool_name": tool, "tool_input": {"file_path": str(path)}}


def test_code_write_names_a_pointer_outside_a_bracket_with_the_fix(tmp_path):
    from guppi import codewrite

    path = tmp_path / ".guppi" / "guppi" / "z.py"
    write(path, POINTER_CODE)
    for tool in ("Edit", "Write", "MultiEdit"):
        code, out, err = code_write(tmp_path, written_by(tool, path))
        assert (code, err) == (0, "")
        context = json.loads(out)["hookSpecificOutput"]
        assert context["hookEventName"] == "PostToolUse"
        assert context["additionalContext"].splitlines() == [POINTER_LINE, codewrite.FIX]


def test_code_write_names_by_the_judgment_of_the_live_code(tmp_path):
    from guppi import codewrite

    path = tmp_path / ".guppi" / "tests" / "test_z.py"
    write(path, 'def test_z():\n    """Case 5: it reads."""\n')
    code, out, _ = code_write(tmp_path, written_by("Write", ".guppi/tests/test_z.py"))
    found = ship.live_code(".guppi/tests/test_z.py", path.read_text(encoding="utf-8"))
    assert found == ["ship: .guppi/tests/test_z.py:2: a reference to a case: Case 5"]
    assert code == 0
    assert json.loads(out)["hookSpecificOutput"]["additionalContext"].splitlines() == [
        *found,
        codewrite.FIX,
    ]


def test_code_write_names_nothing_on_a_clean_file_outside_guppi_or_on_another_tool(tmp_path):
    clean = tmp_path / ".guppi" / "guppi" / "y.py"
    write(clean, "# reads a page (as set in case 12)\nY = 1\n")
    outside = tmp_path / "docs" / "z.py"
    write(outside, POINTER_CODE)
    pointer = tmp_path / ".guppi" / "guppi" / "z.py"
    write(pointer, POINTER_CODE)
    for payload in (
        written_by("Write", clean),
        written_by("Write", outside),
        written_by("Read", pointer),
        written_by("Bash", pointer),
    ):
        assert code_write(tmp_path, payload) == (0, "", "")


def test_code_write_names_nothing_on_a_file_the_copy_leaves_out(tmp_path):
    path = tmp_path / ".guppi" / "guppi" / "ship.py"
    write(path, POINTER_CODE)
    assert code_write(tmp_path, written_by("Write", path)) == (0, "", "")


def test_code_write_names_one_line_on_stderr_for_a_payload_or_a_file_it_cannot_read(tmp_path):
    code, out, err = code_write(tmp_path, "not json")
    assert (code, out) == (0, "")
    assert err == "codewrite: payload not readable, nothing checked\n"
    path = tmp_path / ".guppi" / "guppi" / "z.py"
    path.parent.mkdir(parents=True)
    path.write_bytes(b"\xff\xfe# not utf-8\n")
    code, out, err = code_write(tmp_path, written_by("Write", path))
    assert (code, out) == (0, "")
    assert err.startswith("codewrite: .guppi/guppi/z.py not checked: ")
    assert len(err.splitlines()) == 1


def test_code_write_names_its_command_in_this_repository():
    from guppi import cli, codewrite

    assert cli.COMMANDS["codewrite"] is codewrite.run
    assert "codewrite" in commands_listed(guppi_of(PACKAGE.parent))


# --- the clean copy holds no hook guppi codewrite; each test name holds no_code_write_hook,
# `estimate-clean-branch-ships-no-code-write-hook` (case 1028.2) ------------------------------

SHELL_WRITE_ENTRY = (
    '{ "matcher": "Bash|PowerShell", "hooks": [ { "type": "command", "command": '
    '"uv run --project .guppi guppi shellwrite", "timeout": 30 } ] }'
)
SETTINGS_WITHOUT = '{ "hooks": { "PostToolUse": [ ' + SHELL_WRITE_ENTRY + " ] } }"
SETTINGS_WITH = (
    '{ "hooks": { "PostToolUse": [ ' + SHELL_WRITE_ENTRY + ship.CODE_WRITE_ENTRY[1] + " ] } }"
)


def hooked_tree(root: Path, settings: str) -> None:
    """A tree whose `rule-hook-registry`, with `core: true`, renders `.claude/settings.json`
    in full, both with `settings`."""
    render = "enforcement: render\nrender_mode: full\ngoverns: .claude/settings.json"
    write(root / ".guppi" / "guppi" / "codewrite.py", '"""The hook."""\n')
    tree(root, rule_hook_registry=page("rule", "rule-hook-registry", extra=render, render=settings))
    write(root / ".claude" / "settings.json", settings + "\n")
    commit(root)


def test_the_copy_holds_no_code_write_hook_and_no_registration(tmp_path):
    from guppi import render

    root, out = tmp_path / "p", tmp_path / "out"
    hooked_tree(root, SETTINGS_WITH)
    code, lines = run(root, out)
    assert (code, lines) == (0, [])
    assert not (out / ".guppi" / "guppi" / "codewrite.py").exists()
    assert (out / ".claude" / "settings.json").read_text(encoding="utf-8") == (
        SETTINGS_WITHOUT + "\n"
    )
    json.loads((out / ".claude" / "settings.json").read_text(encoding="utf-8"))
    shipped = read_page(out / "vault" / "wiki" / "rules" / "rule-hook-registry.md", "rules")
    assert shipped.sections["## Render"] == (
        f"<!-- rule-hook-registry -->\n{SETTINGS_WITHOUT}\n<!-- /rule-hook-registry -->"
    )
    assert (root / ".claude" / "settings.json").read_text(encoding="utf-8") == (
        SETTINGS_WITH + "\n"
    )
    stdout = io.StringIO()
    checked = render.run(["--check"], stdout=stdout, stderr=io.StringIO(), project_dir=out)
    assert (checked, stdout.getvalue()) == (0, "")


def test_no_code_write_hook_named_in_another_form_exits_1(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    other = SETTINGS_WITH.replace('"timeout": 30 } ] } ]', '"timeout": 60 } ] } ]')
    assert all(entry not in other for entry in ship.CODE_WRITE_ENTRY)
    hooked_tree(root, other)
    code, lines = run(root, out)
    assert code == 1
    assert lines == [
        f"ship: .claude/settings.json: {ship.CODE_WRITE_LEFT}",
        f"ship: vault/wiki/rules/rule-hook-registry.md: {ship.CODE_WRITE_LEFT}",
    ]


def test_no_code_write_hook_a_text_that_never_names_it_builds_as_before(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    hooked_tree(root, SETTINGS_WITHOUT)
    assert run(root, out) == (0, [])
    assert (out / ".claude" / "settings.json").read_text(encoding="utf-8") == (
        SETTINGS_WITHOUT + "\n"
    )
    assert ship.without_code_write(SETTINGS_WITHOUT) == (SETTINGS_WITHOUT, False)


def test_no_code_write_hook_in_the_new_form_of_the_command(tmp_path):
    # the registration with `--project "${CLAUDE_PROJECT_DIR}/.guppi"`, as JSON writes it, is
    # removed from both texts too (case 1032.1)
    new = ship.CODE_WRITE_ENTRY[0]
    assert '\\"${CLAUDE_PROJECT_DIR}/.guppi\\" guppi codewrite' in new
    root, out = tmp_path / "p", tmp_path / "out"
    hooked_tree(root, '{ "hooks": { "PostToolUse": [ ' + SHELL_WRITE_ENTRY + new + " ] } }")
    assert run(root, out) == (0, [])
    assert (out / ".claude" / "settings.json").read_text(encoding="utf-8") == (
        SETTINGS_WITHOUT + "\n"
    )
    shipped = read_page(out / "vault" / "wiki" / "rules" / "rule-hook-registry.md", "rules")
    assert "codewrite" not in shipped.sections["## Render"]


def test_the_clean_version_has_no_code_write_hook_command(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root, rule_a=page("rule", "rule-a"))
    shutil.copytree(
        PACKAGE,
        root / ".guppi" / "guppi",
        ignore=shutil.ignore_patterns("__pycache__"),
        dirs_exist_ok=True,
    )
    run(root, out)
    assert not (out / ".guppi" / "guppi" / "codewrite.py").exists()
    listed = guppi_of(out / ".guppi")
    assert "codewrite" not in commands_listed(listed)
    unknown = guppi_of(out / ".guppi", "codewrite")
    assert unknown.returncode == 2
    assert unknown.stderr.splitlines() == ["guppi: unknown command 'codewrite'"]


# --- the clean copy passes its own style and tests; each test name holds own_style or
# own_tests, `estimate-clean-branch-copy-passes-its-style-and-tests` (case 1030.1) -----------

EMPTY_LEFT = (
    '"""A module.\n\nIt reads a page.\n    (case 12)\n"""\n'
    "X = 1  # (case 13)\n"
    "    # (case 14)\n"
    "Y = 2  # keeps a count (case 15)\n"
)
EMPTY_GONE = '"""A module.\n\nIt reads a page.\n"""\n\nX = 1\nY = 2  # keeps a count\n'


def test_own_style_no_empty_comment_and_no_line_of_spaces_is_left(tmp_path):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root)
    write(root / ".guppi" / "guppi" / "x.py", EMPTY_LEFT)
    commit(root)
    assert run(root, out) == (0, [])
    assert (out / ".guppi" / "guppi" / "x.py").read_text(encoding="utf-8") == EMPTY_GONE
    assert not (out / ".ruff_cache").exists() and not (out / ".guppi" / ".ruff_cache").exists()


def test_own_style_a_comment_that_was_empty_before_stays_out_of_code(tmp_path):
    # the removal reads the comments by `tokenize`, so a `#` inside a string is no comment
    text = 'S = "# (case 3)"  #\n# \nZ = 1\n'
    assert ship.without_empty_comments(text) == 'S = "# (case 3)"\nZ = 1\n'
    assert ship.without_empty_comments("def (:\n") == "def (:\n"


def test_own_style_a_format_that_does_not_exit_0_gives_a_ship_line(tmp_path, monkeypatch):
    root, out = tmp_path / "p", tmp_path / "out"
    tree(root)
    fail = (sys.executable, "-c", "import sys; print('broken'); sys.exit(2)")
    monkeypatch.setattr(ship, "FORMAT", fail)
    code, lines = run(root, out)
    assert code == 1
    assert lines == [f"ship: {ship.FORMAT_NAME} exited 2: broken"]


def copy_commands(key: str, *flags: str) -> list[list[str]]:
    """The commands of the key `key` of `guppi.toml`, each with its `uv run --project .guppi`
    replaced by this interpreter, so they run over a folder with no environment of its own."""
    settings = tomllib.loads((REPO / "guppi.toml").read_text(encoding="utf-8"))
    head = "uv run --project .guppi "
    commands = []
    for command in settings[key]:
        assert command.startswith(head), command
        commands.append([sys.executable, *flags, "-m", *command[len(head) :].split()])
    return commands


def test_own_style_passes_over_the_copy(tmp_path):
    out = tmp_path / "out"
    lines, _ = ship.ship(REPO, out, date(2001, 1, 1), "0.0.0")
    assert [line for line in lines if "ruff" in line] == []
    for command in copy_commands("style"):
        result = subprocess.run(command, cwd=out, capture_output=True, text=True, check=False)
        assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.live
def test_own_tests_pass_over_the_copy(tmp_path):
    out = tmp_path / "out"
    ship.ship(REPO, out, date(2001, 1, 1), "0.0.0")
    env = {k: v for k, v in os.environ.items() if k not in ("CLAUDE_PROJECT_DIR", "PYTEST_ADDOPTS")}
    env["PYTHONPATH"] = str(out / ".guppi")
    for command in copy_commands("test", "-P"):
        result = subprocess.run(
            command, cwd=out, env=env, capture_output=True, text=True, check=False
        )
        assert result.returncode == 0, result.stdout[-4000:] + result.stderr[-2000:]


# --- the clean copy passes its own lint, as a project that installs GUPPI runs it,
# `estimate-clean-branch-copy-passes-its-lint` (case 1112) ----------------------------------

# the finding the copy prints while the live `method` of `estimate-plan-mode-verified` names a
# target of the `Makefile`, which the copy leaves out with that Estimate; passed by until the
# librarian's run writes its new `method`, and a Case of a later session removes this exception
WAITING_LINT_LINE = (
    "estimates/estimate-plan-mode-names-its-estimates: method: says by hand while "
    "estimate-prespec-hook-reports-a-method-that-waits-for-another-session names a test file"
)


def test_own_lint_passes_over_the_copy(tmp_path):
    out = tmp_path / "out"
    ship.ship(REPO, out, date(2001, 1, 1), "0.0.0")
    env = {k: v for k, v in os.environ.items() if k not in ("CLAUDE_PROJECT_DIR", "PYTEST_ADDOPTS")}
    env["PYTHONPATH"] = str(out / ".guppi")

    def guppi_in_copy(*argv: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, "-P", "-m", "guppi.cli", *argv],
            cwd=out,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )

    # the copy's own render first, as the `SessionStart` hook of a project that installs GUPPI
    # runs it, which writes `guppi.toml` there from the Render of `rule-guppi-config`
    rendered = guppi_in_copy("render", "--sync")
    assert rendered.stderr == "", rendered.stderr
    assert (out / "guppi.toml").is_file()
    result = guppi_in_copy("lint")
    lines = (result.stdout + result.stderr).splitlines()
    live = read_page(
        REPO / "vault" / "wiki" / "estimates" / "estimate-plan-mode-verified.md", "estimates"
    )
    if "make test-plan-mode" in str(live.props.get("method") or ""):
        lines = [line for line in lines if line.strip() != WAITING_LINT_LINE]
    assert lines == [], "\n".join(lines)


# --- the shipped pages name the main branch by its setting, never as a fixed main (case
# 1098.8) -------------------------------------------------------------------------------------

# the places that write `main` as the fixed name of a branch: `main` in a code span of its own
# but the fallback `main` where no name is set, a flag or a path that names the branch, and
# the word quoted as a value
FIXED_MAIN = re.compile(
    r"`main`(?! where)|-b main\b|--base main\b|origin/main\b|commits/main\b|switch main\b|\"main\""
)
# the one line where the value is the setting itself, in the Render of `rule-guppi-config`
VALUE_LINE = ("rule-guppi-config", 'main_branch = "main"')
# the sections a fixed `main` may stand in: the record of a reading and of a page's changes
RECORD_SECTIONS = ("## Result", "## History")
# the pages this change rewords, passed by until the librarian's run writes their new text,
# whose History line names it; a Case of a later session removes this list
REWORDED = (
    "estimate-guppi-config-fills-the-main-branch",
    "estimate-where-to-stop-stops-only-on-its-conditions",
    "estimate-work-mode-runs-the-spec-on-a-branch-from-a-baseline",
    "estimate-skill-sprint-open-merges-the-closed-sprint-branch",
    "estimate-skill-sprint-close-leads-the-closing-session",
    "estimate-git-context-offers-git-init",
    "rule-default-mode",
    "rule-skill-hi",
    "rule-guppi-config",
    "rule-lessons-schema",
)
REWORDED_MARK = "the main branch by its setting"


def fixed_main_places(pages) -> list[str]:
    """`<slug>: <line>` for each line of the `purpose`, the `method` and each section but
    `RECORD_SECTIONS` of the pages that writes `main` as the fixed name of a branch."""
    found = []
    for page in pages:
        texts = [str(page.props.get(key) or "") for key in ("purpose", "method")]
        texts += [text for name, text in page.sections.items() if name not in RECORD_SECTIONS]
        for text in texts:
            for line in text.splitlines():
                if (page.slug, line.strip()) == VALUE_LINE:
                    continue
                if FIXED_MAIN.search(line):
                    found.append(f"{page.slug}: {line.strip()}")
    return found


def test_the_shipped_pages_name_no_fixed_main_branch():
    _, pages, _, _ = ship.plan(REPO)
    waiting = {
        page.slug
        for page in pages
        if page.slug in REWORDED and REWORDED_MARK not in page.sections.get("## History", "")
    }
    assert fixed_main_places([page for page in pages if page.slug not in waiting]) == []


def test_fixed_main_found_in_a_sample_page(tmp_path):
    root = tmp_path / "p"
    failing = [
        "Work Mode does not start on `main`.",
        "the person types `! git init -b main` first",
        "it opens a pull request with --base main",
        "it fetches origin/main first",
        "it reads repos/x/commits/main",
        "the agent types git switch main",
        'the key holds "main"',
    ]
    passing = ["`main` where that line names no branch", "the main branch the setting names"]
    body = "\n\n".join(failing + passing)
    tree(root, rule_guppi_config=page("rule", "rule-guppi-config", body=body, render=VALUE_LINE[1]))
    _, pages, _, _ = ship.plan(root)
    found = fixed_main_places([p for p in pages if p.slug == "rule-guppi-config"])
    assert found == [f"rule-guppi-config: {line}" for line in failing]

"""`guppi grepguard`: the `PreToolUse Grep` hook that ends the glob of every search over the
wiki with `!**/decisions/**` (case 664.1, `estimate-search-leaves-out-decisions-by-the-grep-
hook`), and the `PreToolUse` hook on `Read` and `Grep` that refuses a Decision read by
`ask-guppi` (case 925.1, `estimate-search-leaves-out-decisions-refuses-ask-guppi`), and keeps
the Glob and Grep searches of `ask-guppi` off the archive (case 1118.1,
`estimate-ask-keeps-its-searches-off-the-archive`). Rule pages:
`vault/wiki/rules/rule-search-leaves-out-decisions.md`, `vault/wiki/rules/rule-ask.md`.

Every test feeds the payload through a stream, the shape a hook is really handed."""

import io
import json

import pytest

from guppi import grepguard


@pytest.fixture
def project(tmp_path):
    decisions = tmp_path / "vault" / "wiki" / "decisions"
    decisions.mkdir(parents=True)
    (decisions / "decision-case-1.md").write_text("---\ntype: decision\n---\n", encoding="utf-8")
    (tmp_path / "vault" / "wiki" / "rules").mkdir()
    (tmp_path / "vault" / "wiki" / "brief.md").write_text("# Brief\n", encoding="utf-8")
    (tmp_path / "guppi").mkdir()
    lessons = tmp_path / "vault" / "archive" / "plugin" / "2026-11-30" / "1355" / "lessons"
    lessons.mkdir(parents=True)
    (lessons / "lesson-cart-x.md").write_text("---\ntype: lesson\n---\n", encoding="utf-8")
    (tmp_path / "vault" / "raw").mkdir()
    return tmp_path


def run(project, tool_input, tool="Grep", **fields):
    payload = {
        "session_id": "s",
        "hook_event_name": "PreToolUse",
        "tool_name": tool,
        "tool_input": tool_input,
        "cwd": str(project),
        **fields,
    }
    out, err = io.StringIO(), io.StringIO()
    stdin = io.StringIO(json.dumps(payload))
    code = grepguard.run([], stdin=stdin, stdout=out, stderr=err, project_dir=project)
    return code, out.getvalue(), err.getvalue()


def changed(out):
    data = json.loads(out)["hookSpecificOutput"]
    assert data["hookEventName"] == "PreToolUse"
    assert "permissionDecision" not in data  # the call runs as changed, nothing is asked
    return data["updatedInput"]


def test_a_grep_over_the_wiki_gets_the_exclusion_as_its_glob(project):
    code, out, _ = run(project, {"pattern": "x", "path": str(project / "vault" / "wiki")})
    assert code == 0
    assert changed(out) == {
        "pattern": "x",
        "path": str(project / "vault" / "wiki"),
        "glob": "!**/decisions/**",
    }


def test_a_grep_with_no_path_searches_the_working_directory(project):
    code, out, _ = run(project, {"pattern": "x"})
    assert code == 0 and changed(out)["glob"] == "!**/decisions/**"


def test_a_relative_path_is_read_from_the_working_directory(project):
    _, out, _ = run(project, {"pattern": "x", "path": "vault"})
    assert changed(out)["glob"] == "!**/decisions/**"


def test_another_filter_gets_the_exclusion_after_a_space(project):
    _, out, _ = run(project, {"pattern": "x", "path": str(project), "glob": "*.md"})
    assert changed(out)["glob"] == "*.md !**/decisions/**"


def test_a_glob_that_ends_with_the_exclusion_is_not_changed(project):
    code, out, err = run(project, {"pattern": "x", "glob": "*.md !**/decisions/**"})
    assert (code, out, err) == (0, "", "")


def test_the_exclusion_first_is_put_again_at_the_end(project):
    _, out, _ = run(project, {"pattern": "x", "glob": "!**/decisions/** *.md"})
    assert changed(out)["glob"] == "!**/decisions/** *.md !**/decisions/**"


def test_a_call_of_the_librarian_is_changed_the_same_way(project):
    _, out, _ = run(project, {"pattern": "x"}, agent_type="librarian-guppi")
    assert changed(out)["glob"] == "!**/decisions/**"


@pytest.mark.parametrize(
    "where",
    [
        ("vault", "wiki", "decisions"),  # the folder itself: a search for a reason of the frame
        ("vault", "wiki", "decisions", "decision-case-1.md"),  # a file inside it
        ("vault", "wiki", "brief.md"),  # one file
        ("guppi",),  # a folder that does not hold the Decision pages
        ("vault", "wiki", "rules"),
    ],
)
def test_a_grep_that_does_not_cover_the_decision_pages_passes_unchanged(project, where):
    code, out, err = run(project, {"pattern": "x", "path": str(project.joinpath(*where))})
    assert (code, out, err) == (0, "", "")


def test_another_tool_passes_unchanged(project):
    assert run(project, {"file_path": str(project)}, tool="Read") == (0, "", "")


# --- the Decision reads of ask-guppi, refused (case 925.1) ------------------------------------

DECISION = ("vault", "wiki", "decisions", "decision-case-1.md")


def refusal(out):
    data = json.loads(out)["hookSpecificOutput"]
    assert data["hookEventName"] == "PreToolUse"
    assert data["permissionDecision"] == "deny"
    assert "updatedInput" not in data
    return data["permissionDecisionReason"]


@pytest.mark.parametrize(
    "tool, tool_input",
    [
        ("Read", {"file_path": DECISION}),
        ("Read", {"file_path": "vault/wiki/decisions/decision-case-1.md"}),  # relative to cwd
        ("Grep", {"pattern": "x", "path": ("vault", "wiki", "decisions")}),
        ("Grep", {"pattern": "x", "path": DECISION}),
    ],
)
def test_a_decision_read_of_ask_guppi_is_refused(project, tool, tool_input):
    tool_input = {
        key: str(project.joinpath(*value)) if isinstance(value, tuple) else value
        for key, value in tool_input.items()
    }
    code, out, err = run(project, tool_input, tool=tool, agent_type="ask-guppi")
    assert (code, err) == (0, "")
    reason = refusal(out)
    assert "decisions" in reason and "rule-search-leaves-out-decisions" in reason


@pytest.mark.parametrize(
    "agent", [{"agent_type": "case-guppi"}, {"agent_type": "librarian-guppi"}, {}]
)
@pytest.mark.parametrize(
    "tool, key, where",
    [
        ("Read", "file_path", DECISION),
        ("Grep", "path", ("vault", "wiki", "decisions")),
        ("Grep", "path", DECISION),
    ],
)
def test_the_same_decision_read_of_another_agent_passes_unchanged(project, agent, tool, key, where):
    tool_input = {key: str(project.joinpath(*where))}
    if tool == "Grep":
        tool_input["pattern"] = "x"
    assert run(project, tool_input, tool=tool, **agent) == (0, "", "")


def test_a_read_of_ask_guppi_outside_the_decisions_passes_unchanged(project):
    tool_input = {"file_path": str(project / "vault" / "wiki" / "brief.md")}
    assert run(project, tool_input, tool="Read", agent_type="ask-guppi") == (0, "", "")


def test_a_grep_of_ask_guppi_over_the_wiki_still_gets_the_exclusion(project):
    tool_input = {"pattern": "x", "path": str(project / "vault" / "wiki")}
    _, out, _ = run(project, tool_input, agent_type="ask-guppi")
    assert changed(out)["glob"] == "!**/decisions/**"


# --- the archive searches of ask-guppi (case 1118.1) ------------------------------------------

ARCHIVE = ("vault", "archive")
ARCHIVED = ("vault", "archive", "plugin", "2026-11-30", "1355", "lessons", "lesson-cart-x.md")
OTHERS = [{"agent_type": "case-guppi"}, {"agent_type": "librarian-guppi"}, {}]


def glob_input(project, pattern, where):
    tool_input = {"pattern": pattern}
    if where is not None:
        tool_input["path"] = str(project.joinpath(*where))
    return tool_input


@pytest.mark.parametrize(
    "pattern, where",
    [
        ("vault/**/*cart*", ()),
        ("**/*cart*", ()),
        ("*cart*", ARCHIVE),
        ("*cart*", ("vault",)),
        ("*cart*", None),  # no path: the working directory, the root
        ("vault/*/x*.md", ()),
    ],
)
def test_a_glob_of_ask_guppi_that_reaches_the_archive_is_refused(project, pattern, where):
    tool_input = glob_input(project, pattern, where)
    code, out, err = run(project, tool_input, tool="Glob", agent_type="ask-guppi")
    assert (code, err) == (0, "")
    reason = refusal(out)
    assert "rule-ask" in reason and "vault/archive/**/<slug>.md" in reason


def test_an_absolute_glob_of_ask_guppi_into_the_archive_is_refused(project):
    pattern = str(project / "vault" / "**" / "*cart*")
    _, out, _ = run(project, {"pattern": pattern}, tool="Glob", agent_type="ask-guppi")
    assert "rule-ask" in refusal(out)


@pytest.mark.parametrize(
    "pattern, where",
    [
        ("vault/archive/**/rule-x.md", ()),
        ("vault/**/rule-x.md", ()),
        ("vault/wiki/**/*cart*", ()),
        ("*cart*", ("vault", "wiki")),
        ("vault/wiki/decisions/*.md", ()),
        ("vault/raw/**/*", ()),
        ("vault/{wiki,raw}/**/*cart*", ()),
    ],
)
def test_a_glob_of_ask_guppi_by_a_whole_name_or_off_the_archive_passes(project, pattern, where):
    tool_input = glob_input(project, pattern, where)
    assert run(project, tool_input, tool="Glob", agent_type="ask-guppi") == (0, "", "")


def test_a_brace_alternative_into_the_archive_is_refused(project):
    tool_input = {"pattern": "vault/{wiki,archive}/**/*cart*"}
    _, out, _ = run(project, tool_input, tool="Glob", agent_type="ask-guppi")
    assert "rule-ask" in refusal(out)


@pytest.mark.parametrize("agent", OTHERS)
@pytest.mark.parametrize("pattern", ["vault/**/*cart*", "**/*cart*", "*cart*"])
def test_the_same_glob_of_another_agent_passes_unchanged(project, agent, pattern):
    assert run(project, {"pattern": pattern}, tool="Glob", **agent) == (0, "", "")


@pytest.mark.parametrize("where", [ARCHIVE, ARCHIVED])
def test_a_grep_of_ask_guppi_inside_the_archive_is_refused(project, where):
    tool_input = {"pattern": "x", "path": str(project.joinpath(*where))}
    code, out, err = run(project, tool_input, agent_type="ask-guppi")
    assert (code, err) == (0, "")
    assert "rule-ask" in refusal(out)


def test_a_grep_of_ask_guppi_over_the_root_leaves_out_the_archive_and_the_decisions(project):
    _, out, _ = run(project, {"pattern": "x"}, agent_type="ask-guppi")
    assert changed(out)["glob"] == "!**/archive/** !**/decisions/**"


def test_a_grep_of_ask_guppi_puts_the_archive_before_the_decision_exclusion(project):
    tool_input = {"pattern": "x", "glob": "*.md !**/decisions/**"}
    _, out, _ = run(project, tool_input, agent_type="ask-guppi")
    assert changed(out)["glob"] == "*.md !**/archive/** !**/decisions/**"


def test_a_grep_of_ask_guppi_whose_glob_ends_with_both_is_not_changed(project):
    tool_input = {"pattern": "x", "glob": "*.md !**/archive/** !**/decisions/**"}
    assert run(project, tool_input, agent_type="ask-guppi") == (0, "", "")


def test_a_grep_of_ask_guppi_over_the_vault_leaves_out_the_archive(project):
    tool_input = {"pattern": "x", "path": str(project / "vault")}
    _, out, _ = run(project, tool_input, agent_type="ask-guppi")
    assert changed(out)["glob"] == "!**/archive/** !**/decisions/**"


@pytest.mark.parametrize("where", [("guppi",), ("vault", "raw")])
def test_a_grep_of_ask_guppi_off_the_archive_and_the_decisions_passes(project, where):
    tool_input = {"pattern": "x", "path": str(project.joinpath(*where))}
    assert run(project, tool_input, agent_type="ask-guppi") == (0, "", "")


@pytest.mark.parametrize("agent", OTHERS)
def test_the_same_grep_of_another_agent_gets_no_archive_exclusion(project, agent):
    _, out, _ = run(project, {"pattern": "x"}, **agent)
    assert changed(out)["glob"] == "!**/decisions/**"
    tool_input = {"pattern": "x", "path": str(project.joinpath(*ARCHIVE))}
    assert run(project, tool_input, **agent) == (0, "", "")


@pytest.mark.parametrize("agent", OTHERS)
def test_a_read_of_another_agent_outside_the_decisions_passes(project, agent):
    for where in (("vault", "wiki", "brief.md"), ARCHIVED):
        tool_input = {"file_path": str(project.joinpath(*where))}
        assert run(project, tool_input, tool="Read", **agent) == (0, "", "")


def test_a_read_of_ask_guppi_in_the_archive_passes_unchanged(project):
    tool_input = {"file_path": str(project.joinpath(*ARCHIVED))}
    assert run(project, tool_input, tool="Read", agent_type="ask-guppi") == (0, "", "")


def test_a_payload_it_cannot_read_passes_unchanged(project):
    out, err = io.StringIO(), io.StringIO()
    stdin = io.StringIO("not json")
    assert grepguard.run([], stdin=stdin, stdout=out, stderr=err, project_dir=project) == 0
    assert out.getvalue() == ""


def test_an_error_lets_the_call_pass_with_one_line(project, monkeypatch):
    def broken(*_):
        raise OSError("disk")

    monkeypatch.setattr(grepguard, "searched_folder", broken)
    code, out, err = run(project, {"pattern": "x"})
    assert (code, out) == (0, "") and err.startswith("grepguard: passed unchanged: disk")

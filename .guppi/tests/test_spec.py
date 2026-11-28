"""`guppi spec`: the `PostToolUse ExitPlanMode` hook that copies the approved plan into
the session's folder, `vault/raw/<hi date>/<hi HHMM>/spec.md` (case 73.2). Rule page:
`vault/wiki/rules/rule-spec-capture.md`.

Every test feeds the payload through a stream, the shape a hook is really handed.
"""

import io
import json
from datetime import UTC, date, datetime

from guppi import spec

TODAY = date(2026, 9, 9)
NOW = datetime(2026, 9, 9, 18, 40, 5, tzinfo=UTC)
SESSION = "44c1aae1-4076-4a58-a7c0-d20bc274047c"
PLAN = "# Slice 2\n\n## Context\n\nThe plan text.\n"
STAMP = "<!-- approved 18:40:05 · session 44c1aae1 -->"
EVENT_LOG_WITH_HI = "- 15:01:00 44c1aae1 session-start startup\n- 15:01:30 44c1aae1 hi\n"
EVENT_LOG_WITHOUT_HI = "- 15:01:00 44c1aae1 session-start startup\n"
HI_FOLDER = "1501"  # the `hi` at 15:01:30 names the session's folder


def payload(tool="ExitPlanMode", plan=PLAN, session=SESSION, **extra):
    fields = {"session_id": session, "hook_event_name": "PostToolUse", "tool_name": tool}
    if plan is not None:
        fields["tool_response"] = {"plan": plan}
    fields.update(extra)
    return io.StringIO(json.dumps(fields))


def raw(project_dir):
    folder = project_dir / "vault" / "raw" / TODAY.isoformat()
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def session_folder(project_dir, hhmm=HI_FOLDER):
    folder = raw(project_dir) / hhmm
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def with_event_log(project_dir, text=EVENT_LOG_WITH_HI):
    (raw(project_dir) / "event_log.md").write_text(text, encoding="utf-8", newline="\n")


def run(stdin, project_dir):
    err = io.StringIO()
    code = spec.run([], stdin=stdin, stderr=err, project_dir=project_dir, now=NOW)
    return code, err.getvalue()


def spec_text(project_dir, hhmm=HI_FOLDER):
    return (session_folder(project_dir, hhmm) / "spec.md").read_text(encoding="utf-8")


def spec_files(project_dir):
    return sorted(p.relative_to(project_dir).as_posix() for p in project_dir.rglob("spec.md"))


def test_plan_is_appended_after_a_separator_and_a_stamp(tmp_path):
    with_event_log(tmp_path)
    (session_folder(tmp_path) / "spec.md").write_text(
        "# Earlier\n\nold.\n", encoding="utf-8", newline="\n"
    )
    code, err = run(payload(), tmp_path)
    assert (code, err) == (0, "")
    assert spec_text(tmp_path) == f"# Earlier\n\nold.\n\n---\n\n{STAMP}\n\n{PLAN}"


def test_first_plan_creates_the_folder_and_the_file_without_a_separator(tmp_path):
    with_event_log(tmp_path)
    code, err = run(payload(), tmp_path)
    assert (code, err) == (0, "")
    assert spec_files(tmp_path) == ["vault/raw/2026-09-09/1501/spec.md"]
    assert spec_text(tmp_path) == f"{STAMP}\n\n{PLAN}"


def test_the_spec_lands_in_the_folder_of_the_hi_time(tmp_path):
    # a hi at 11:56 puts the Spec at raw/<date>/1156/spec.md (case 73.2)
    with_event_log(tmp_path, "- 11:55:00 44c1aae1 session-start startup\n- 11:56:22 44c1aae1 hi\n")
    run(payload(), tmp_path)
    assert spec_files(tmp_path) == ["vault/raw/2026-09-09/1156/spec.md"]
    assert spec_text(tmp_path, "1156") == f"{STAMP}\n\n{PLAN}"


def test_a_second_approval_of_the_session_appends_in_the_same_folder(tmp_path):
    with_event_log(tmp_path)
    run(payload(), tmp_path)
    run(payload(plan="# Slice 3\n\nMore.\n"), tmp_path)
    assert spec_files(tmp_path) == ["vault/raw/2026-09-09/1501/spec.md"]
    assert spec_text(tmp_path) == f"{STAMP}\n\n{PLAN}\n---\n\n{STAMP}\n\n# Slice 3\n\nMore.\n"


def test_a_hi_of_yesterday_names_yesterdays_folder(tmp_path):
    # the window the ledger hook walks (case 55.1): the folder is the hi's date, not today's
    yesterday = tmp_path / "vault" / "raw" / "2026-09-08"
    yesterday.mkdir(parents=True)
    (yesterday / "event_log.md").write_text(EVENT_LOG_WITH_HI, encoding="utf-8", newline="\n")
    with_event_log(tmp_path, "- 00:10:00 44c1aae1 tool Bash: git status\n")
    assert run(payload(), tmp_path) == (0, "")
    assert spec_files(tmp_path) == ["vault/raw/2026-09-08/1501/spec.md"]


def test_the_same_plan_is_not_appended_twice(tmp_path):
    with_event_log(tmp_path)
    run(payload(), tmp_path)
    run(payload(), tmp_path)
    assert spec_text(tmp_path).count("# Slice 2") == 1


def test_without_hi_the_hook_refuses_and_writes_nothing(tmp_path):
    with_event_log(tmp_path, EVENT_LOG_WITHOUT_HI)
    code, err = run(payload(), tmp_path)
    assert code == 2
    assert "44c1aae1" in err and "/hi" in err
    assert spec_files(tmp_path) == []


def test_another_tool_is_ignored(tmp_path):
    with_event_log(tmp_path)
    code, err = run(payload(tool="Write"), tmp_path)
    assert (code, err) == (0, "")
    assert spec_files(tmp_path) == []


def test_a_payload_without_a_plan_is_ignored(tmp_path):
    with_event_log(tmp_path)
    code, err = run(payload(plan=None), tmp_path)
    assert (code, err) == (0, "")
    assert spec_files(tmp_path) == []


def test_a_write_failure_never_fails_the_hook(tmp_path):
    with_event_log(tmp_path)
    (session_folder(tmp_path) / "spec.md").mkdir()
    code, err = run(payload(), tmp_path)
    assert code == 0
    assert "spec.md" in err


def run_with_stdout(stdin, project_dir):
    out, err = io.StringIO(), io.StringIO()
    code = spec.run([], stdin=stdin, stdout=out, stderr=err, project_dir=project_dir, now=NOW)
    return code, out.getvalue(), err.getvalue()


# the fork after the Spec is written (case 190.5), as `additionalContext` (case 255):
# `estimate-spec-capture-offers-the-fork`


def fork_of(out):
    """The one JSON object on stdout, the shape a `PostToolUse` hook speaks to the agent in."""
    assert out.count("\n") == 1
    data = json.loads(out)
    assert data["hookSpecificOutput"]["hookEventName"] == "PostToolUse"
    return data["hookSpecificOutput"]["additionalContext"]


def test_after_the_spec_the_hook_prints_the_fork_as_additional_context(tmp_path):
    with_event_log(tmp_path)
    code, out, err = run_with_stdout(payload(), tmp_path)
    assert (code, err) == (0, "")
    line = fork_of(out)
    assert "vault/raw/2026-09-09/1501/spec.md" in line
    assert "vault/raw/2026-09-09/1501/carry.md" in line
    assert "AskUserQuestion" in line
    assert "/work" in line and "/carry" in line
    assert "start nothing until it is answered" in line
    assert "call the skill picked" in line


def test_the_fork_is_printed_again_when_the_plan_was_already_there(tmp_path):
    with_event_log(tmp_path)
    run(payload(), tmp_path)
    code, out, _ = run_with_stdout(payload(), tmp_path)
    line = fork_of(out)
    assert code == 0 and "/work" in line and "/carry" in line and "AskUserQuestion" in line


def box_plan(folder="2026-09-01/0900"):
    return f"# Session 1501 — runs the conserved Spec vault/raw/{folder}/spec.md\n"


def test_box_a_plan_naming_a_conserved_spec_leads_to_box_and_asks_nothing(tmp_path):
    # the person took the conserved Spec at the Frontier (case 591.3)
    with_event_log(tmp_path)
    conserved = tmp_path / "vault" / "raw" / "2026-09-01" / "0900"
    conserved.mkdir(parents=True)
    (conserved / "carry.md").write_text("conserved\n", encoding="utf-8")
    code, out, err = run_with_stdout(payload(plan=box_plan()), tmp_path)
    assert (code, err) == (0, "")
    line = fork_of(out)
    assert "call /box with vault/raw/2026-09-01/0900/" in line
    assert "ask the person nothing" in line
    assert "AskUserQuestion" not in line and "/carry" not in line


def test_box_a_folder_without_carry_or_no_such_path_gets_the_fork(tmp_path):
    with_event_log(tmp_path)
    (tmp_path / "vault" / "raw" / "2026-09-01" / "0900").mkdir(parents=True)
    code, out, _ = run_with_stdout(payload(plan=box_plan()), tmp_path)
    assert code == 0 and "AskUserQuestion" in fork_of(out) and "/box" not in fork_of(out)
    code, out, _ = run_with_stdout(payload(plan=box_plan("2026-09-02/1000")), tmp_path)
    assert code == 0 and "AskUserQuestion" in fork_of(out)


def test_no_fork_without_a_spec(tmp_path):
    with_event_log(tmp_path, EVENT_LOG_WITHOUT_HI)
    code, out, _ = run_with_stdout(payload(), tmp_path)
    assert (code, out) == (2, "")
    with_event_log(tmp_path)
    code, out, _ = run_with_stdout(payload(tool="Write"), tmp_path)
    assert (code, out) == (0, "")


def test_cli_dispatches_to_spec(tmp_path, monkeypatch, capsys):
    from guppi import cli

    with_event_log(tmp_path, EVENT_LOG_WITHOUT_HI)
    monkeypatch.setenv("CLAUDE_PROJECT_DIR", str(tmp_path))
    monkeypatch.setattr("sys.stdin", payload())
    assert cli.main(["spec"]) == 2
    assert "/hi" in capsys.readouterr().err


# --- the typed approval, `/approve-spec` on `UserPromptSubmit` (case 987.1) -----------------
# `estimate-skill-approve-spec-takes-the-spec`

PRESPEC = "- 16:20:00 44c1aae1 prespec\n"


def prompt(text="/approve-spec", mode="default", session=SESSION):
    fields = {
        "session_id": session,
        "hook_event_name": "UserPromptSubmit",
        "prompt": text,
        "permission_mode": mode,
    }
    return io.StringIO(json.dumps(fields))


def with_plan_file(project_dir, plan=PLAN, log=EVENT_LOG_WITH_HI + PRESPEC):
    """A plan file named by a `tool Write:` line of the session, so `ledger.plan_path` finds it."""
    plans = project_dir / ".claude" / "plans"
    plans.mkdir(parents=True, exist_ok=True)
    plan_file = plans / "the-plan.md"
    plan_file.write_text(plan, encoding="utf-8", newline="\n")
    with_event_log(project_dir, log + f"- 16:10:00 44c1aae1 tool Write: {plan_file}\n")
    return plan_file


def run_typed(stdin, project_dir):
    out, err = io.StringIO(), io.StringIO()
    code = spec.run(
        ["--typed"], stdin=stdin, stdout=out, stderr=err, project_dir=project_dir, now=NOW
    )
    return code, out.getvalue(), err.getvalue()


def typed_line(out):
    """The one JSON object on stdout, the shape a `UserPromptSubmit` hook adds context in."""
    assert out.count("\n") == 1
    data = json.loads(out)
    assert data["hookSpecificOutput"]["hookEventName"] == "UserPromptSubmit"
    return data["hookSpecificOutput"]["additionalContext"]


def passing_gate(monkeypatch, reason=None):
    from guppi import prespec

    monkeypatch.setattr(prespec, "gate_refusal", lambda *args: reason)


def test_typed_out_of_plan_mode_after_prespec_appends_the_plan_and_gives_the_fork(
    tmp_path, monkeypatch
):
    passing_gate(monkeypatch)
    with_plan_file(tmp_path)
    code, out, err = run_typed(prompt(), tmp_path)
    assert (code, err) == (0, "")
    assert spec_text(tmp_path) == STAMP + "\n\n" + PLAN
    line = typed_line(out)
    assert "/work" in line and "/carry" in line and "AskUserQuestion" in line
    run_typed(prompt(), tmp_path)  # once: a second /approve-spec appends nothing
    assert spec_text(tmp_path).count("The plan text.") == 1


def test_typed_a_plan_naming_a_conserved_spec_leads_to_box(tmp_path, monkeypatch):
    passing_gate(monkeypatch)
    conserved = tmp_path / "vault" / "raw" / "2026-09-01" / "0900"
    conserved.mkdir(parents=True)
    (conserved / "carry.md").write_text("conserved\n", encoding="utf-8")
    with_plan_file(tmp_path, plan=box_plan())
    code, out, _ = run_typed(prompt(), tmp_path)
    assert code == 0 and "call /box with vault/raw/2026-09-01/0900/" in typed_line(out)


def test_typed_in_plan_mode_is_blocked_and_names_shift_tab(tmp_path, monkeypatch):
    passing_gate(monkeypatch)
    with_plan_file(tmp_path)
    code, out, err = run_typed(prompt(mode="plan"), tmp_path)
    assert (code, out) == (2, "")
    assert "Shift+Tab" in err and "/approve-spec" in err
    assert spec_files(tmp_path) == []


def test_typed_before_prespec_is_blocked_by_the_reason_of_the_exit(tmp_path):
    with_plan_file(tmp_path, log=EVENT_LOG_WITH_HI)
    code, out, err = run_typed(prompt(), tmp_path)
    assert (code, out) == (2, "")
    assert "Run /pre-spec" in err
    assert spec_files(tmp_path) == []


def test_typed_while_the_check_of_the_plan_finds_a_finding_is_blocked(tmp_path, monkeypatch):
    passing_gate(monkeypatch, "prespec: the check of the plan finds 1 finding(s)\ncase 1: x")
    with_plan_file(tmp_path)
    code, out, err = run_typed(prompt(), tmp_path)
    assert (code, out) == (2, "")
    assert "case 1: x" in err
    assert spec_files(tmp_path) == []


def test_typed_and_the_exit_hook_judge_by_one_function(tmp_path, monkeypatch):
    from guppi import prespec

    passing_gate(monkeypatch, "prespec: one reason")
    with_plan_file(tmp_path)
    assert run_typed(prompt(), tmp_path)[0] == 2
    err = io.StringIO()
    stdin = io.StringIO(json.dumps({"session_id": SESSION, "tool_name": "ExitPlanMode"}))
    assert prespec.run([], stdin=stdin, stderr=err, project_dir=tmp_path, now=NOW) == 2
    assert err.getvalue().strip() == "prespec: one reason"


def test_typed_with_no_plan_file_or_no_hi_is_blocked(tmp_path, monkeypatch):
    passing_gate(monkeypatch)
    with_event_log(tmp_path, EVENT_LOG_WITH_HI + PRESPEC)
    code, out, err = run_typed(prompt(), tmp_path)
    assert (code, out) == (2, "") and "no plan file" in err
    with_event_log(tmp_path, EVENT_LOG_WITHOUT_HI)
    code, out, err = run_typed(prompt(), tmp_path)
    assert (code, out) == (2, "") and "no /hi" in err
    assert spec_files(tmp_path) == []


def test_typed_any_other_prompt_passes_and_writes_nothing(tmp_path, monkeypatch):
    passing_gate(monkeypatch)
    with_plan_file(tmp_path)
    for text in ("approve the spec", "/approve-specs", "/hi", "/approve-spec\tnow"):
        assert run_typed(prompt(text), tmp_path) == (0, "", "")
    assert spec_files(tmp_path) == []
    assert run_typed(prompt("/approve-spec now"), tmp_path)[0] == 0  # with arguments


def test_typed_and_hi_read_a_typed_command_by_one_judgment():
    from guppi import event

    for text in ("/hi", " /hi ", "/hi now", "/hi\tnow", "/hint", "hi"):
        assert event.is_hi_prompt(text) == event.is_typed(text, "/hi")


# --- the Cases file beside the plan file (case 1087.12) ---------------------------------

MAP_PLAN = (
    "# Slice 2\n\n"
    "<!-- map: written by guppi ratified from the Cases below -->\n\n"
    "**Map of the Cases** — cut from the Cases of the Cases file `the-plan.cases.md` beside "
    "this plan, which follow whole there; each box copies the box of its task line there and "
    "is no task of its own.\n\n"
    "| Case | Name | ⛔ open stops | 🔍 open checks |\n|---|---|---|---|\n| 7 | example | 0 | 0 |\n\n"
    "- 🧩 **7 — example**\n  - [ ] `guppi/x.py` — the code\n\n"
    "<!-- /map -->\n"
)
CASES = (
    "## Case 7 — example\n\n> **then:**\n> Done.\n\n```tasks\n- [ ] `guppi/x.py` — the code\n```\n"
)


def with_cases_file(project_dir, plan=MAP_PLAN, cases=CASES):
    plan_file = with_plan_file(project_dir, plan)
    (plan_file.parent / "the-plan.cases.md").write_text(cases, encoding="utf-8", newline="\n")
    return plan_file


def test_an_approval_with_a_cases_file_appends_the_map_and_then_its_cases_once(tmp_path):
    with_cases_file(tmp_path)
    for _ in range(2):  # the hook runs twice: the Spec once
        assert run(payload(plan=MAP_PLAN), tmp_path) == (0, "")
    from guppi.ratified import MAP_HEAD, MAP_WORDS  # the line of spec.md, its task lines below

    text = spec_text(tmp_path)
    assert text.count("## Case 7 — example") == 1 and text.count(MAP_WORDS) == 1
    assert text.index(MAP_HEAD) < text.index("## Case 7 — example")
    assert "<!-- map:" not in text and "<!-- /map -->" not in text  # no marker line (case 1092)
    assert text.startswith(STAMP + "\n\n# Slice 2\n")
    assert "`the-plan.cases.md`" not in text


def test_an_approval_with_no_cases_file_appends_the_plan_alone(tmp_path):
    with_plan_file(tmp_path)
    assert run(payload(), tmp_path) == (0, "")
    assert spec_text(tmp_path) == STAMP + "\n\n" + PLAN


def test_typed_approve_spec_appends_the_map_and_then_the_cases(tmp_path, monkeypatch):
    passing_gate(monkeypatch)
    with_cases_file(tmp_path)
    code, _, err = run_typed(prompt(), tmp_path)
    assert (code, err) == (0, "")
    from guppi.ratified import MAP_HEAD

    text = spec_text(tmp_path)
    assert "# Slice 2" in text and text.count("## Case 7 — example") == 1
    assert text.index(MAP_HEAD) < text.index("## Case 7 — example")
    assert "<!-- map:" not in text and "<!-- /map -->" not in text  # no marker line (case 1092)


# --- the map of the new form, with no marker line (case 1092) ---------------------------

MAP_PLAN_NEW = MAP_PLAN.replace(
    "<!-- map: written by guppi ratified from the Cases below -->\n\n", ""
).replace("\n\n<!-- /map -->", "")
CASES_TWO = (
    CASES + "\n## Case 8 — more\n\n> **then:**\n> More.\n\n```tasks\n- [ ] `guppi/y.py`\n```\n"
)


def test_map_of_the_new_form_approved_twice_stands_once(tmp_path):
    from guppi.ratified import MAP_HEAD, MAP_WORDS

    assert "<!--" not in MAP_PLAN_NEW
    with_cases_file(tmp_path, plan=MAP_PLAN_NEW)
    for _ in range(2):  # the hook runs twice: the Spec once
        assert run(payload(plan=MAP_PLAN_NEW), tmp_path) == (0, "")
    text = spec_text(tmp_path)
    assert text.count("## Case 7 — example") == 1 and text.count(MAP_WORDS) == 1
    assert text.index(MAP_HEAD) < text.index("## Case 7 — example")
    assert "<!--" not in text.replace(STAMP, "")


def test_map_a_second_approval_of_the_session_appends_under_the_separator_and_its_stamp(
    tmp_path,
):
    from guppi.ratified import MAP_WORDS

    with_cases_file(tmp_path, plan=MAP_PLAN_NEW)
    assert run(payload(plan=MAP_PLAN_NEW), tmp_path) == (0, "")
    later = MAP_PLAN_NEW.replace("# Slice 2", "# Slice 3")
    with_cases_file(tmp_path, plan=later, cases=CASES_TWO)
    assert run(payload(plan=later), tmp_path) == (0, "")
    text = spec_text(tmp_path)
    first, second = text.split("\n---\n\n" + STAMP + "\n\n")
    assert first.startswith(STAMP + "\n\n# Slice 2\n") and second.startswith("# Slice 3\n")
    assert first.count(MAP_WORDS) == 1 and second.count(MAP_WORDS) == 1
    assert "## Case 8 — more" not in first and "| 8 | more | 0 | 0 |" in second
    assert "<!--" not in text.replace(STAMP, "")


def test_map_of_a_plan_with_no_cases_file_stays_whole_after_a_later_approval(tmp_path):
    from guppi.ratified import MAP_WORDS, map_spans

    alone = MAP_PLAN_NEW + "\n" + CASES  # a plan file that holds its Case itself
    with_plan_file(tmp_path, alone)
    assert run(payload(plan=alone), tmp_path) == (0, "")
    before = spec_text(tmp_path)
    lines = before.splitlines()
    ((first, after),) = map_spans(lines)
    kept = lines[first:after]
    assert kept[0].startswith(MAP_WORDS) and "| 7 | example | 0 | 0 |" in kept
    later = MAP_PLAN_NEW.replace("# Slice 2", "# Slice 3")
    with_cases_file(tmp_path, plan=later, cases=CASES_TWO)
    assert run(payload(plan=later), tmp_path) == (0, "")
    text = spec_text(tmp_path)
    assert text.startswith(before.rstrip("\n") + "\n\n---\n\n" + STAMP + "\n\n# Slice 3\n")
    assert map_spans(text.splitlines())[0] == (first, after)
    assert text.splitlines()[first:after] == kept


def test_spec_joins_no_text_itself():
    """The join of the plan and its Cases file is `ledger.with_cases` alone (case 1087.12)."""
    from pathlib import Path

    source = Path(spec.__file__).read_text(encoding="utf-8")
    assert "with_cases(" in source and "plan_cases_text(" in source
    assert ".cases.md" not in source.split('"""', 2)[2]

"""`guppi ratified`: the `Stop` hook that writes a ratified Case into the plan once its file
was sent after its store, and no ratified copy (cases 387.2, 445.2, 452.3), and `--guard`, the
`PreToolUse` hook that refuses the agent's edit of the plan, of its store (case 445.1) and of
the file of a built Case under `cases/` (case 453), and of the file of a Case whose number another
`case-guppi` holds (case 650.1).

Every test feeds the payload through a stream, the shape a hook is really handed.
"""

import io
import json
from datetime import UTC, date, datetime
from pathlib import Path

import pytest
import yaml

from guppi import casecheck, materialize, ratified
from guppi.ledger import plan_cases_file, plan_path, session_event_logs
from guppi.materialize import split_cases, then_blocks

TODAY = date(2026, 9, 9)
NOW = datetime(2026, 9, 9, 15, 30, 0, tzinfo=UTC)
SESSION = "44c1aae1-4076-4a58-a7c0-d20bc274047c"

SHOWING = """## Case 7 — пример

> **context:**
> Контекст.

> **problem:**
> Проблема.

> **recommend:**
> Совет.

> **given:**
> `rule-x` — the rule.
> **＋** `estimate-x-works` — its Estimate.

> **when:**
> The agent runs `guppi x`.

> **then:**
> The file is written.
> **－** Nothing else.

> **tasks:**
> - [ ] update `rule-x` — one `replace` pair
>   - old: `` the `old` text ``
>   - new: `the new text`
>   - set: `{status: draft}`
>   - change: `the text changed (case 7)`
> - [ ] create `estimate-x-works`
>   - type: `estimate`
>   - kind: `QA`
>   - purpose: `X works`
>   - method: `uv run --project .guppi pytest tests/test_x.py`
>   - tags: `[harness]`
>   - sections.Criterion:
>     ```text
>     When: a
>     Then: b
>     ```
> - [ ] `guppi/x.py` — the code
> - [ ] read `estimate-x-works`

> **ratification:**
> ```
> - decision[case 7][update][rule-x]{ref:rule-x}
> - decision[case 7][create][estimate-x-works]{ref:rule-x}{tags:harness}
> ```

---

Ratify?
"""

LINES = (
    "- decision[case 7][update][rule-x]{ref:rule-x}\n"
    "- decision[case 7][create][estimate-x-works]{ref:rule-x}{tags:harness}\n"
)
ACK = f"```LEDGER\n{LINES}```\n\n## Case 7 — ratified\n\n**Changes:** the text.\n"

EXPECTED_BLOCK = {
    "update": [
        {
            "slug": "rule-x",
            "replace": [{"old": "the `old` text", "new": "the new text"}],
            "set": {"status": "draft"},
            "change": "the text changed (case 7)",
        }
    ],
    "create": [
        {
            "slug": "estimate-x-works",
            "type": "estimate",
            "kind": "QA",
            "purpose": "X works",
            "method": "uv run --project .guppi pytest tests/test_x.py",
            "tags": ["harness"],
            "sections": {"Criterion": "When: a\nThen: b"},
            "ref": "rule-x",
        }
    ],
}


RULE_X = """---
type: rule
kind: Leaf
purpose: Prevents x
status: draft
---

## Purpose

Prevents x: the `old` text stands here.
"""


def transcript_line(text):
    return json.dumps(
        {
            "type": "assistant",
            "isSidechain": False,
            "sessionId": SESSION,
            "message": {"role": "assistant", "content": [{"type": "text", "text": text}]},
        },
        ensure_ascii=False,
    )


@pytest.fixture
def working(tmp_path):
    """A working session: `hi` at 15:01, a plan file the agent wrote under `.claude/plans/`."""
    plan = tmp_path / ".claude" / "plans" / "plan.md"
    plan.parent.mkdir(parents=True)
    plan.write_text("# Spec — 2026-09-09, session 1501\n", encoding="utf-8")
    log = tmp_path / "vault" / "raw" / TODAY.isoformat() / "event_log.md"
    log.parent.mkdir(parents=True)
    log.write_text(
        "- 15:01:00 44c1aae1 session-start startup\n"
        "- 15:01:30 44c1aae1 hi\n"
        f"- 15:02:00 44c1aae1 tool Write: {plan}\n",
        encoding="utf-8",
    )
    rule = tmp_path / "vault" / "wiki" / "rules" / "rule-x.md"
    rule.parent.mkdir(parents=True)
    rule.write_text(RULE_X, encoding="utf-8")
    return tmp_path


def plan_of(project):
    return project / ".claude" / "plans" / "plan.md"


def cases_of(project):
    """The Cases file beside the plan file, where the hook writes the Cases (case 1087.3)."""
    return plan_cases_file(plan_of(project))


def cases_text(project):
    path = cases_of(project)
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def plan_holds_no_case(project):
    """The plan file holds its title line and the map alone (case 1087.1)."""
    text = ratified.without_map(plan_of(project).read_text(encoding="utf-8"))
    return split_cases(text) == {} and ratified.DEFERRED not in text


STORED = "2026-09-09T15:20:00+00:00"  # the time `build` stores an answer at (case 452.1)
SENT = "2026-09-09T15:25:00.000Z"  # a sending after it


def build(project, *messages):
    """Store every Case the messages show with a section as `case-guppi` answered it — the
    store the Spec hook writes from (case 437), with the time of the store (case 452.1); a
    later showing of the same id replaces an earlier."""
    path = casecheck.store_of(plan_of(project))
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    for message in messages:
        heads = ratified.headings(message)
        for case, lines in split_cases(message).items():
            if casecheck.shows_sections(lines):
                text = casecheck.shown_text(heads[case], lines)
                data[case] = {"text": text, "findings": [], "stored": STORED}
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


def case_path(project, case):
    folder = project / "vault" / "raw" / TODAY.isoformat() / "1501"
    return casecheck.case_file(folder, case)


def sending_line(files, timestamp=SENT):
    """An assistant record holding a `SendUserFile` call, in the shape Claude Code writes it
    (measured 2026-09-27, session 1255)."""
    call = {
        "type": "tool_use",
        "id": "toolu_01",
        "name": "SendUserFile",
        "input": {"files": [str(f) for f in files], "display": "render"},
    }
    return json.dumps(
        {
            "type": "assistant",
            "isSidechain": False,
            "sessionId": SESSION,
            "timestamp": timestamp,
            "message": {"role": "assistant", "content": [call]},
        }
    )


def refusal_record(text, command=ratified.COMMAND):
    """A refusal of the `Stop` hook `command`, as Claude Code records it (session 1441)."""
    content = f"Stop hook feedback:\n[{command}]: {text}"
    return json.dumps({"type": "user", "isMeta": True, "message": {"content": content}})


def person_record(text="go on"):
    """A message of the person: a `user` record whose `origin.kind` is `human`."""
    return json.dumps({"type": "user", "origin": {"kind": "human"}, "message": {"content": text}})


def stop(project, reply, *messages, built=True, sent=None, sent_at=SENT, extra=(), **fields):
    """The `Stop` hook on `reply` after `messages`; the transcript sends the file of each
    top-level Case the messages and the reply hold at `sent_at`, or the files of the Cases
    `sent` names — a path in `sent` sent as it is; the records of `extra` close it."""
    if built:
        build(project, *messages)
    if sent is None:
        sent = {case for m in (*messages, reply) for case in split_cases(m)}
    files = sorted({c if isinstance(c, Path) else case_path(project, c) for c in sent})
    lines = [transcript_line(m) for m in messages]
    if files:
        lines.insert(1 if lines else 0, sending_line(files, sent_at))
    lines += list(extra)
    transcript = project / "transcript.jsonl"
    transcript.write_text("\n".join(lines) + "\n", encoding="utf-8")
    fields.setdefault("session_id", SESSION)
    stdin = io.StringIO(
        json.dumps(
            {"last_assistant_message": reply, "transcript_path": str(transcript), **fields},
            ensure_ascii=False,
        )
    )
    err = io.StringIO()
    code = ratified.run([], stdin=stdin, stderr=err, project_dir=project, now=NOW)
    return code, err.getvalue()


def guard(project, tool, path, content=None, edit=None, **fields):
    tool_input = {"file_path": str(path), **(edit or {})}
    if content is not None:
        tool_input["content"] = content
    fields.setdefault("session_id", SESSION)
    stdin = io.StringIO(json.dumps({"tool_name": tool, "tool_input": tool_input, **fields}))
    err = io.StringIO()
    code = ratified.run(["--guard"], stdin=stdin, stderr=err, project_dir=project, now=NOW)
    return code, err.getvalue()


def copies(project):
    """Every file beside the plan named like the old ratified copy (before case 445.2)."""
    return list((project / ".claude" / "plans").glob("*.ratified.md"))


# --- the write (case 387.2) ------------------------------------------------------------


def test_write_the_ratified_case_goes_into_the_cases_file_and_no_copy(working):
    assert stop(working, ACK, SHOWING, ACK) == (0, "")
    assert plan_holds_no_case(working)  # no section of the Case (case 1087.3)
    plan = cases_text(working)
    lines = split_cases(plan)["7"]
    assert "## Case 7 — пример" in plan
    sections = materialize.quoted_sections(lines, ratified.SPEC_SECTIONS)
    assert sections["given"] == "`rule-x` — the rule.\n**＋** `estimate-x-works` — its Estimate."
    assert sections["context"] == "Контекст." and sections["problem"] == "Проблема."
    assert sections["recommend"] == "Совет."  # the Spec holds recommend (case 544.5)
    assert list(sections) == ["context", "problem", "recommend", "given", "when", "then"]
    assert "**ratification:**" not in plan
    block, errors = then_blocks(lines)
    assert errors == [] and block == EXPECTED_BLOCK
    tasks = "\n".join(ratified.tagged_blocks(lines, "tasks"))
    assert tasks.splitlines() == [
        "- [ ] update `rule-x` — one `replace` pair",
        "- [ ] create `estimate-x-works`",
        "- [ ] `guppi/x.py` — the code",
        "- [ ] read `estimate-x-works`",
    ]
    assert plan.startswith("## Case 7 —")  # the Cases file holds the Cases alone
    assert (
        plan_of(working)
        .read_text(encoding="utf-8")
        .startswith("# Spec — 2026-09-09, session 1501\n")
    )
    assert copies(working) == []  # no `.ratified.md` beside the plan (case 445.2)


FENCED_CRITERION = (
    ">   - sections.Criterion:\n"
    ">     `````text\n"
    ">     When: a\n"
    ">     ````\n"
    ">     ```\n"
    ">     x\n"
    ">     ```\n"
    ">     ````\n"
    ">     Then: b\n"
    ">     `````\n"
)


def test_write_a_block_is_fenced_by_its_content(working):
    # a value holding fences of three and four backticks goes into a block fenced by
    # five, read back whole; the tasks block, with no fence inside, keeps three (case 444.2)
    showing = SHOWING.replace(
        ">   - sections.Criterion:\n>     ```text\n>     When: a\n>     Then: b\n>     ```\n",
        FENCED_CRITERION,
    )
    assert showing != SHOWING
    assert stop(working, ACK, showing, ACK) == (0, "")
    plan = cases_text(working)
    assert "\n`````then\n" in plan and "\n```tasks\n" in plan
    lines = split_cases(plan)["7"]
    criterion = "When: a\n````\n```\nx\n```\n````\nThen: b"
    (text,) = ratified.tagged_blocks(lines, "then")
    assert yaml.safe_load(text)["create"][0]["sections"] == {"Criterion": criterion}
    block, errors = then_blocks(lines)
    assert errors == [] and block["create"][0]["sections"] == {"Criterion": criterion}
    assert len("\n".join(ratified.tagged_blocks(lines, "tasks")).splitlines()) == 4


def test_write_a_second_showing_replaces_the_section_and_keeps_the_prose(working):
    stop(working, ACK, SHOWING, ACK)
    again = SHOWING.replace("> **context:**\n> Контекст.\n\n> **problem:**\n> Проблема.\n\n", "")
    again = again.replace("The file is written.", "The file is written once.")
    assert stop(working, ACK, SHOWING, ACK, again, ACK) == (0, "")
    plan = cases_text(working)
    assert plan.count("## Case 7 —") == 1
    sections = materialize.quoted_sections(split_cases(plan)["7"], ratified.SPEC_SECTIONS)
    assert sections["then"].startswith("The file is written once.")
    assert sections["context"] == "Контекст."  # a re-showing leaves it out; the plan keeps it


def test_write_a_later_diff_fence_naming_the_case_does_not_stop_its_write(working):
    # a fence tagged `DIFF` is not read; the Case shown whole before it is written (case 441.8)
    diff = "```DIFF\nCase 7 · context\n- old\n+ new\n```\n"
    assert stop(working, ACK, SHOWING, diff, ACK) == (0, "")
    assert "## Case 7 — пример" in cases_text(working)


# --- the approved Spec (case 441.6) ------------------------------------------------------

STAMP = "<!-- approved 15:20:00 · session 44c1aae1 -->"
SPEC_CASE_7 = """## Case 7 — example

> **context:**
> The context.

> **problem:**
> The problem.

> **then:**
> The old result.

```tasks
- [x] update `rule-x` — one `replace` pair
- [x] `guppi/x.py` — the code
- [ ] read `estimate-x-works`
```
"""


def approved_spec(project, text):
    spec = project / "vault" / "raw" / TODAY.isoformat() / "1501" / "spec.md"
    spec.parent.mkdir(parents=True, exist_ok=True)
    spec.write_text(text, encoding="utf-8")
    return spec


def test_write_approved_spec_a_section_replaced_from_the_stored_answer(working):
    spec = approved_spec(working, f"{STAMP}\n\n# Spec\n\n{SPEC_CASE_7}\n## Case 8 — other\n")
    showing = SHOWING.replace("one `replace` pair", "the `replace` pair")
    assert stop(working, ACK, showing, ACK) == (0, "")
    text = spec.read_text(encoding="utf-8")
    assert text.count("## Case 7 —") == 1 and "## Case 8 — other" in text
    sections = materialize.quoted_sections(split_cases(text)["7"], ratified.SPEC_SECTIONS)
    assert sections["then"].startswith("The file is written.")
    assert sections["context"] == "Контекст."  # the stored answer, not the held prose
    tasks = "\n".join(ratified.tagged_blocks(split_cases(text)["7"], "tasks")).splitlines()
    assert tasks == [
        "- [ ] update `rule-x` — the `replace` pair",  # changed: unticked
        "- [ ] create `estimate-x-works`",
        "- [x] `guppi/x.py` — the code",  # unchanged: its box kept
        "- [ ] read `estimate-x-works`",
    ]
    assert "## Case 7 —" in cases_text(working) and plan_holds_no_case(working)


def test_write_approved_spec_every_section_of_the_case_replaced(working):
    twice = f"{STAMP}\n\n# Spec\n\n{SPEC_CASE_7}\n---\n\n{STAMP}\n\n# Spec\n\n{SPEC_CASE_7}"
    spec = approved_spec(working, twice)
    assert stop(working, ACK, SHOWING, ACK) == (0, "")
    text = spec.read_text(encoding="utf-8")
    assert text.count("## Case 7 —") == 2 and "The old result." not in text
    assert text.count("The file is written.") == 2


def test_write_approved_spec_a_new_case_placed_before_the_deferred_of_the_last_document(working):
    first = f"{STAMP}\n\n# Spec\n\n## Case 5 — first\n\n## Deferred\n\n## Case 6 — later\n"
    spec = approved_spec(
        working, f"{first}\n---\n\n{STAMP}\n\n# Spec\n\n## Case 5 — first\n\n## Deferred\n"
    )
    assert stop(working, ACK, SHOWING, ACK) == (0, "")
    text = spec.read_text(encoding="utf-8")
    last = text.rsplit(STAMP, 1)[1]
    assert text.count("## Case 7 —") == 1 and "## Case 7 —" in last
    assert last.index("## Case 7 —") < last.index("## Deferred")


def test_write_approved_spec_a_refused_showing_writes_nothing_there(working):
    spec = approved_spec(working, f"{STAMP}\n\n# Spec\n\n{SPEC_CASE_7}")
    build(working, SHOWING)
    retyped = SHOWING.replace("The file is written.", "The file is written twice.")
    code, _ = stop(working, ACK, retyped, ACK, built=False)
    assert code == 2 and "The old result." in spec.read_text(encoding="utf-8")
    assert "Case 7" not in cases_text(working)  # nothing in either file


def test_write_approved_spec_none_standing_none_written(working):
    assert stop(working, ACK, SHOWING, ACK) == (0, "")
    assert not (working / "vault" / "raw" / TODAY.isoformat() / "1501" / "spec.md").exists()


def test_write_approved_spec_a_parents_prose_from_the_store_when_shown_translated(working):
    parent = (
        "## Case 9 — родитель\n\n> **context:**\n> Общий контекст.\n\n> **problem:**\n> Вопрос.\n\n"
    )
    sub = (
        SHOWING.replace("## Case 7 — пример", "### Case 9.1 — ребёнок")
        .replace("case 7", "case 9.1")
        .replace("> **context:**\n> Контекст.\n\n> **problem:**\n> Проблема.\n\n", "")
    )
    spec = approved_spec(
        working, f"{STAMP}\n\n# Spec\n\n## Case 9 — parent\n\n### Case 9.1 — child\n"
    )
    build(working, parent + sub)
    translated = parent.replace("Общий контекст.", "The shared context.") + sub
    ack = ACK.replace("case 7", "case 9.1")
    assert stop(working, ack, translated, ack, built=False) == (0, "")
    for path in (cases_of(working), spec):
        text = path.read_text(encoding="utf-8")
        held = materialize.quoted_sections(split_cases(text)["9"], ratified.SPEC_SECTIONS)
        assert held["context"] == "Общий контекст.", path


# --- the removal of a superseded Case (case 441.7) ---------------------------------------

OLD_CASES = "## Case 5 — old\n\n> **then:**\n> Old.\n\n### Case 5.1 — old part\n\n> **then:**\n> Part.\n\n### Case 5.2 — other part\n\n> **then:**\n> Other.\n\n"
ACK_SUPERSEDES = ACK.replace("{ref:rule-x}\n", "{ref:rule-x}{supersedes:case 5}\n", 1)


def seed_old(project, text=OLD_CASES, in_plan=False):
    """Earlier Cases in the Cases file beside the plan file, or, with `in_plan`, in an older
    plan file that holds them itself (case 1087.10); and in `spec.md`."""
    if in_plan:
        plan_of(project).write_text(f"# Spec\n\n{text}", encoding="utf-8")
    else:
        cases_of(project).write_text(text, encoding="utf-8")
    return approved_spec(project, f"{STAMP}\n\n# Spec\n\n{text}")


def test_superseded_a_case_and_its_sub_cases_leave_the_cases_file_and_the_spec(working):
    spec = seed_old(working)
    assert stop(working, ACK_SUPERSEDES, SHOWING, ACK_SUPERSEDES) == (0, "")
    for path in (cases_of(working), spec):
        text = path.read_text(encoding="utf-8")
        assert "Case 5" not in text and "## Case 7 —" in text, path
        assert "\n\n\n" not in text
    assert plan_holds_no_case(working)
    assert copies(working) == []  # no copy to remove it from (case 445.3)


def test_superseded_a_case_leaves_an_older_plan_file_that_holds_it(working):
    """A plan file written before its Cases file stood holds the Case itself (case 1087.10)."""
    spec = seed_old(working, in_plan=True)
    assert stop(working, ACK_SUPERSEDES, SHOWING, ACK_SUPERSEDES) == (0, "")
    plan = plan_of(working).read_text(encoding="utf-8")
    assert "## Case 5" not in plan and "### Case 5." not in plan
    for path in (cases_of(working), spec):
        text = path.read_text(encoding="utf-8")
        assert "Case 5" not in text and "## Case 7 —" in text, path


def test_superseded_a_sub_case_leaves_alone(working):
    seed_old(working)
    ack = ACK.replace("{ref:rule-x}\n", "{ref:rule-x}{supersedes:case 5.1}\n", 1)
    assert stop(working, ack, SHOWING, ack) == (0, "")
    text = cases_text(working)
    assert "### Case 5.1" not in text and "## Case 5 — old" in text and "### Case 5.2" in text


def session_ledger(project, *lines):
    path = project / "vault" / "raw" / TODAY.isoformat() / "1501" / "ledger.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(f"- 15:20:00 {line}\n" for line in lines), encoding="utf-8")


SUB_LINES = (
    "decision[case 5.1][update][rule-a]{ref:rule-a}",
    "decision[case 5.2][update][rule-b]{ref:rule-b}",
)
ACK_5_1 = ACK.replace("{ref:rule-x}\n", "{ref:rule-x}{supersedes:case 5.1}\n", 1)


def test_superseded_the_last_sub_case_of_a_parent_takes_the_parent_with_it(working):
    """The ledger retired 5.2, the reply retires 5.1, the last sub-case of 5
    with a decision line, so 5 leaves the plan and `spec.md` (case 722.2)."""
    spec = seed_old(working)
    session_ledger(
        working, *SUB_LINES, "decision[case 6][update][rule-c]{ref:rule-c}{supersedes:case 5.2}"
    )
    assert stop(working, ACK_5_1, SHOWING, ACK_5_1) == (0, "")
    for path in (cases_of(working), spec):
        text = path.read_text(encoding="utf-8")
        assert "Case 5" not in text and "## Case 7 —" in text, path


def test_superseded_a_sub_case_with_a_decision_line_left_keeps_the_parent(working):
    seed_old(working)
    session_ledger(working, *SUB_LINES)
    assert stop(working, ACK_5_1, SHOWING, ACK_5_1) == (0, "")
    text = cases_text(working)
    assert "### Case 5.1" not in text and "## Case 5 — old" in text and "### Case 5.2" in text


def test_superseded_a_parent_with_a_line_of_its_own_stays(working):
    spec = seed_old(working)
    session_ledger(
        working,
        "decision[case 5][create][rule-p]{ref:rule-p}",
        *SUB_LINES,
        "decision[case 6][update][rule-c]{ref:rule-c}{supersedes:case 5.2}",
    )
    assert stop(working, ACK_5_1, SHOWING, ACK_5_1) == (0, "")
    for path in (cases_of(working), spec):
        text = path.read_text(encoding="utf-8")
        assert "## Case 5 — old" in text and "### Case 5.1" not in text, path


def test_superseded_a_section_under_deferred_leaves(working):
    seed_old(working, "## Deferred\n\n## Case 5 — deferred\n\n```then\ndefer: []\n```\n")
    assert stop(working, ACK_SUPERSEDES, SHOWING, ACK_SUPERSEDES) == (0, "")
    assert "Case 5" not in cases_text(working)


def test_superseded_a_case_no_file_holds_is_no_refusal(working):
    assert stop(working, ACK_SUPERSEDES, SHOWING, ACK_SUPERSEDES) == (0, "")


def test_superseded_a_refused_case_removes_nothing(working):
    seed_old(working)
    code, _ = stop(working, ACK_SUPERSEDES, SHOWING, ACK_SUPERSEDES, built=False)
    assert code == 2 and "## Case 5 — old" in cases_text(working)


def short_case(case, slug, purpose="Later"):
    return (
        f"## Case {case} — отложено\n\n> **context:**\n> Контекст {case}.\n\n"
        f"> **problem:**\n> Проблема {case}.\n\n"
        f"```then\ndefer:\n  - slug: {slug}\n    type: rule\n    purpose: {purpose}\n```\n\n"
    )


def defer_line(case, slug):
    return f"- decision[case {case}][defer][{slug}]{{ref:{slug}}}\n"


def test_write_a_defer_goes_under_deferred_of_the_plan(working):
    # the hook writes a defer-only Case from the reply that shows it (case 421.1)
    reply = short_case(8, "rule-y") + "```LEDGER\n" + defer_line(8, "rule-y") + "```\n"
    assert stop(working, reply, reply) == (0, "")
    plan = cases_text(working)
    deferred = plan.split("## Deferred", 1)[1]
    assert "## Case 8 — отложено" in deferred
    lines = split_cases(plan)["8"]
    assert materialize.quoted_sections(lines, ratified.PROSE) == {
        "context": "Контекст 8.",
        "problem": "Проблема 8.",
    }
    assert ratified.tagged_blocks(lines, "then") == [
        "defer:\n  - slug: rule-y\n    type: rule\n    purpose: Later"
    ]
    assert "\n```then\n" in plan  # no fence inside, three backticks (case 444.2)
    assert plan_holds_no_case(working)  # under Deferred of the Cases file (case 1087.8)


def test_write_several_defers_and_one_beside_a_ratified_case(working):
    reply = (
        short_case(8, "rule-y")
        + short_case(9, "rule-z")
        + "```LEDGER\n"
        + LINES
        + defer_line(8, "rule-y")
        + defer_line(9, "rule-z")
        + "```\n"
    )
    assert stop(working, reply, SHOWING, reply) == (0, "")
    plan = cases_text(working)
    head, deferred = plan.split("## Deferred", 1)
    assert "## Case 7 — пример" in head
    assert deferred.index("## Case 8") < deferred.index("## Case 9")


def test_write_a_defer_shown_again_replaces_its_section(working):
    first = short_case(8, "rule-y") + "```LEDGER\n" + defer_line(8, "rule-y") + "```\n"
    stop(working, first, first)
    again = short_case(8, "rule-y", "Later, reworded") + "```LEDGER\n" + defer_line(8, "rule-y")
    assert stop(working, again + "```\n", again + "```\n") == (0, "")
    plan = cases_text(working)
    assert plan.count("## Case 8 —") == 1 and "Later, reworded" in plan


def test_write_a_defer_once_the_spec_stands_goes_into_it(working):
    spec = working / "vault" / "raw" / TODAY.isoformat() / "1501" / "spec.md"
    spec.parent.mkdir(parents=True)
    spec.write_text("# Spec\n\n## Case 7 — done\n", encoding="utf-8")
    reply = short_case(8, "rule-y") + "```LEDGER\n" + defer_line(8, "rule-y") + "```\n"
    assert stop(working, reply, reply) == (0, "")
    assert "## Case 8" in spec.read_text(encoding="utf-8").split("## Deferred", 1)[1]
    assert "Case 8" not in cases_text(working)


def test_write_a_defer_not_shown_or_without_its_item_is_refused(working):
    # a reply with no short form takes the path of a built Case (case 879.1)
    bare = "```LEDGER\n" + defer_line(8, "rule-y") + "```\n"
    code, err = stop(working, bare, bare)
    assert code == 2 and "case 8: not built and checked by case-guppi — dispatch it" in err
    other = short_case(8, "rule-other") + bare
    code, err = stop(working, other, other)
    assert code == 2 and "no defer item with slug, type and purpose for rule-y" in err
    assert "Case 8" not in cases_text(working)


# --- a built Case made only of put-offs (case 879) ---------------------------------------

BUILT_DEFER = """## Case 7 — отложено целиком

> **context:**
> Контекст.

> **problem:**
> Проблема.

> **recommend:**
> Совет.

> **given:**
> `rule-x` — the rule.

> **when:**
> The person puts `rule-x` off.

> **then:**
> The put-off stands.

> **tasks:**
> - [ ] defer `rule-x`
>   - type: `rule`
>   - purpose: `Later`

> **ratification:**
> ```
> - decision[case 7][defer][rule-x]{ref:rule-x}
> ```

---

Ratify?
"""

DEFER_LINES = "- decision[case 7][defer][rule-x]{ref:rule-x}\n"
ACK_DEFER = f"```LEDGER\n{DEFER_LINES}```\n\n## Case 7 — ratified\n\n**Changes:** the put-off.\n"


def test_write_built_defer_case_is_copied_from_its_file(working):
    assert stop(working, ACK_DEFER, BUILT_DEFER, ACK_DEFER) == (0, "")
    plan = cases_text(working)
    assert "## Deferred" not in plan and "## Case 7 — отложено целиком" in plan
    lines = split_cases(plan)["7"]
    sections = materialize.quoted_sections(lines, ratified.SPEC_SECTIONS)
    assert list(sections) == ["context", "problem", "recommend", "given", "when", "then"]
    block, errors = then_blocks(lines)
    assert errors == [] and block == {
        "defer": [{"slug": "rule-x", "type": "rule", "purpose": "Later"}]
    }
    assert ratified.tagged_blocks(lines, "tasks") == ["- [ ] defer `rule-x`"]
    assert plan_holds_no_case(working)  # into the Cases file (case 1087.9)


def test_write_built_defer_case_with_no_store_is_refused(working):
    code, err = stop(working, ACK_DEFER, BUILT_DEFER, ACK_DEFER, built=False)
    assert code == 2 and "case 7: not built and checked by case-guppi" in err
    assert "Case 7" not in cases_text(working)


def test_superseded_by_a_built_defer_case_leaves_the_plan(working):
    seed_old(working)
    ack = ACK_DEFER.replace("{ref:rule-x}\n", "{ref:rule-x}{supersedes:case 5}\n", 1)
    assert stop(working, ack, BUILT_DEFER, ack) == (0, "")
    text = cases_text(working)
    assert "Case 5" not in text and "## Case 7 —" in text


def test_write_built_defer_case_beside_a_short_form_keeps_the_short_one_under_deferred(working):
    reply = (
        short_case(8, "rule-y") + "```LEDGER\n" + DEFER_LINES + defer_line(8, "rule-y") + "```\n"
    )
    assert stop(working, reply, BUILT_DEFER, reply) == (0, "")
    head, deferred = cases_text(working).split("## Deferred", 1)
    assert "## Case 7 — отложено целиком" in head and "Case 7" not in deferred
    assert "## Case 8 — отложено" in deferred


def test_changed_file_built_defer_case_changed_after_the_store_writes_nothing(working):
    build(working, BUILT_DEFER)
    path = file_of_7(working, BUILT_DEFER.replace("The put-off stands.", "Changed."))
    code, err = stop(working, ACK_DEFER, BUILT_DEFER, ACK_DEFER, built=False)
    assert code == 2 and f"{path} differs from the text the check stored" in err
    assert "Case 7" not in cases_text(working)


def test_checks_the_written_case_built_defer_a_finding_exits_2(working):
    out = BUILT_DEFER.replace("The put-off stands.", "The file `guppi/y.py` is written.")
    code, err = stop(working, ACK_DEFER, out, ACK_DEFER)
    assert code == 2 and "case 7: guppi/y.py is not named in its given" in err


def test_write_no_plan_file_in_the_event_log_is_refused(working):
    log = working / "vault" / "raw" / TODAY.isoformat() / "event_log.md"
    log.write_text(
        "- 15:01:00 44c1aae1 session-start startup\n- 15:01:30 44c1aae1 hi\n", encoding="utf-8"
    )
    code, err = stop(working, ACK, SHOWING, ACK)
    assert code == 2 and "no plan file of this session" in err


# --- the sending of the file of a Case (case 452.3) --------------------------------------


def test_write_a_case_sent_after_its_store_with_no_showing_is_written(working):
    build(working, SHOWING)
    assert stop(working, ACK, "Nothing shown.", ACK, built=False, sent=["7"]) == (0, "")
    assert "## Case 7 — пример" in cases_text(working)


def test_write_a_showing_of_the_ratification_alone_is_compared(working):
    build(working, SHOWING)
    short = "## Case 7 — пример\n\nКоротко.\n\n" + SHOWING[SHOWING.index("> **ratification:**") :]
    assert stop(working, ACK, short, ACK, built=False) == (0, "")
    differs = short.replace("{ref:rule-x}", "{ref:rule-y}", 1)
    cases_of(working).unlink(missing_ok=True)
    code, err = stop(working, ACK, differs, ACK, built=False)
    assert code == 2 and "case 7: its ratification differ" in err


def test_write_no_sending_is_refused_and_nothing_is_written(working):
    code, err = stop(working, ACK, SHOWING, ACK, sent=[])
    assert code == 2 and "case 7: no SendUserFile call on" in err
    assert str(case_path(working, "7")) in err
    assert "Case 7" not in cases_text(working)


def test_write_a_sending_older_than_the_store_is_refused(working):
    code, err = stop(working, ACK, SHOWING, ACK, sent_at="2026-09-09T15:19:59.000Z")
    assert code == 2 and "case 7: no SendUserFile call on" in err and STORED in err
    assert "Case 7" not in cases_text(working)


def test_write_a_store_that_holds_no_time_is_refused(working):
    # an old store holds no time; no sending can follow it (before case 452.1)
    build(working, SHOWING)
    path = casecheck.store_of(plan_of(working))
    data = json.loads(path.read_text(encoding="utf-8"))
    del data["7"]["stored"]
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    code, err = stop(working, ACK, SHOWING, ACK, built=False)
    assert code == 2 and "no time held" in err


def test_write_a_sub_case_is_judged_by_the_file_of_its_parent(working):
    showing = (
        "## Case 9 — родитель\n\n> **context:**\n> Общий контекст.\n\n> **problem:**\n> Вопрос.\n\n"
        + SHOWING.replace("## Case 7 — пример", "### Case 9.1 — ребёнок")
        .replace("case 7", "case 9.1")
        .replace("> **context:**\n> Контекст.\n\n> **problem:**\n> Проблема.\n\n", "")
    )
    ack = ACK.replace("case 7", "case 9.1")
    assert case_path(working, "9.1").name == "case-9.md"
    assert stop(working, ack, showing, ack, sent=["9"]) == (0, "")
    cases_of(working).unlink(missing_ok=True)
    other = case_path(working, "9").with_name("case-9.1.md")  # a file of the sub-case's own
    code, err = stop(working, ack, showing, ack, sent=[other])
    assert code == 2 and "case 9.1: no SendUserFile call on" in err
    assert "Case 9.1" not in cases_text(working)


def test_write_a_sub_case_shown_only_in_the_list_of_its_parent_is_written(working):
    # one ratification under the heading of the top-level Case (case 561.10)
    parent = (
        "## Case 9 — родитель\n\n> **context:**\n> Общий контекст.\n\n> **problem:**\n> Вопрос.\n\n"
    )
    sub = (
        SHOWING.replace("## Case 7 — пример", "### Case 9.1 — ребёнок")
        .replace("case 7", "case 9.1")
        .replace("> **context:**\n> Контекст.\n\n> **problem:**\n> Проблема.\n\n", "")
    )
    build(working, parent + sub)
    fence = "".join(f"> {line}\n" for line in LINES.replace("case 7", "case 9.1").splitlines())
    listed = (
        "## Case 9 — родитель\n\n- 9.1 — ребёнок: готово, когда X работает.\n\n"
        f"> **ratification:**\n> ```\n{fence}> ```\n"
    )
    ack = ACK.replace("case 7", "case 9.1")
    assert stop(working, ack, listed, ack, built=False, sent=["9"]) == (0, "")
    assert "### Case 9.1" in cases_text(working)
    cases_of(working).unlink(missing_ok=True)
    differs = listed.replace("{ref:rule-x}", "{ref:rule-y}", 1)
    code, err = stop(working, ack, differs, ack, built=False, sent=["9"])
    assert code == 2 and "case 9.1: its ratification differ" in err
    assert "Case 9.1" not in cases_text(working)


def test_write_a_sub_point_off_the_form_is_refused_and_nothing_is_written(working):
    broken = SHOWING.replace("  - kind: `QA`", "  - kind: QA")
    code, err = stop(working, ACK, broken, ACK)
    assert code == 2 and "`kind`: the value is not one code span" in err
    assert "Case 7" not in cases_text(working)


def test_write_a_foreign_key_of_an_update_or_a_delete_is_refused(working):
    # `replace old` and `replace new` under an `update` are no keys of the item (case 436.1)
    wrong = SHOWING.replace("  - old: ``", "  - replace old: ``").replace(
        "  - new: `the new text`", "  - replace new: `the new text`"
    )
    code, err = stop(working, ACK, wrong, ACK)
    assert code == 2 and "`replace old`: not a key of update rule-x" in err
    assert "Case 7" not in cases_text(working)


def test_read_a_drop_under_an_update_is_a_list_of_section_names(working):
    # `drop` names the sections an `update` removes (case 931)
    tasks = "- [ ] update `rule-x`\n  - drop: `[How it works]`\n"
    _, block, errors = ratified.read_tasks(tasks, ratified.key_judge(working, set()))
    assert errors == [] and block["update"][0]["drop"] == ["How it works"]


def test_read_an_old_under_a_delete_is_refused(working):
    # a `delete` takes `slug`, `impact` and `change` only (case 436.1)
    tasks = "- [ ] delete `rule-x`\n  - impact: `none`\n  - old: `a`\n"
    _, _, errors = ratified.read_tasks(tasks, ratified.key_judge(working, set()))
    assert errors == ["`old`: not a key of delete rule-x"]


def test_write_the_keys_of_a_create_are_judged_by_its_schema(working, tmp_path):
    schema = working / "vault" / "wiki" / "estimates" / "schema.yaml"
    schema.parent.mkdir(parents=True)
    fields = "properties:\n  required: [type, purpose, method]\n  optional: [kind, tags]\n"
    schema.write_text(fields, encoding="utf-8")
    assert stop(working, ACK, SHOWING, ACK) == (0, "")  # the fields of the schema pass
    wrong = SHOWING.replace("  - kind: `QA`", "  - flavour: `QA`")
    code, err = stop(working, ACK, wrong, ACK)
    assert code == 2 and "`flavour`: not a key of create estimate-x-works" in err
    judge = ratified.key_judge(working, {"estimates"})  # a schema the session changes
    assert judge("create", "estimate-x-works") is None
    assert judge("update", "rule-x") == {
        "slug",
        "set",
        "sections",
        "replace",
        "reword",
        "change",
        "rename",
        "drop",
    }


def test_write_a_foreign_key_of_a_defer_is_refused(working):
    # (case 436.3)
    schema = working / "vault" / "wiki" / "rules" / "schema.yaml"
    schema.write_text("properties:\n  required: [type, purpose]\n", encoding="utf-8")
    case = short_case("9", "rule-later").replace(
        "    purpose: Later\n", "    purpose: Later\n    old: x\n"
    )
    code, err = stop(working, f"```LEDGER\n{defer_line('9', 'rule-later')}```\n\n{case}")
    assert code == 2 and "`old`: not a key of defer rule-later" in err
    assert "Case 9" not in cases_text(working)


@pytest.mark.parametrize("purpose", ["a ## b", "a\t# b"])
def test_write_a_defer_whose_then_block_holds_a_comment_is_refused(working, purpose):
    # YAML cuts the value of `a ## b` at the comment; PyYAML refuses the block of `a\t# b`
    # (cases 521.1, 526)
    reply = short_case(8, "rule-y", purpose) + "```LEDGER\n" + defer_line(8, "rule-y") + "```\n"
    code, err = stop(working, reply, reply)
    assert code == 2 and "case 8: the fence tagged then holds a YAML comment" in err
    assert "put the value in quotes" in err
    assert "Case 8" not in cases_text(working)


@pytest.mark.parametrize("purpose", ["'a ## b'", '"a ## b"', "|\n      a\n      ## b"])
def test_write_a_defer_with_a_hash_in_quotes_or_a_block_is_written(working, purpose):
    # a `#` inside a quoted value or a `|` block is text, not a comment (case 521.1)
    reply = short_case(8, "rule-y", purpose) + "```LEDGER\n" + defer_line(8, "rule-y") + "```\n"
    assert stop(working, reply, reply) == (0, "")
    assert "## b" in cases_text(working).split("## Deferred", 1)[1]


# --- a short defer of a Lesson or a Decision page is refused (case 865) ----------------------
# `estimate-spec-write-writes-a-defer`


def record_error(case, slug):
    return f"case {case}: defer {slug}: {materialize.DEFER_OF_A_RECORD}"


def plan_text(working):
    return cases_text(working)


@pytest.mark.parametrize(
    "slug, kind, folder",
    [("decision-case-3", "decision", "decisions"), ("lesson-gone", "lesson", None)],
)
def test_write_a_short_defer_of_a_lesson_or_a_decision_page_is_refused(working, slug, kind, folder):
    if folder:
        path = working / "vault" / "wiki" / folder / f"{slug}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"---\ntype: {kind}\n---\n", encoding="utf-8", newline="\n")
    before = plan_text(working)
    case = short_case(8, slug).replace("type: rule", f"type: {kind}")
    reply = case + "```LEDGER\n" + defer_line(8, slug) + "```\n"
    code, err = stop(working, reply, reply)
    assert code == 2 and record_error(8, slug) in err
    assert plan_text(working) == before


def test_write_a_short_defer_of_an_entity_beside_a_refused_one_is_written(working):
    reply = (
        short_case(8, "decision-case-3").replace("type: rule", "type: decision")
        + short_case(9, "entity-z").replace("type: rule", "type: entity")
        + "```LEDGER\n"
        + defer_line(8, "decision-case-3")
        + defer_line(9, "entity-z")
        + "```\n"
    )
    code, err = stop(working, reply, reply)
    assert code == 2 and record_error(8, "decision-case-3") in err
    deferred = cases_text(working).split("## Deferred", 1)[1]
    assert "## Case 9 —" in deferred and "## Case 8 —" not in deferred


def test_the_plan_hook_judges_a_defer_of_a_record_by_the_one_shared_predicate():
    # CLAUDE.md, one judgment (case 865)
    assert ratified.defers_a_record is materialize.defers_a_record
    assert ratified.DEFER_OF_A_RECORD is materialize.DEFER_OF_A_RECORD


# --- a tag line declares a new tag (case 702) ------------------------------------------------
# `estimate-spec-write-reads-a-new-tag`

TAG_LINES = (
    ">   - change: `the text changed (case 7)`\n"
    "> - [ ] tag `orchestration`\n"
    ">   - meaning: `the order of the main agent`\n"
    ">   - aliases: `оркестровка`\n"
    "> - [ ] tag `drops`\n"
    ">   - meaning: `a dropped Case`\n"
    ">   - aliases: `отказ`\n"
)


def with_tags(lines=TAG_LINES):
    return SHOWING.replace(">   - change: `the text changed (case 7)`\n", lines)


def test_tag_two_tag_lines_write_two_entries_of_new_tags_and_no_task(working):
    assert stop(working, ACK, with_tags(), ACK) == (0, "")
    plan = cases_text(working)
    then = yaml.safe_load(plan.split("```then\n", 1)[1].split("\n```", 1)[0])
    assert then["new_tags"] == [
        {
            "tag": "orchestration",
            "meaning": "the order of the main agent",
            "aliases": "оркестровка",
        },
        {"tag": "drops", "meaning": "a dropped Case", "aliases": "отказ"},
    ]
    assert next(iter(then)) == "new_tags" and then["update"][0]["slug"] == "rule-x"
    tasks = plan.split("```tasks\n", 1)[1].split("\n```", 1)[0]
    assert "tag `" not in tasks and "- [ ] update `rule-x`" in tasks


@pytest.mark.parametrize(
    "lines, error",
    [
        (
            TAG_LINES.replace(">   - aliases: `отказ`\n", ""),
            "tag drops: no `aliases`",
        ),
        (
            TAG_LINES.replace(
                ">   - aliases: `отказ`\n", ">   - aliases: `отказ`\n>   - kind: `x`\n"
            ),
            "`kind`: not a key of tag drops",
        ),
        (
            TAG_LINES.replace("`a dropped Case`", "a dropped Case"),
            "`meaning`: the value is not one code span",
        ),
        (
            TAG_LINES.replace(
                ">   - meaning: `a dropped Case`\n",
                ">   - meaning:\n>     ```text\n>     a dropped Case\n>     ```\n",
            ),
            "`meaning`: the value of tag drops is not one code span",
        ),
    ],
)
def test_tag_a_tag_line_off_the_form_is_refused_and_nothing_is_written(working, lines, error):
    code, err = stop(working, ACK, with_tags(lines), ACK)
    assert code == 2 and error in err
    assert "Case 7" not in cases_text(working)


def test_tag_a_sub_point_under_a_plain_task_line_is_still_refused():
    tasks = (
        "- [ ] tag `x`\n  - meaning: `m`\n  - aliases: `a`\n- [ ] `guppi/x.py`\n  - meaning: `m`\n"
    )
    _, block, errors = ratified.read_tasks(tasks)
    assert errors == ["`meaning`: a sub-point under a line that is no item"]
    assert block["new_tags"] == [{"tag": "x", "meaning": "m", "aliases": "a"}]


def test_write_the_answer_of_case_guppi_not_the_showing(working):
    # a showing that differs from the stored answer, no stored answer, or one stored
    # with findings is refused and nothing is written (case 437)
    build(working, SHOWING)
    retyped = SHOWING.replace("The file is written.", "The file is written twice.")
    code, err = stop(working, ACK, retyped, ACK, built=False)
    assert code == 2 and "case 7: its then differ from the answer of case-guppi" in err
    assert "Case 7" not in cases_text(working)
    casecheck.store_of(plan_of(working)).unlink()
    code, err = stop(working, ACK, SHOWING, ACK, built=False)
    assert code == 2 and "case 7: not built and checked by case-guppi" in err
    path = casecheck.store_of(plan_of(working))
    text = casecheck.shown_text(ratified.headings(SHOWING)["7"], split_cases(SHOWING)["7"])
    path.write_text(json.dumps({"7": {"text": text, "findings": ["case 7: x"]}}), encoding="utf-8")
    code, err = stop(working, ACK, SHOWING, ACK, built=False)
    assert code == 2 and "its check found case 7: x" in err
    assert "Case 7" not in cases_text(working)


def test_write_a_value_at_a_backtick_takes_an_outer_span_padded_by_one_space():
    """CommonMark's reading, which `code_value` shares (case 393)."""
    value = "`uv run --project .guppi guppi x` on `Stop`"
    padded = f"- [ ] create `rule-x` — the rule\n  - sections.How it works: `` {value} ``\n"
    _, block, errors = ratified.read_tasks(padded)
    assert errors == [] and block["create"][0]["sections"]["How it works"] == value
    opening = "`uv run --project .guppi guppi x` on `Stop`. It prints."
    unpadded = f"- [ ] create `rule-x` — the rule\n  - sections.How it works: ``{opening}``\n"
    _, _, errors = ratified.read_tasks(unpadded)
    assert errors == ["`sections.How it works`: the value is not one code span"]


def test_write_a_value_holding_a_backtick_unpadded_is_refused_padded_read():
    """A value that opens and closes with a code span, unpadded, would lose its edge
    backticks as CommonMark reads it; the hook refuses it with the reason (case 402)."""
    value = "`a` and `b`"
    unpadded = f"- [ ] update `rule-x` — a pair\n  - old: ``{value}``\n  - new: `x`\n"
    _, _, errors = ratified.read_tasks(unpadded)
    assert errors[0] == f"`old`: {ratified.UNPADDED}"
    inside = "- [ ] update `rule-x` — a pair\n  - old: ``the `a` text``\n  - new: `x`\n"
    _, _, errors = ratified.read_tasks(inside)
    assert errors[0] == f"`old`: {ratified.UNPADDED}"
    padded = f"- [ ] update `rule-x` — a pair\n  - old: `` {value} ``\n  - new: `x`\n"
    _, block, errors = ratified.read_tasks(padded)
    assert errors == [] and block["update"][0]["replace"] == [{"old": value, "new": "x"}]


def test_write_an_unpadded_value_refuses_the_case_whole(working):
    broken = SHOWING.replace("`` the `old` text ``", "``the `old` text``")
    code, err = stop(working, ACK, broken, ACK)
    assert code == 2 and f"`old`: {ratified.UNPADDED}" in err
    assert "Case 7" not in cases_text(working)


def test_write_nothing_outside_a_working_session_and_a_flagged_reply_writes(working, tmp_path):
    assert stop(working, ACK, SHOWING, ACK, session_id="ffffffff-0000") == (0, "")
    assert "Case 7" not in cases_text(working)
    assert stop(working, ACK, SHOWING, ACK, stop_hook_active=True) == (0, "")  # (case 644.2)
    assert "## Case 7 — пример" in cases_text(working)


def test_write_a_sub_case_brings_its_parents_prose(working):
    showing = (
        "## Case 9 — родитель\n\n> **context:**\n> Общий контекст.\n\n> **problem:**\n> Вопрос.\n\n"
        + SHOWING.replace("## Case 7 — пример", "### Case 9.1 — ребёнок")
        .replace("case 7", "case 9.1")
        .replace("> **context:**\n> Контекст.\n\n> **problem:**\n> Проблема.\n\n", "")
    )
    ack = ACK.replace("case 7", "case 9.1")
    assert stop(working, ack, showing, ack) == (0, "")
    plan = cases_text(working)
    assert plan.index("## Case 9 — родитель") < plan.index("### Case 9.1 — ребёнок")
    parent = materialize.quoted_sections(split_cases(plan)["9"], ratified.SPEC_SECTIONS)
    assert parent == {"context": "Общий контекст.", "problem": "Вопрос."}


# --- recommend in the Spec (cases 544.5, 544.10) ------------------------------------------

PARENT_9 = (
    "## Case 9 — родитель\n\n> **context:**\n> Общий контекст.\n\n> **problem:**\n> Вопрос.\n\n"
    "> **recommend:**\n> - **Which page?**\n>   - Recommended: (a).\n>   - Answer: да.\n\n"
)
SUB_9_1 = (
    SHOWING.replace("## Case 7 — пример", "### Case 9.1 — ребёнок")
    .replace("case 7", "case 9.1")
    .replace("> **context:**\n> Контекст.\n\n> **problem:**\n> Проблема.\n\n", "")
)
ACK_9_1 = ACK.replace("case 7", "case 9.1")
PARENT_RECOMMEND = "- **Which page?**\n  - Recommended: (a).\n  - Answer: да."


def recommends(path):
    text = path.read_text(encoding="utf-8")
    return {
        case: materialize.quoted_sections(split_cases(text)[case], ("recommend",)).get("recommend")
        for case in ("9", "9.1")
    }


def test_write_a_sub_case_keeps_its_own_recommend_and_the_parents_from_the_store(working):
    build(working, PARENT_9 + SUB_9_1)
    translated = PARENT_9.replace("Answer: да.", "Answer: yes.") + SUB_9_1
    assert stop(working, ACK_9_1, translated, ACK_9_1, built=False) == (0, "")
    assert recommends(cases_of(working)) == {"9": PARENT_RECOMMEND, "9.1": "Совет."}


def test_write_approved_spec_holds_recommend(working):
    spec = approved_spec(working, f"{STAMP}\n\n# Spec\n\n{SPEC_CASE_7}")
    assert stop(working, ACK, SHOWING, ACK) == (0, "")
    held = materialize.quoted_sections(
        split_cases(spec.read_text(encoding="utf-8"))["7"], ratified.SPEC_SECTIONS
    )
    assert held["recommend"] == "Совет."


def test_write_approved_spec_a_parents_recommend_from_its_stored_answer(working):
    spec = approved_spec(
        working, f"{STAMP}\n\n# Spec\n\n## Case 9 — parent\n\n### Case 9.1 — child\n"
    )
    build(working, PARENT_9 + SUB_9_1)
    translated = PARENT_9.replace("Answer: да.", "Answer: yes.") + SUB_9_1
    assert stop(working, ACK_9_1, translated, ACK_9_1, built=False) == (0, "")
    for path in (cases_of(working), spec):
        assert recommends(path) == {"9": PARENT_RECOMMEND, "9.1": "Совет."}, path


# --- the check after the write (case 414.1) --------------------------------------------

OUT_OF_FRAME = SHOWING.replace("The file is written.", "The file `guppi/y.py` is written.")


def test_checks_the_written_case_a_finding_exits_2_and_the_case_stays(working):
    code, err = stop(working, ACK, OUT_OF_FRAME, ACK)
    assert code == 2
    assert err.startswith("ratified: ") and "case 7: guppi/y.py is not named in its given" in err
    assert "## Case 7 — пример" in cases_text(working)  # it stays (case 1087.5)
    assert plan_holds_no_case(working)


def test_checks_the_written_case_a_clean_one_exits_0_on_the_lines_of_the_reply(working):
    # no `ledger.md` yet: the ledger hook runs beside this one; the reply's lines count
    assert not (working / "vault" / "raw" / TODAY.isoformat() / "1501" / "ledger.md").exists()
    assert stop(working, ACK, SHOWING, ACK) == (0, "")


def test_checks_the_written_case_a_line_both_in_the_ledger_and_the_reply_counts_once(working):
    ledger = working / "vault" / "raw" / TODAY.isoformat() / "1501" / "ledger.md"
    ledger.parent.mkdir(parents=True)
    ledger.write_text("".join(f"- 15:20:00 {line[2:]}\n" for line in LINES.splitlines()))
    assert stop(working, ACK, SHOWING, ACK) == (0, "")


def test_checks_the_written_case_a_finding_of_another_case_is_not_reported(working):
    other = (
        OUT_OF_FRAME.replace("## Case 7 — пример", "## Case 8 — другой")
        .replace("case 7", "case 8")
        .replace("old: `` the `old` text ``", "old: `Prevents x:`")  # its own anchor
    )
    stop(working, ACK.replace("case 7", "case 8"), other, ACK.replace("case 7", "case 8"))
    assert stop(working, ACK, SHOWING, ACK) == (0, "")


def test_checks_the_written_case_a_flagged_reply_checks_it(working):
    code, err = stop(working, ACK, OUT_OF_FRAME, ACK, stop_hook_active=True)  # (case 644.3)
    assert code == 2 and "case 7: guppi/y.py is not named in its given" in err


# --- a file changed after its check (case 645.5) -----------------------------------------


def file_of_7(project, text):
    path = case_path(project, "7")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def test_changed_file_equal_to_the_store_is_written(working):
    build(working, SHOWING)
    file_of_7(working, casecheck.shown_text("## Case 7 — пример", split_cases(SHOWING)["7"]))
    assert stop(working, ACK, SHOWING, ACK, built=False) == (0, "")
    assert "## Case 7 — пример" in cases_text(working)


def test_changed_file_changed_after_the_store_writes_nothing(working):
    build(working, SHOWING)
    path = file_of_7(working, SHOWING.replace("The file is written.", "Changed."))
    code, err = stop(working, ACK, SHOWING, ACK, built=False)
    assert code == 2 and f"{path} differs from the text the check stored" in err
    assert "Case 7" not in cases_text(working)


# --- the reply that answers a refusal (cases 644.1, 644.8) ------------------------------


def test_answers_a_refusal_a_repeat_on_a_flagged_reply_writes_the_case(working):
    spec = approved_spec(working, f"{STAMP}\n\n# Spec\n\n## Case 5 — first\n")
    code, err = stop(working, ACK, SHOWING, ACK, sent=set())
    assert code == 2 and "Case 7" not in cases_text(working)
    told = [refusal_record(err.strip())]
    assert stop(working, ACK, SHOWING, ACK, extra=told, stop_hook_active=True) == (0, "")
    for path in (cases_of(working), spec):
        assert "## Case 7 — пример" in path.read_text(encoding="utf-8"), path
    assert plan_holds_no_case(working)


def test_answers_a_refusal_under_a_numbered_bracket_tells_it_once(working):
    # the refusal is found by `ratified:` after the bracket, whatever it holds (case 1035.1)
    approved_spec(working, f"{STAMP}\n\n# Spec\n\n## Case 5 — first\n")
    code, err = stop(working, ACK, SHOWING, ACK, sent=set())
    assert code == 2 and err.startswith("ratified:")
    told = [refusal_record(err.strip(), command="command hook 2")]
    assert stop(working, ACK, SHOWING, ACK, extra=told, stop_hook_active=True) == (0, "")


def test_answers_a_refusal_a_flagged_reply_removes_a_superseded_case(working):
    spec = seed_old(working)
    assert stop(working, ACK_SUPERSEDES, SHOWING, ACK_SUPERSEDES, stop_hook_active=True) == (0, "")
    for path in (cases_of(working), spec):
        assert "Case 5" not in path.read_text(encoding="utf-8"), path


def test_write_approved_spec_a_flagged_reply_writes_into_it(working):
    spec = approved_spec(working, f"{STAMP}\n\n# Spec\n\n{SPEC_CASE_7}")
    assert stop(working, ACK, SHOWING, ACK, stop_hook_active=True) == (0, "")  # (case 644.5)
    assert "The file is written." in spec.read_text(encoding="utf-8")


def test_superseded_a_flagged_reply_removes_the_case(working):
    seed_old(working)  # (case 644.6)
    assert stop(working, ACK_SUPERSEDES, SHOWING, ACK_SUPERSEDES, stop_hook_active=True) == (0, "")
    assert "Case 5" not in cases_text(working)


def test_write_a_defer_refused_then_fixed_on_a_flagged_reply_is_written(working):
    bare = "```LEDGER\n" + defer_line(8, "rule-y") + "```\n"  # (case 644.4)
    code, err = stop(working, bare, bare)
    assert code == 2
    fixed = short_case(8, "rule-y") + bare
    told = [refusal_record(err.strip())]
    assert stop(working, fixed, fixed, extra=told, stop_hook_active=True) == (0, "")
    assert "## Case 8" in cases_text(working).split("## Deferred", 1)[1]


OTHER_8 = (
    SHOWING.replace("## Case 7 — пример", "## Case 8 — другой")
    .replace("case 7", "case 8")
    .replace("old: `` the `old` text ``", "old: `Prevents x:`")
)
ACK_BOTH = "```LEDGER\n" + LINES + LINES.replace("case 7", "case 8") + "```\n"


def test_tells_each_reason_once_a_reason_told_in_the_stretch_is_silent(working):
    code, err = stop(working, ACK, SHOWING, ACK, sent=set())
    assert code == 2 and "case 7: no SendUserFile" in err
    told = [refusal_record(err.strip())]
    assert stop(working, ACK, SHOWING, ACK, sent=set(), extra=told) == (0, "")
    assert stop(working, ACK, SHOWING, ACK, sent=set(), extra=told, stop_hook_active=True) == (
        0,
        "",
    )


def test_tells_each_reason_once_a_new_reason_beside_a_told_one_is_told_alone(working):
    _, err = stop(working, ACK, SHOWING, ACK, sent=set())
    told = [refusal_record(err.strip())]
    code, err = stop(working, ACK_BOTH, SHOWING, OTHER_8, ACK_BOTH, sent=set(), extra=told)
    assert code == 2 and "case 8: no SendUserFile" in err and "case 7" not in err


def test_tells_each_reason_once_no_readable_transcript_with_the_flag_is_silent(
    working, monkeypatch
):
    monkeypatch.setattr(ratified, "own_refusals", lambda payload, command: None)
    assert stop(working, ACK, SHOWING, ACK, sent=set(), stop_hook_active=True) == (0, "")
    code, _ = stop(working, ACK, SHOWING, ACK, sent=set())  # no flag: told
    assert code == 2


def test_tells_each_reason_once_a_reason_told_before_the_persons_message_is_told_again(working):
    _, err = stop(working, ACK, SHOWING, ACK, sent=set())
    earlier = [refusal_record(err.strip()), person_record()]
    code, again = stop(working, ACK, SHOWING, ACK, sent=set(), extra=earlier)
    assert code == 2 and again == err


# --- the guard on the plan (case 445.1): `estimate-spec-reconcile-refuses-an-edit-of-the-plan`


@pytest.mark.parametrize("tool", ["Edit", "MultiEdit"])
def test_guard_an_edit_of_the_plan_is_refused(working, tool):
    code, err = guard(working, tool, plan_of(working))
    assert code == 2
    assert err.startswith("ratified: ") and "rule-spec-reconcile" in err
    assert err.count("\n") == 1


def test_guard_a_write_of_an_existing_plan_is_refused(working):
    code, err = guard(working, "Write", plan_of(working), "# Spec — again\n")
    assert code == 2 and "is the plan of the session" in err


def test_guard_a_write_that_creates_a_plan_with_one_title_line_passes(working):
    new = working / ".claude" / "plans" / "new-plan.md"
    assert guard(working, "Write", new, "# Spec — 2026-09-09, session 1501\n") == (0, "")
    assert guard(working, "Write", new, "  \n# Spec\n\n") == (0, "")  # trimmed, one line


@pytest.mark.parametrize(
    "content",
    ["# Spec\n\n## Case 1 — one\n", "Spec\n", "", "#Spec\n"],
    ids=["a title and a case", "no hash", "empty", "no space"],
)
def test_guard_a_write_that_creates_a_plan_with_anything_else_is_refused(working, content):
    new = working / ".claude" / "plans" / "new-plan.md"
    code, err = guard(working, "Write", new, content)
    assert code == 2 and "title line alone" in err


@pytest.mark.parametrize("tool", ["Edit", "Write", "MultiEdit"])
def test_guard_every_edit_of_a_store_is_refused(working, tool):
    store = casecheck.store_of(plan_of(working))
    code, err = guard(working, tool, store, "{}")
    assert code == 2 and "store of the answers of case-guppi" in err


@pytest.mark.parametrize(
    "path",
    ["notes.md", ".claude/settings.json", ".claude/skills/hi/SKILL.md", "plans/plan.md"],
)
def test_guard_a_file_outside_the_plans_is_let_through(working, path):
    for tool in ("Edit", "Write", "MultiEdit"):
        assert guard(working, tool, working / path, "x\ny\n") == (0, "")


# --- the guard on the file of a built Case (case 453) ------------------------------------


def logged(project):
    return (project / "vault" / "raw" / TODAY.isoformat() / "event_log.md").read_text(
        encoding="utf-8"
    )


@pytest.mark.parametrize("tool", ["Edit", "MultiEdit", "Write"])
@pytest.mark.parametrize("exists", [False, True], ids=["new", "existing"])
def test_guard_every_edit_of_a_case_file_is_refused_and_logged(working, tool, exists):
    path = case_path(working, "7")
    if exists:
        path.parent.mkdir(parents=True)
        path.write_text("## Case 7 — x\n", encoding="utf-8")
    code, err = guard(working, tool, path, "## Case 7 — mine\n")
    assert code == 2 and err.count("\n") == 1
    assert str(path) in err and "case-guppi alone writes it" in err
    assert f"ratified refused {tool} " in logged(working)
    assert path.exists() == exists


def test_guard_a_file_of_another_name_under_cases_is_refused(working):
    other = case_path(working, "7").with_name("notes.txt")
    code, err = guard(working, "Write", other, "x\n")
    assert code == 2 and "case-guppi alone writes it" in err


WRITTEN = "is written by this hook"


def test_guard_case_guppi_writes_under_cases(working):
    # the hook input names the agent type inside a subagent (measured in session 0311; case
    # 645.3); the hook makes the write itself and stops the call (case 894.1)
    path = case_path(working, "7")
    code, err = guard(working, "Write", path, "## Case 7 — x\n", agent_type="case-guppi")
    assert code == 2 and err.count("\n") == 1 and WRITTEN in err and str(path) in err
    assert "do not make the call again" in err
    assert path.read_text(encoding="utf-8") == "## Case 7 — x\n"
    edit = {"old_string": "x", "new_string": "y"}
    code, err = guard(working, "Edit", path, edit=edit, agent_type="case-guppi")
    assert code == 2 and WRITTEN in err
    assert path.read_text(encoding="utf-8") == "## Case 7 — y\n"


# --- the write of the guard (case 894.1): `estimate-spec-reconcile-refuses-an-edit-of-the-plan`


def made(project, text):
    path = case_path(project, "7")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))
    return path


def by_builder(project, tool, path, content=None, edit=None):
    return guard(project, tool, path, content, edit, agent_type="case-guppi")


def test_guard_write_a_write_is_written_whole_over_the_file(working):
    path = made(working, "old\n")
    assert by_builder(working, "Write", path, "## Case 7 — new\n\nbody\n")[0] == 2
    assert path.read_text(encoding="utf-8") == "## Case 7 — new\n\nbody\n"


def test_guard_write_an_edit_replaces_once_and_keeps_the_line_ends(working):
    path = made(working, "a b\r\nc\r\n")
    assert by_builder(working, "Edit", path, edit={"old_string": "b", "new_string": "B"})[0] == 2
    assert path.read_bytes() == b"a B\r\nc\r\n"


def test_guard_write_an_edit_with_replace_all_replaces_each_match(working):
    path = made(working, "x x x\n")
    edit = {"old_string": "x", "new_string": "y", "replace_all": True}
    assert by_builder(working, "Edit", path, edit=edit)[0] == 2
    assert path.read_text(encoding="utf-8") == "y y y\n"


def test_guard_write_a_multi_edit_applies_its_edits_in_order(working):
    path = made(working, "one two\n")
    edits = [
        {"old_string": "one", "new_string": "three"},
        {"old_string": "three two", "new_string": "four"},
    ]
    assert by_builder(working, "MultiEdit", path, edit={"edits": edits})[0] == 2
    assert path.read_text(encoding="utf-8") == "four\n"


@pytest.mark.parametrize(
    ("tool", "edit", "reason"),
    [
        ("Edit", {"old_string": "missing", "new_string": "y"}, "is not in the file"),
        ("Edit", {"old_string": "x", "new_string": "y"}, "found 2 times"),
        (
            "MultiEdit",
            {
                "edits": [
                    {"old_string": "x y", "new_string": "z"},
                    {"old_string": "gone", "new_string": "w"},
                ]
            },
            "is not in the file",
        ),
    ],
    ids=["missing", "twice", "a multi edit with one missing"],
)
def test_guard_write_an_edit_that_cannot_apply_is_refused_and_leaves_the_file(
    working, tool, edit, reason
):
    path = made(working, "x y x\n")
    code, err = by_builder(working, tool, path, edit=edit)
    assert code == 2 and reason in err and WRITTEN not in err
    assert path.read_text(encoding="utf-8") == "x y x\n"
    assert f"ratified refused {tool} " in logged(working)


def test_guard_write_an_edit_of_a_missing_file_is_refused(working):
    path = case_path(working, "7")
    code, err = by_builder(working, "Edit", path, edit={"old_string": "x", "new_string": "y"})
    assert code == 2 and "does not exist" in err and not path.exists()


def test_guard_write_an_error_of_the_write_lets_the_call_run(working, monkeypatch):
    monkeypatch.setattr(ratified, "builder_write", boom)
    code, err = by_builder(working, "Write", case_path(working, "7"), "## Case 7 — x\n")
    assert code == 0 and err == "ratified: not written: boom\n"


def test_guard_write_writes_its_line_and_no_tool_line(working):
    log = working / "vault" / "raw" / TODAY.isoformat() / "event_log.md"
    before = log.read_text(encoding="utf-8").splitlines()
    path = case_path(working, "7")
    assert by_builder(working, "Write", path, "## Case 7 — x\n")[0] == 2
    after = log.read_text(encoding="utf-8").splitlines()[len(before) :]
    (line,) = after  # the event log cuts a long path
    assert line.startswith("- 15:30:00 44c1aae1 ratified wrote Write ")
    assert " tool " not in line
    assert plan_path(session_event_logs(working, NOW, "44c1aae1"), "44c1aae1") == plan_of(working)


@pytest.mark.parametrize("agent", [None, "claude"])
def test_guard_another_agent_under_cases_is_refused(working, agent):
    fields = {"agent_type": agent} if agent else {}
    code, err = guard(working, "Write", case_path(working, "7"), "x\n", **fields)
    assert code == 2 and "case-guppi alone writes it" in err


def test_guard_case_guppi_outside_cases_is_refused(working):
    for path in (working / "notes.md", plan_of(working)):
        code, err = guard(working, "Write", path, "# x\n", agent_type="case-guppi")
        assert code == 2 and "outside cases/" in err


@pytest.mark.parametrize(
    "path",
    [
        "cases/case-7.md",
        "vault/cases/case-7.md",
        "vault/raw/2026-09-09/cases/case-7.md",
        "vault/raw/2026-09-09/150/cases/case-7.md",
        "other/raw/2026-09-09/1501/cases/case-7.md",
        "vault/raw/2026-09-09/1501/case-7.md",
        "vault/raw/2026-09-09/1501/cases",
    ],
)
def test_guard_a_cases_folder_outside_a_session_folder_is_let_through(working, path):
    for tool in ("Edit", "Write", "MultiEdit"):
        assert guard(working, tool, working / path, "x\n") == (0, "")


def test_guard_another_tool_is_not_judged(working):
    assert guard(working, "Read", plan_of(working)) == (0, "")


def test_guard_a_refusal_writes_its_line_and_no_tool_line(working):
    log = working / "vault" / "raw" / TODAY.isoformat() / "event_log.md"
    before = log.read_text(encoding="utf-8").splitlines()
    assert guard(working, "Edit", plan_of(working))[0] == 2
    after = log.read_text(encoding="utf-8").splitlines()
    (line,) = after[len(before) :]
    assert line.startswith("- 15:30:00 44c1aae1 ratified refused Edit ")
    assert not [ln for ln in after[len(before) :] if " tool " in ln]
    assert plan_path(session_event_logs(working, NOW, "44c1aae1"), "44c1aae1") == plan_of(working)


def test_guard_an_unreadable_payload_exits_0_with_one_line(working):
    err = io.StringIO()
    code = ratified.run(
        ["--guard"], stdin=io.StringIO("not json"), stderr=err, project_dir=working, now=NOW
    )
    assert code == 0 and err.getvalue().count("\n") == 1


def test_guard_cli_dispatches_the_flag(working, monkeypatch, capsys):
    from guppi import cli

    payload = {"tool_name": "Edit", "tool_input": {"file_path": str(plan_of(working))}}
    monkeypatch.setenv("CLAUDE_PROJECT_DIR", str(working))
    monkeypatch.setattr("sys.stdin", io.StringIO(json.dumps(payload)))
    assert cli.main(["ratified", "--guard"]) == 2
    assert "rule-spec-reconcile" in capsys.readouterr().err


# --- a number held by another agent (case 650.1) ---------------------------------------


def store_data(project):
    path = casecheck.store_of(plan_of(project))
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def hold(project, data):
    casecheck.store_of(plan_of(project)).write_text(json.dumps(data), encoding="utf-8")


def builder(project, tool, agent_id="agent-a", case="7"):
    """A call of `case-guppi` on `case-<case>.md`: a `Write` of one line, or an `Edit` of
    that line once a `Write` made it; the guard writes either itself (case 894.1)."""
    fields = {"agent_type": "case-guppi"}
    if agent_id:
        fields["agent_id"] = agent_id
    edit = {"old_string": "x", "new_string": "x"} if tool == "Edit" else None
    content = None if tool == "Edit" else "## Case 7 — x\n"
    return guard(project, tool, case_path(project, case), content, edit, **fields)


def passed(result):
    """The guard let the number through and wrote the file itself (case 894.1)."""
    code, err = result
    return code == 2 and err.count("\n") == 1 and "is written by this hook" in err


def test_number_held_a_first_write_passes_and_holds_the_number(working):
    assert passed(builder(working, "Write"))
    assert store_data(working) == {"7": {"agent_id": "agent-a", "stored": NOW.isoformat()}}


@pytest.mark.parametrize("tool", ["Write", "Edit"])
def test_number_held_another_agent_is_refused_with_a_free_number(working, tool):
    hold(working, {"7": {"agent_id": "agent-a", "stored": STORED}})
    log = working / "vault" / "raw" / TODAY.isoformat() / "event_log.md"
    code, err = builder(working, tool, agent_id="agent-b")
    assert code == 2 and "build this Case as case 8" in err and "case-8.md" in err
    last = log.read_text(encoding="utf-8").splitlines()[-1]
    assert last.startswith(f"- 15:30:00 44c1aae1 ratified refused {tool} ")
    assert store_data(working) == {"7": {"agent_id": "agent-a", "stored": STORED}}


def test_number_held_a_sub_case_held_by_another_agent_refuses_its_parent(working):
    hold(working, {"7.1": {"agent_id": "agent-a", "text": "x", "findings": []}})
    code, err = builder(working, "Write", agent_id="agent-b")
    assert code == 2 and "case 8" in err


def test_number_held_the_same_agent_passes(working):
    held = {"7": {"agent_id": "agent-a", "text": "x", "findings": [], "stored": STORED}}
    hold(working, held)
    made(working, "## Case 7 — x\n")
    assert passed(builder(working, "Edit"))
    assert store_data(working) == held


def test_number_held_an_entry_with_no_agent_id_is_not_refused_or_written(working):
    held = {"7": {"text": "x", "findings": [], "stored": STORED}}
    hold(working, held)
    assert passed(builder(working, "Write", agent_id="agent-b"))
    assert store_data(working) == held


def test_number_held_a_call_with_no_agent_id_writes_nothing(working):
    assert passed(builder(working, "Write", agent_id=None))
    assert store_data(working) is None


def test_number_held_no_plan_file_writes_nothing(working):
    log = working / "vault" / "raw" / TODAY.isoformat() / "event_log.md"
    log.write_text("- 15:01:00 44c1aae1 session-start startup\n- 15:01:30 44c1aae1 hi\n")
    assert passed(builder(working, "Write"))
    assert store_data(working) is None


def test_number_held_a_store_that_cannot_be_read_lets_the_call_run(working):
    path = casecheck.store_of(plan_of(working))
    path.write_text("not json", encoding="utf-8")
    code, err = builder(working, "Write")
    assert code == 0 and err.count("\n") == 1 and "number not held" in err
    assert path.read_text(encoding="utf-8") == "not json"
    assert not case_path(working, "7").exists()  # the call runs; the guard wrote nothing


def test_number_held_a_store_that_cannot_be_written_lets_the_call_run(working, monkeypatch):
    monkeypatch.setattr(casecheck, "write_store", boom)
    code, err = builder(working, "Write")
    assert code == 0 and err.count("\n") == 1 and "number not held" in err
    assert not case_path(working, "7").exists()


def test_number_held_a_file_with_no_number_is_not_judged():
    assert casecheck.case_number("vault/raw/2026-09-09/1501/cases/case-7.md") == "7"
    assert casecheck.case_number("vault/raw/2026-09-09/1501/cases/notes.md") is None
    assert casecheck.case_number("vault/raw/2026-09-09/1501/cases/case-7.1.md") is None
    folder = "vault/raw/2026-09-09/1501/cases/"
    assert casecheck.case_number(folder + "case-kir-plugin-12.md") == "kir-plugin-12"
    assert casecheck.case_number(folder + "case-kir-plugin-12.1.md") is None


# --- a number the session's ledger holds (case 1053.1) -------------------------------------
# `estimate-spec-reconcile-refuses-a-case-file-another-agent-holds`


def ledger_holds(project, *lines):
    path = project / "vault" / "raw" / TODAY.isoformat() / "1501" / "ledger.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    # each line with the time of writing, as the ledger hook writes it
    text = "".join(f"- 15:20:00 {line.removeprefix('- ')}\n" for line in lines)
    path.write_text(text, encoding="utf-8")


def test_number_held_on_the_ledger_a_defer_line_refuses_a_new_file(working):
    ledger_holds(working, "- decision[case 7][defer][rule-x]")
    code, err = builder(working, "Write")
    assert code == 2 and "build this Case as case 8" in err and "case-8.md" in err
    assert "ledger" in err
    assert store_data(working) is None
    assert not case_path(working, "7").exists()


def test_number_held_on_the_ledger_a_line_of_a_sub_case_refuses_a_new_file(working):
    ledger_holds(working, "- decision[case 7.1][update][rule-x]{ref:rule-x}")
    code, err = builder(working, "Write")
    assert code == 2 and "build this Case as case 8" in err
    assert store_data(working) is None


def test_number_held_on_the_ledger_an_empty_file_is_refused(working):
    ledger_holds(working, "- decision[case 7][defer][rule-x]")
    made(working, "")
    code, err = builder(working, "Write")
    assert code == 2 and "case 8" in err
    assert case_path(working, "7").read_text(encoding="utf-8") == ""


def test_number_held_on_the_ledger_a_file_with_text_passes(working):
    ledger_holds(working, "- decision[case 7][update][rule-x]{ref:rule-x}")
    made(working, "## Case 7 — x\n")
    assert passed(builder(working, "Edit"))


def test_number_held_on_the_ledger_a_line_of_another_number_passes(working):
    ledger_holds(
        working, "- decision[case 70][defer][rule-x]", "- decision[case 6.1][defer][rule-x]"
    )
    assert passed(builder(working, "Write"))
    assert store_data(working) == {"7": {"agent_id": "agent-a", "stored": NOW.isoformat()}}


# --- a file named by an id of a sprint (case 788.6) ----------------------------------------
# `estimate-spec-reconcile-refuses-a-case-file-another-agent-holds`


def test_number_held_an_id_of_a_sprint_held_by_another_agent_is_refused(working):
    hold(working, {"kir-plugin-12": {"agent_id": "agent-a", "stored": STORED}})
    code, err = builder(working, "Write", agent_id="agent-b", case="kir-plugin-12")
    assert code == 2
    assert "build this Case as case kir-plugin-13" in err and "case-kir-plugin-13.md" in err
    assert store_data(working) == {"kir-plugin-12": {"agent_id": "agent-a", "stored": STORED}}


def test_number_held_an_id_of_a_sprint_held_by_the_same_agent_passes(working):
    assert passed(builder(working, "Write", case="kir-plugin-12"))
    assert store_data(working) == {
        "kir-plugin-12": {"agent_id": "agent-a", "stored": NOW.isoformat()}
    }
    assert passed(builder(working, "Edit", case="kir-plugin-12"))


# --- the hook's own error (case 554) ---------------------------------------------------


def boom(*args, **kwargs):
    raise RuntimeError("boom")


def test_error_an_error_of_the_stop_run_exits_2_with_the_advice(working, monkeypatch):
    monkeypatch.setattr(ratified, "write_case", boom)
    code, err = stop(working, ACK, SHOWING, ACK)
    assert code == 2
    assert err.startswith("ratified: not done: boom")
    assert "repeat the ledger lines" in err


def test_error_once_a_stretch_with_the_flag_set_or_not(working, monkeypatch):
    # a new error on a flagged reply is told; the same error again is silent (case 644.7)
    monkeypatch.setattr(ratified, "write_case", boom)
    code, err = stop(working, ACK, SHOWING, ACK, stop_hook_active=True)
    assert code == 2 and err.startswith("ratified: not done: boom")
    told = refusal_record(err.strip())
    assert stop(working, ACK, SHOWING, ACK, extra=[told], stop_hook_active=True) == (0, "")


def test_error_with_the_flag_set_and_no_readable_transcript_is_silent(working, monkeypatch):
    monkeypatch.setattr(ratified, "own_refusals", lambda payload, command: None)
    monkeypatch.setattr(ratified, "write_case", boom)
    assert stop(working, ACK, SHOWING, ACK, stop_hook_active=True) == (0, "")


def test_error_a_payload_it_cannot_read_exits_0_with_one_line(working, monkeypatch):
    monkeypatch.setattr(ratified, "read_payload", boom)
    err = io.StringIO()
    code = ratified.run([], stdin=io.StringIO("{}"), stderr=err, project_dir=working, now=NOW)
    assert code == 0 and err.getvalue() == "ratified: not done: boom\n"


def test_error_an_error_of_the_guard_exits_0_with_its_line(working, monkeypatch):
    monkeypatch.setattr(ratified, "guard_refusal", boom)
    code, err = guard(working, "Edit", plan_of(working))
    assert code == 0 and err == "ratified: not done: boom\n"


# --- the map (case 1078.1) ---------------------------------------------------------------

MAP_CASES = """# Spec

## Case 5 — first

> **then:**
> First.

```then
create:
- slug: estimate-a-works
  ref: rule-a
  purpose: A works
update:
- slug: rule-a
  change: the rule changed
delete:
- slug: rule-old
  impact: nothing reads it
```

```tasks
- [x] read `estimate-a-works`
- [ ] stop: the person gives the file `x.png`.
- [x] stop: the person said yes.
- [ ] read `estimate-a-works`
- [x] `guppi/a.py` — the code
- [ ] update `rule-a`
- [ ] delete `rule-old`
- [ ] create `estimate-a-works`
```

## Case 6 — parent

> **problem:**
> Why.

### Case 6.1 — child

```tasks
- [ ] read `estimate-b-works`
```

## Deferred

## Case 9 — put off

```then
defer:
  - slug: rule-later
    type: rule
    purpose: Later
```
"""


def map_lines(text):
    """The lines of the first map of `text`, as `ratified.map_spans` finds it (case 1092)."""
    lines = text.splitlines()
    first, after = ratified.map_spans(lines)[0]
    return lines[first:after]


def map_run(project, argv):
    out, err = io.StringIO(), io.StringIO()
    code = ratified.run(
        argv, stdin=io.StringIO(""), stderr=err, stdout=out, project_dir=project, now=NOW
    )
    return code, out.getvalue(), err.getvalue()


def test_map_stands_under_the_title_line_with_table_diagram_and_entries(working):
    assert stop(working, ACK, SHOWING, ACK) == (0, "")
    plan = plan_of(working).read_text(encoding="utf-8")
    head = ratified.plan_map_head(plan_of(working))
    assert plan.startswith(f"# Spec — 2026-09-09, session 1501\n\n{head}\n")
    found = map_lines(plan)
    assert found[0] == head
    assert "| 7 | пример | 0 | 1 |" in found
    assert "```mermaid" in found and '    c7["🧩 7 — пример"]' in found
    assert "- 🧩 **7 — пример** · `vault/raw/2026-09-09/1501/cases/case-7.md`" in found
    assert "  - [ ] update `rule-x` — one `replace` pair — the text changed (case 7)" in found
    assert "  - [ ] create `estimate-x-works` — X works" in found
    assert "  - [ ] `guppi/x.py` — the code" in found
    assert "  - [ ] 🔍 read `estimate-x-works` — X works" in found
    head = ratified.plan_map_head(plan_of(working))
    assert head in found and "`plan.cases.md`" in head  # it names the Cases file (case 1087.1)
    assert ratified.MAP_HEAD not in found
    assert plan_holds_no_case(working)  # title line and map alone (case 1087.1)
    assert "## Case 7 —" in cases_text(working)


def test_map_of_the_plan_takes_the_cases_a_plan_file_holds_of_its_own(working):
    """A plan file that holds Cases of its own, written before its Cases file stood, keeps
    them, and the map takes them with the Cases of the Cases file (case 1087.1)."""
    plan_of(working).write_text(
        "# Spec — 2026-09-09, session 1501\n\n## Case 5 — old\n\n> **then:**\n> Old.\n",
        encoding="utf-8",
    )
    assert stop(working, ACK, SHOWING, ACK) == (0, "")
    plan = plan_of(working).read_text(encoding="utf-8")
    assert "## Case 5 — old" in plan  # kept
    found = map_lines(plan)
    assert "| 5 | old | 0 | 0 |" in found and "| 7 | пример | 0 | 1 |" in found


def test_map_boxes_a_ticked_line_an_open_stop_and_an_open_read_line(working):
    found = ratified.case_map(MAP_CASES, None, working)
    assert "| 5 | first | 1 | 1 |" in found and "| 6 | parent | 0 | 1 |" in found
    entry = found[found.index("- 🧩 **5 — first**") + 1 :][:8]
    assert entry == [
        "  - [x] read `estimate-a-works` — A works",  # ticked: its box and no 🔍
        "  - [ ] ⛔ stop: the person gives the file `x.png`.",
        "  - [x] stop: the person said yes.",
        "  - [ ] 🔍 read `estimate-a-works` — A works",
        "  - [x] `guppi/a.py` — the code",
        "  - [ ] update `rule-a` — the rule changed",
        "  - [ ] delete `rule-old` — nothing reads it",
        "  - [ ] create `estimate-a-works` — A works",
    ]
    assert not any("✅" in line for line in found)
    assert "**Deferred:** 9 — put off" in found


def test_map_takes_its_boxes_from_the_same_case_in_spec_md(working):
    spec = MAP_CASES.replace("- [ ] update `rule-a`", "- [x] update `rule-a`").replace(
        "- [ ] read `estimate-b-works`", "- [x] read `estimate-b-works`"
    )
    found = ratified.case_map(MAP_CASES, None, working, boxes=f"{STAMP}\n\n{spec}")
    assert "  - [x] update `rule-a` — the rule changed" in found
    assert "  - [x] read `estimate-b-works`" in found  # ticked there: no 🔍
    assert "| 6 | parent | 0 | 0 |" in found
    other = spec.replace("## Case 6.1 — child", "## Case 12 — other")  # another Case's line
    found = ratified.case_map(MAP_CASES, None, working, boxes=other)
    assert "  - [ ] 🔍 read `estimate-b-works`" in found


def test_map_a_box_ticked_in_the_map_alone_is_written_back(working):
    text = ratified.with_map(MAP_CASES, None, working)
    hand = text.replace("  - [ ] update `rule-a`", "  - [x] update `rule-a`")
    assert hand != text
    assert ratified.with_map(hand, None, working) == text


def test_map_diagram_one_node_per_case_and_the_edges_of_their_order(working):
    found = ratified.case_map(MAP_CASES, None, working)
    assert '    c5["⛔ 🧩 5 — first"]' in found
    assert '    c6_1["🧩 6.1 — child"]' in found
    assert "    c5 --> c6" in found and "    c6 --> c6_1" in found
    assert not any(line.startswith("    c9") for line in found)  # a deferred Case: no node


def test_map_no_line_opens_with_a_box_a_heading_or_deferred(working):
    for line in ratified.case_map(MAP_CASES, None, working):
        assert not ratified.TASK_LINE.match(line), line
        assert not materialize.HEADING.match(line), line
        assert line.strip() != ratified.DEFERRED, line


def test_map_split_cases_reads_the_plan_as_before(working):
    with_map = ratified.with_map(MAP_CASES, None, working)
    assert ratified.MAP_HEAD in with_map
    assert split_cases(with_map) == split_cases(MAP_CASES)
    assert ratified.without_map(with_map) == MAP_CASES


def test_map_rebuilt_after_a_write_and_after_a_removal(working):
    stop(working, ACK, SHOWING, ACK)
    reply = short_case(8, "rule-y") + "```LEDGER\n" + defer_line(8, "rule-y") + "```\n"
    assert stop(working, reply, reply) == (0, "")
    plan = plan_of(working).read_text(encoding="utf-8")
    assert plan.count(ratified.MAP_WORDS) == 1
    assert "**Deferred:** 8 — отложено" in map_lines(plan)
    seed_old(working)
    ratified.rebuild_map(plan_of(working), None, working)
    assert "| 5 | old | 0 | 0 |" in map_lines(plan_of(working).read_text(encoding="utf-8"))
    assert stop(working, ACK_SUPERSEDES, SHOWING, ACK_SUPERSEDES) == (0, "")
    found = map_lines(plan_of(working).read_text(encoding="utf-8"))
    assert "| 7 | пример | 0 | 1 |" in found and not any("5 — old" in line for line in found)


def test_map_mode_prints_the_same_map_and_writes_nothing(working):
    stop(working, ACK, SHOWING, ACK)
    plan = plan_of(working)
    before = plan.read_text(encoding="utf-8")
    code, out, err = map_run(working, ["--map", str(plan), "--session", SESSION[:8]])
    assert (code, err) == (0, "")
    assert out.splitlines() == map_lines(before)  # cut from the Cases file (case 1087.1)
    assert "| 7 | пример | 0 | 1 |" in out.splitlines()
    assert plan.read_text(encoding="utf-8") == before


def test_map_mode_with_no_session_or_no_file_prints_no_map(working):
    code, out, err = map_run(working, ["--map", str(working / "none.md"), "--session", "44c1aae1"])
    assert code == 1 and out == "" and "does not stand" in err
    code, out, err = map_run(working, ["--map", str(plan_of(working))])
    assert code == 1 and out == "" and "--session" in err


def test_approved_spec_places_a_case_after_the_map(working):
    document = ratified.with_map(MAP_CASES, None, working)
    spec = approved_spec(working, f"{STAMP}\n\n{document}")
    before = map_lines(spec.read_text(encoding="utf-8"))
    assert stop(working, ACK, SHOWING, ACK) == (0, "")
    text = spec.read_text(encoding="utf-8")
    assert text.index(ratified.MAP_HEAD) < text.index("## Case 7 —") < text.index("## Deferred")
    after = map_lines(text)
    assert not any(
        line.startswith("## ") for line in after
    )  # the map of spec.md now holds the placed Case (case 1085.2)
    assert after != before and "| 7 | пример | 0 | 1 |" in after
    assert "| 5 | first | 1 | 1 |" in after


# --- the maps of spec.md (case 1085.2) ----------------------------------------------------

SECOND_CASES = """# Spec again

## Case 8 — second

```tasks
- [ ] `guppi/b.py` — more code
- [ ] read `estimate-c-works`
```
"""


def boxes_run(project, path=None, stdin=None, **fields):
    """`--boxes` on the payload of `PostToolUse` of an `Edit` of `path`."""
    if stdin is None:
        fields.setdefault("session_id", SESSION)
        payload = {"tool_name": "Edit", "tool_input": {"file_path": str(path)}, **fields}
        stdin = json.dumps(payload)
    out, err = io.StringIO(), io.StringIO()
    code = ratified.run(
        ["--boxes"], stdin=io.StringIO(stdin), stderr=err, stdout=out, project_dir=project, now=NOW
    )
    return code, out.getvalue(), err.getvalue()


def two_documents(project, folder="1501"):
    """A `spec.md` of two approved documents, each with its map."""
    first = ratified.with_map(MAP_CASES, None, project)
    second = ratified.with_map(SECOND_CASES, None, project)
    spec = project / "vault" / "raw" / TODAY.isoformat() / folder / "spec.md"
    spec.parent.mkdir(parents=True, exist_ok=True)
    later = "<!-- approved 16:00:00 · session 44c1aae1 -->"
    spec.write_text(f"{STAMP}\n\n{first}\n{later}\n\n{second}", encoding="utf-8")
    return spec


def documents(text):
    """The approved documents of a `spec.md`, each from its stamp."""
    parts = text.split("<!-- approved ")
    return ["<!-- approved " + part for part in parts[1:]]


def test_spec_map_both_documents_rebuilt_from_their_own_cases_after_an_edit(working):
    spec = two_documents(working, folder="0900")  # a session folder of another session
    text = spec.read_text(encoding="utf-8")
    edited = text.replace("- [ ] `guppi/b.py` — more code", "- [x] `guppi/b.py` — more code")
    edited = edited.replace("- [ ] update `rule-a`", "- [x] update `rule-a`")
    spec.write_text(edited, encoding="utf-8")
    assert boxes_run(working, spec) == (0, "", "")
    first, second = documents(spec.read_text(encoding="utf-8"))
    assert "  - [x] update `rule-a` — the rule changed" in map_lines(first)
    assert "  - [x] `guppi/b.py` — more code" in map_lines(second)
    assert "| 8 | second | 0 | 1 |" in map_lines(second)
    assert not any("8 — second" in line for line in map_lines(first))
    assert not any("5 — first" in line for line in map_lines(second))
    assert split_cases(spec.read_text(encoding="utf-8")) == split_cases(edited)


def test_spec_map_a_document_with_no_map_gets_none(working):
    spec = approved_spec(working, f"{STAMP}\n\n{MAP_CASES}")
    before = spec.read_text(encoding="utf-8")
    assert boxes_run(working, spec) == (0, "", "")
    assert spec.read_text(encoding="utf-8") == before
    assert ratified.rebuild_spec_maps(spec, working) is False


def test_spec_map_an_edit_of_the_sessions_spec_rebuilds_the_plan_map(working):
    assert stop(working, ACK, SHOWING, ACK) == (0, "")
    plan = plan_of(working)
    assert "  - [ ] `guppi/x.py` — the code" in map_lines(plan.read_text(encoding="utf-8"))
    body = cases_text(working)
    ticked = body.replace("- [ ] `guppi/x.py` — the code", "- [x] `guppi/x.py` — the code")
    spec = approved_spec(working, f"{STAMP}\n\n# Spec\n\n{ticked}")
    assert boxes_run(working, spec) == (0, "", "")
    found = map_lines(plan.read_text(encoding="utf-8"))
    assert "  - [x] `guppi/x.py` — the code" in found
    assert found[0] == ratified.plan_map_head(plan)  # the line that names its Cases file


def test_spec_map_the_map_of_spec_md_keeps_its_line_after_an_approval_of_the_plan_map(working):
    """`spec.md` gets the plan text, whose map names the Cases file, and its map is rebuilt
    with the line of `spec.md` (case 1087.2)."""
    assert stop(working, ACK, SHOWING, ACK) == (0, "")
    plan = plan_of(working)
    joined = ratified.plan_cases_text(plan)
    assert ratified.plan_map_head(plan) in joined
    spec = approved_spec(working, f"{STAMP}\n\n{joined}")
    assert ratified.rebuild_spec_maps(spec, working)
    found = map_lines(spec.read_text(encoding="utf-8"))
    assert found[0] == ratified.MAP_HEAD
    assert ratified.plan_map_head(plan) not in spec.read_text(encoding="utf-8")


def test_spec_map_an_edit_of_another_sessions_spec_leaves_the_plan(working):
    assert stop(working, ACK, SHOWING, ACK) == (0, "")
    plan = plan_of(working)
    before = plan.read_text(encoding="utf-8")
    spec = two_documents(working, folder="0900")
    assert boxes_run(working, spec) == (0, "", "")
    assert plan.read_text(encoding="utf-8") == before


def test_spec_map_a_file_that_is_no_spec_of_a_session_folder_is_left(working):
    spec = two_documents(working)
    text = spec.read_text(encoding="utf-8").replace(
        "- [ ] update `rule-a`", "- [x] update `rule-a`"
    )
    for where in ("vault/raw/2026-09-09/spec.md", "notes/2026-09-09/1501/spec.md", "a/spec.txt"):
        other = working / where
        other.parent.mkdir(parents=True, exist_ok=True)
        other.write_text(text, encoding="utf-8")
        assert boxes_run(working, other) == (0, "", "")
        assert other.read_text(encoding="utf-8") == text, where


# --- the map with no marker line (case 1092) ----------------------------------------------


def old_form(text, closed=True):
    """`text` with its first map in the form written before its head line opened it: after a
    `MAP_OPEN` line and, when `closed`, before a `MAP_CLOSE` line (case 1092)."""
    lines = text.splitlines()
    first, after = ratified.map_spans(lines)[0]
    tail = ["", ratified.MAP_CLOSE] if closed else []
    marked = [*lines[:first], ratified.MAP_OPEN, "", *lines[first:after], *tail, *lines[after:]]
    return "\n".join(marked) + "\n"


def test_map_no_line_of_a_map_opens_with_an_html_comment(working):
    assert not any(line.startswith("<!--") for line in ratified.case_map(MAP_CASES, None, working))
    assert stop(working, ACK, SHOWING, ACK) == (0, "")
    plan = plan_of(working).read_text(encoding="utf-8")
    assert not any(line.startswith("<!--") for line in plan.splitlines())
    spec = two_documents(working, folder="0900")
    ratified.rebuild_spec_maps(spec, working)
    for document in documents(spec.read_text(encoding="utf-8")):
        found = map_lines(document)
        assert found[0] == ratified.MAP_HEAD
        assert not any(line.startswith("<!--") for line in found)


def test_map_of_the_old_form_with_or_without_its_closing_line_is_rebuilt_in_the_new_form(
    working,
):
    assert stop(working, ACK, SHOWING, ACK) == (0, "")
    plan = plan_of(working)
    new = plan.read_text(encoding="utf-8")
    document = ratified.with_map(MAP_CASES, None, working)
    for closed in (True, False):
        plan.write_text(old_form(new, closed), encoding="utf-8")
        assert ratified.MAP_OPEN in plan.read_text(encoding="utf-8")
        ratified.rebuild_map(plan, None, working)
        text = plan.read_text(encoding="utf-8")
        assert "<!--" not in text and text.count(ratified.MAP_WORDS) == 1, closed
        assert "| 7 | пример | 0 | 1 |" in map_lines(text)
        spec = approved_spec(working, f"{STAMP}\n\n{old_form(document, closed)}")
        assert ratified.rebuild_spec_maps(spec, working)
        text = spec.read_text(encoding="utf-8")
        assert "<!--" not in text.replace(STAMP, "") and text.count(ratified.MAP_WORDS) == 1
        assert map_lines(text)[0] == ratified.MAP_HEAD
        assert split_cases(text) == split_cases(MAP_CASES)


def test_map_of_each_of_two_documents_is_found_cut_out_and_rebuilt(working):
    spec = two_documents(working, folder="0900")
    text = spec.read_text(encoding="utf-8")
    assert len(ratified.map_spans(text.splitlines())) == 2
    bare = ratified.without_maps(text)
    assert ratified.MAP_WORDS not in bare and bare.count("<!-- approved ") == 2
    assert split_cases(bare) == split_cases(text)
    stale = text.replace("| 8 | second | 0 | 1 |", "| 8 | second | 9 | 9 |")
    stale = stale.replace("| 5 | first | 1 | 1 |", "| 5 | first | 9 | 9 |")
    spec.write_text(stale, encoding="utf-8")
    assert ratified.rebuild_spec_maps(spec, working)
    first, second = documents(spec.read_text(encoding="utf-8"))
    assert "| 5 | first | 1 | 1 |" in map_lines(first)
    assert "| 8 | second | 0 | 1 |" in map_lines(second)
    assert spec.read_text(encoding="utf-8").count(ratified.MAP_WORDS) == 2


def test_map_with_no_heading_below_it_ends_before_the_separator_and_the_next_stamp(working):
    alone = ratified.case_map(MAP_CASES, None, working)
    later = "<!-- approved 16:00:00 · session 44c1aae1 -->"
    second = ratified.with_map(SECOND_CASES, None, working)
    text = f"{STAMP}\n\n# Plan alone\n\n" + "\n".join(alone) + f"\n\n---\n\n{later}\n\n{second}"
    lines = text.splitlines()
    (first, after), (other, _) = ratified.map_spans(lines)
    assert lines[first:after] == alone
    assert after <= lines.index("---") < lines.index(later) < other
    bare = ratified.without_maps(text)
    assert "\n---\n" in bare and later in bare and "## Case 8 — second" in bare
    assert ratified.MAP_WORDS not in bare


def test_map_the_head_words_below_a_case_heading_open_no_map(working):
    text = MAP_CASES.replace("> First.", f"> First.\n\n{ratified.MAP_HEAD}")
    assert ratified.MAP_HEAD in text
    assert ratified.map_spans(text.splitlines()) == []
    assert ratified.without_map(text) == text and ratified.without_maps(text) == text


def test_spec_map_boxes_exits_0_with_nothing_on_stdout_on_a_payload_it_cannot_read(working):
    code, out, err = boxes_run(working, stdin="not json")
    assert code == 0 and out == "" and err.count("\n") == 1
    code, out, err = boxes_run(working, stdin=json.dumps({"tool_name": "Edit"}))
    assert (code, out, err) == (0, "", "")


def test_spec_map_an_error_gives_one_line_and_exits_0(working, monkeypatch):
    monkeypatch.setattr(ratified, "rebuild_spec_maps", boom)
    code, out, err = boxes_run(working, two_documents(working))
    assert (code, out, err) == (0, "", "ratified: not done: boom\n")


def test_spec_map_rebuilt_after_stop_places_a_case(working):
    spec = approved_spec(working, f"{STAMP}\n\n{ratified.with_map(MAP_CASES, None, working)}")
    assert stop(working, ACK, SHOWING, ACK) == (0, "")
    found = map_lines(spec.read_text(encoding="utf-8"))
    assert "- 🧩 **7 — пример** · `vault/raw/2026-09-09/1501/cases/case-7.md`" in found
    assert not any(ratified.TASK_LINE.match(line) for line in found)

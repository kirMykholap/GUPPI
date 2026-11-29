"""`guppi frontierguard` — the `PreToolUse` hook that refuses a change of the Frontier which
leaves the box and the closer of a line apart, and a shell command that names the Frontier.

The main agent closes a line of a session's `frontier.md` by its box and its closer together,
such as `- [x] C3 — … · backlog · case N`. An `Edit` that matches only the tail of the line
appends the closer and leaves the box `[ ]`, and `/pre-spec` then reads the line as open
(case 1012); an edit or a shell command that ticks the box alone leaves `[x]` with no closer
(case 1069). On `Edit`, `Write` or `MultiEdit` of a file `vault/raw/<date>/<HHMM>/frontier.md`,
the date and the `HHMM` judged by `generate.DAY` and `generate.SESSION` as
`casecheck.is_case_file` judges a session folder, the hook works out the whole text the call
would leave by `text_after` of `.guppi/guppi/ratified.py`, the one computation `builder_write`
shares, and reads its lines by two judgments of `.guppi/guppi/prespec.py`: `open_box_closers`,
a box line whose box is `[ ]` while its last segment after ` · ` is a closer by `CLOSERS`, and
`closed_boxes_without_closer`, a box line whose box is `[x]` or `[-]` while its last segment is
no closer, a line with no ` · ` included, the judgment by which the check of the Frontier in
`/pre-spec` reports a line closed without a closer (case 1069.2). When one or more such lines
stand, under any heading, it exits 2 with each item on stderr, with its closer where the box is
open, which Claude Code shows the agent and which blocks the call. On `Bash` and `PowerShell`
it reads `tool_input.command` and exits 2 when the command names `frontier.md` in any letter
case, since on Windows `Frontier.md` opens the same file, reads and commit messages included:
the file changes only by an `Edit` of the whole line or by a `Write`, is read by `Read` or
`Grep`, and a commit message names the Frontier in words (case 1069.1). The command names the
file only where `frontier.md` stands as a name of its own, with no letter, digit, `_` or `-`
right before or after it, judged by `name_pattern` of `.guppi/guppi/casecheck.py`, so the path
of a page whose slug ends in `frontier` passes (case 1101). Before each refusal one
line goes to the day's `event_log.md`, since a blocked call has no `PostToolUse` (case 91). A
text whose open lines carry no closer and whose closed lines each carry one, any other file, any
other tool, a command that does not name the file, a text that cannot be made — an old string
missing or found more than once without `replace_all`, a file to edit that does not exist — and
a payload the hook cannot read exit 0, the last with one line on stderr. The hook never raises.
It runs as `uv run --project .guppi guppi frontierguard`, on `PreToolUse` with the matcher
`Edit|Write|MultiEdit` and on the entries of `Bash` and of `PowerShell`. A script that a command
runs by its path and that writes the file is not seen; the check of the Frontier in `/pre-spec`
still reports a line it leaves wrong.
Rule page: `vault/wiki/rules/rule-frontier-hook.md`.
"""

import re
import sys
from datetime import datetime
from pathlib import Path

from guppi.casecheck import name_pattern
from guppi.event import append, format_line, log_path, project_root, read_payload
from guppi.generate import DAY, SESSION
from guppi.prespec import closed_boxes_without_closer, open_box_closers
from guppi.ratified import text_after

TOOLS = ("Edit", "Write", "MultiEdit")
SHELLS = ("Bash", "PowerShell")
FRONTIER = "frontier.md"
FRONTIER_NAME = re.compile(name_pattern(FRONTIER), re.IGNORECASE)


def is_frontier(path) -> bool:
    """A path `vault/raw/<date>/<HHMM>/frontier.md`, whatever it stands under."""
    parts = Path(str(path)).parts
    return (
        len(parts) >= 5
        and parts[-1] == FRONTIER
        and SESSION.match(parts[-2]) is not None
        and DAY.match(parts[-3]) is not None
        and parts[-4] == "raw"
        and parts[-5] == "vault"
    )


def names_frontier(command: str) -> bool:
    """Whether a shell command names `frontier.md` as a name of its own, in any letter case:
    no letter, digit, `_` or `-` right before or after it, so the path of a page whose slug ends
    in `frontier` passes (case 1101)."""
    return FRONTIER_NAME.search(command) is not None


def log_refusal(project_dir: Path, payload: dict, path: str, now, stderr) -> None:
    """A blocked call has no `PostToolUse`, so a refusal the hook does not write is nowhere
    (case 91). A log it cannot write never changes the refusal."""
    tool = str(payload.get("tool_name") or "a tool")
    try:
        line = format_line("frontierguard", payload, ["refused", tool, path], None, now)
        append(log_path(project_dir, now), line)
    except Exception as exc:  # noqa: BLE001 — the refusal stands whatever the log does
        print(f"frontierguard: refusal not logged: {exc}", file=stderr)


def refusal(path: str, found: list[tuple[str, str]], closed: list[str]) -> str:
    """The reason on stderr: each item with its closer where the box is open, each item closed
    with no closer, and how the line is closed."""
    parts = []
    if found:
        items = ", ".join(f"{item} (· {closer})" for item, closer in found)
        parts.append(f"{items} keeps the box [ ] beside a closer")
    if closed:
        parts.append(f"{', '.join(closed)} has a closed box with no closer")
    return (
        f"frontierguard: {path}: {'; '.join(parts)}; write the box and the closer in one edit "
        "of the whole line, [x] for an item ended and [-] for an item put off"
    )


def shell_refusal(tool: str) -> str:
    """The reason on stderr for a shell command that names the Frontier."""
    return (
        f"frontierguard: this {tool} command names {FRONTIER}; {FRONTIER} changes only by an "
        "Edit of the whole line or by a Write, and is read by Read or Grep, never through a "
        "shell command; a commit message names the Frontier in words, since a git commit whose "
        f"message names {FRONTIER} is refused too"
    )


def run(argv, *, stdin=None, stderr=None, project_dir: Path | None = None, now=None) -> int:
    stdin = sys.stdin if stdin is None else stdin
    stderr = sys.stderr if stderr is None else stderr
    project_dir = project_root() if project_dir is None else Path(project_dir)
    now = datetime.now().astimezone() if now is None else now
    try:
        payload = read_payload(stdin)
        if not payload:
            print("frontierguard: payload not readable, check skipped", file=stderr)
            return 0
        tool = payload.get("tool_name")
        tool_input = payload.get("tool_input")
        if tool in SHELLS:
            command = tool_input.get("command") if isinstance(tool_input, dict) else None
            if isinstance(command, str) and names_frontier(command):
                log_refusal(project_dir, payload, FRONTIER, now, stderr)
                print(shell_refusal(tool), file=stderr)
                return 2
            return 0
        if tool not in TOOLS:
            return 0
        file_path = tool_input.get("file_path") if isinstance(tool_input, dict) else None
        if not file_path or not is_frontier(file_path):
            return 0
        path = Path(str(file_path))
        if not path.is_absolute():
            path = project_dir / path
        text, _ = text_after(payload, path)
        if text is None:
            return 0  # the tool fails the call itself
        found = open_box_closers(text)
        closed = closed_boxes_without_closer(text)
        if found or closed:
            log_refusal(project_dir, payload, str(file_path), now, stderr)
            print(refusal(str(file_path), found, closed), file=stderr)
            return 2
    except Exception as exc:  # noqa: BLE001 — a hook that raises would fail the session
        print(f"frontierguard: check skipped: {exc}", file=stderr)
    return 0

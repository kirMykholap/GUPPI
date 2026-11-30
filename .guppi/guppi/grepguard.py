"""`guppi grepguard` — the `PreToolUse` hook on `Grep`, `Glob` and `Read` that leaves the
Decision pages out of every search over the wiki, keeps `ask-guppi` from reading one
(`rule-search-leaves-out-decisions`) (cases 664.1, 925.1), and keeps the searches of
`ask-guppi` off the archive (`rule-ask`) (case 1118.1).

For a `Grep` whose searched folder — its `path`, or the working directory of the payload
(`cwd`, else the project root) when the call has none — holds `vault/wiki/decisions/` and
does not lie in it, judged by `pageread.inside`, the hook prints
`hookSpecificOutput.updatedInput`: the input with `!**/decisions/**` at the end of its `glob`,
after a space when the `glob` holds another filter, and with no permission decision, so the
search runs as changed and prints no line and no path of a Decision page. The exclusion
stands last since the Grep tool reads its glob in order: with it first, `!**/decisions/** *.md`
still matched every Decision page (case 664). A call of the librarian is changed as any other
agent's.

The frame of `ask-guppi` names no reason to read a Decision page, so a call whose payload
names `ask-guppi` as `agent_type` — a `Read` whose `file_path`, or a `Grep` whose searched
path, is `vault/wiki/decisions/` or lies in it — is refused by `permissionDecision: deny`,
with a reason that names the path and the rule (case 925.1).

The frame of `ask-guppi` searches the archive, `vault/archive/` (`cleanup.archive_root`), by
slug alone, so for a call of `ask-guppi` (case 1118.1):
- a `Grep` whose searched folder lies in the archive is refused, with a reason that names the
  path, the form `vault/archive/**/<slug>.md`, the folders `vault/wiki/` and `vault/raw/` and
  `rule-ask`;
- a `Grep` over a folder that holds the archive gets `!**/archive/**` before
  `!**/decisions/**` at the end of its `glob`, and runs as changed;
- a `Glob` that can reach the archive is refused with the same kind of reason, unless the last
  part of its pattern holds none of `*`, `?`, `[` and `{` — one whole file name. The folder it
  searches, read as for a `Grep`, joined with its `pattern` (an absolute pattern taken as it
  stands, a pattern with no `/` read as if `**/` stood before it, since such a pattern matches
  a file name at any depth), has a literal head, the parts before the first part with a
  wildcard; the Glob reaches the archive when that head lies in the archive, or holds it while
  the parts after the head can match the parts of the archive path below it — `**` any parts,
  a part with a wildcard by `fnmatch` with the case of a Windows path ignored, `{a,b}` when one
  of its alternatives does. `estimate-ask-keeps-its-searches-off-the-archive` reads this.

A `glob` that already ends with the exclusions the call needs, in their order, is not changed;
otherwise the exclusions of that list at its end are taken off and the list is put at its end,
`!**/decisions/**` last. A `Grep` of another agent whose `path` is `vault/wiki/decisions/` or
lies in it — a search an agent makes only for a reason of its frame — a `path` that is one
file, a folder that holds neither the Decision pages nor, for `ask-guppi`, the archive, a
`Glob` of another agent, a `Read` of another agent or outside the Decision pages, a `Read` of
`ask-guppi` in the archive, any other tool, and a payload the hook cannot read pass unchanged:
exit 0, nothing printed. The hook refuses no call but those of `ask-guppi` above; the payload
is read as UTF-8, and an error lets the call pass with one line on stderr. Rule pages:
`vault/wiki/rules/rule-search-leaves-out-decisions.md`, `vault/wiki/rules/rule-ask.md`.
"""

import json
import os
import sys
from fnmatch import fnmatchcase
from pathlib import Path

from guppi.cleanup import archive_root
from guppi.event import project_root, read_payload
from guppi.pageread import inside
from guppi.pages import wiki_root

TOOL = "Grep"
READ = "Read"
GLOB = "Glob"
EXCLUSION = "!**/decisions/**"
ARCHIVE_EXCLUSION = "!**/archive/**"
ASK_AGENT = "ask-guppi"
RULE = "rule-search-leaves-out-decisions"
ARCHIVE_RULE = "rule-ask"
WILDCARDS = "*?[{"


def searched_folder(payload: dict, tool_input: dict, project_dir: Path, key: str = "path") -> Path:
    """The folder the call searches: its `path`, read from the working directory when it is
    relative, or that directory itself when the call names none; with `key` `file_path`, the
    file a `Read` opens, read the same way."""
    base = Path(str(payload.get("cwd") or project_dir))
    path = tool_input.get(key)
    if not path:
        return base
    found = Path(str(path))
    return found if found.is_absolute() else base / found


def deny(reason: str, stdout) -> int:
    output = {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    }
    print(json.dumps(output, ensure_ascii=False), file=stdout)
    return 0


def refused(path: Path, stdout) -> int:
    """Print the refusal of a Decision read by `ask-guppi`, naming the path and the rule."""
    return deny(
        f"{path} lies in vault/wiki/decisions/: ask-guppi reads no Decision page and names a"
        f" Decision by its slug ({RULE})",
        stdout,
    )


def archive_refused(path: str, stdout) -> int:
    """Print the refusal of a search of `ask-guppi` that reaches the archive by less than a
    slug, naming the path, the form allowed, the folders to search and the rule."""
    return deny(
        f"{path} reaches vault/archive/ by less than one whole file name: ask-guppi checks a"
        " slug in the archive by a Glob vault/archive/**/<slug>.md alone, and searches by"
        f" meaning or by a part of a name in vault/wiki/ and vault/raw/ ({ARCHIVE_RULE})",
        stdout,
    )


def guarded_glob(glob: str, exclusions: list[str] | None = None) -> str | None:
    """The glob with `exclusions` at its end, in their order, after a space when it holds
    another filter, the exclusions of the list already at its end taken off first; None when
    its end already holds the list."""
    exclusions = [EXCLUSION] if exclusions is None else exclusions
    words = glob.split()
    if words[-len(exclusions) :] == exclusions:
        return None
    while words and words[-1] in exclusions:
        words.pop()
    return " ".join(words + exclusions)


def alternatives(part: str) -> list[str]:
    """The part with each `{a,b}` written out, one string per alternative."""
    start = part.find("{")
    end = part.find("}", start + 1)
    if start < 0 or end < 0:
        return [part]
    head, tail = part[:start], part[end + 1 :]
    return [w for alt in part[start + 1 : end].split(",") for w in alternatives(head + alt + tail)]


def part_matches(pattern: str, name: str) -> bool:
    name = os.path.normcase(name)
    return any(fnmatchcase(name, os.path.normcase(alt)) for alt in alternatives(pattern))


def can_reach(tail: list[str], below: list[str]) -> bool:
    """Whether the parts `tail` of a pattern can match a path that opens with `below`."""
    if not below:
        return True
    if not tail:
        return False
    if tail[0] == "**":
        return can_reach(tail[1:], below) or can_reach(tail, below[1:])
    return part_matches(tail[0], below[0]) and can_reach(tail[1:], below[1:])


def glob_reaches(folder: Path, pattern: str, archive: Path) -> bool:
    """Whether a Glob of `pattern` in `folder` can reach a file in `archive`."""
    text = pattern.replace("\\", "/")
    if Path(pattern).is_absolute():
        base, text = Path(Path(pattern).anchor), text[len(Path(pattern).anchor) :]
    else:
        base = folder
        if "/" not in text.strip("/"):
            text = "**/" + text
    parts = [p for p in text.split("/") if p and p != "."]
    cut = next((i for i, p in enumerate(parts) if any(c in p for c in WILDCARDS)), len(parts))
    head = Path(os.path.abspath(base.joinpath(*parts[:cut])))
    if inside(head, archive):
        return True
    if not inside(archive, head):
        return False
    below = list(Path(os.path.abspath(archive)).parts[len(head.parts) :])
    return can_reach(parts[cut:], below)


def judge_glob(payload: dict, tool_input: dict, project_dir: Path, stdout) -> int:
    pattern = str(tool_input.get("pattern") or "")
    if not pattern:
        return 0
    last = pattern.replace("\\", "/").rstrip("/").split("/")[-1]
    if not any(c in last for c in WILDCARDS):
        return 0
    folder = searched_folder(payload, tool_input, project_dir)
    if not glob_reaches(folder, pattern, archive_root(project_dir)):
        return 0
    return archive_refused(f"{folder} with the pattern {pattern}", stdout)


def before(payload: dict, project_dir: Path, stdout) -> int:
    tool = payload.get("tool_name")
    if tool not in (TOOL, READ, GLOB):
        return 0
    tool_input = payload.get("tool_input")
    if not isinstance(tool_input, dict):
        return 0
    decisions = wiki_root(project_dir) / "decisions"
    ask = payload.get("agent_type") == ASK_AGENT
    if tool == GLOB:
        return judge_glob(payload, tool_input, project_dir, stdout) if ask else 0
    if tool == READ:
        if not ask or not tool_input.get("file_path"):
            return 0
        path = searched_folder(payload, tool_input, project_dir, "file_path")
        return refused(path, stdout) if inside(path, decisions) else 0
    folder = searched_folder(payload, tool_input, project_dir)
    archive = archive_root(project_dir)
    if ask and inside(folder, decisions):
        return refused(folder, stdout)
    if ask and inside(folder, archive):
        return archive_refused(str(folder), stdout)
    if folder.is_file():
        return 0
    exclusions = []
    if ask and inside(archive, folder):
        exclusions.append(ARCHIVE_EXCLUSION)
    if inside(decisions, folder) and not inside(folder, decisions):
        exclusions.append(EXCLUSION)
    if not exclusions:
        return 0
    glob = guarded_glob(str(tool_input.get("glob") or ""), exclusions)
    if glob is None:
        return 0
    output = {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "updatedInput": {**tool_input, "glob": glob},
        }
    }
    print(json.dumps(output, ensure_ascii=False), file=stdout)
    return 0


def run(argv, *, stdin=None, stdout=None, stderr=None, project_dir: Path | None = None) -> int:
    stdin = sys.stdin if stdin is None else stdin
    stdout = sys.stdout if stdout is None else stdout
    stderr = sys.stderr if stderr is None else stderr
    project_dir = project_root() if project_dir is None else Path(project_dir)
    try:
        payload = read_payload(stdin)
        if not payload:
            return 0
        return before(payload, project_dir, stdout)
    except Exception as exc:  # noqa: BLE001 — a hook that raises would fail the call
        print(f"grepguard: passed unchanged: {exc}", file=stderr)
        return 0

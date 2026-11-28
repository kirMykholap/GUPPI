"""Reading vault pages: frontmatter, `## ` sections, and the folders they live in.

Shared by `render`, `lint`, `generate`, `cleanup`, `prespec`, `archive`, `pageread`, `ship`,
`check` and `cli`. A page is a
Markdown file under `vault/wiki/<category>/`, its properties in a YAML block between `---`
lines, its body in H2 sections. A ref field — `REF_FIELDS` — holds its slugs as quoted
wikilinks, `"[[slug]]"`, so Obsidian's graph, backlinks and Bases see them; `read_page`
strips the brackets, so every reader sees the bare slug, and a page written without them
reads the same (case 148.1). Nothing here writes.
"""

import importlib.util
import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

CATEGORIES = ("entities", "rules", "estimates", "lessons", "insights", "decisions")
SECTION = "## "
HISTORY = "## History"  # the record of a page's changes, its last section
MARKER = re.compile(r"^<!-- (/?)([^\s]+) -->$")
REF_FIELDS = (  # the fields whose values are slugs of pages (case 148.1)
    "parent",
    "children",
    "estimates",
    "target",
    "insight",
    "addressed_by",
    "deferred_by",
    "create",
    "update",
    "delete",
    "defer",
    "supersedes",
    "superseded_by",
    "applies_to",  # the edge Rule → Entity (case 305)
    "rules",  # its backlink, computed by generate (case 305.3)
)
WIKILINK_VALUE = re.compile(r"^\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]$")
SHIPPED = "guppi"  # the `origin` and `sprint` of a page in the clean version (case 804.4)
# the words of a line of `guppi ship` and of a finding of `guppi lint` on a page that
# `is_draft_core` accepts (case 822)
DRAFT_CORE = "a page with core: true that is draft"
# the date a line of `## History` opens with, as `Vault.history` of `.guppi/guppi/generate.py`
# and `mark` of `.guppi/guppi/sprint_close.py` write it; `history_cases` of `.guppi/guppi/box.py`
# imports it (case 788.5) (as set in case 1067)
HISTORY_DATE = re.compile(r"^- (\d{4}-\d\d-\d\d)\b")
# a status a line of `## History` sets, `status: <before> → <after>`, as the cascade and the
# readings of `.guppi/guppi/generate.py` and the close of `.guppi/guppi/sprint_close.py` write
# it (case 996.1) (as set in case 1067)
STATUS_SET = re.compile(r"\bstatus: \S+ → (\w+)\b")


def status_lines(page: "Page") -> list[tuple[str, str]]:
    """`(date, status)` of each status that a line of the `## History` of the page sets, in
    the order of the History; `date` empty for a line that opens with no date. The one reader
    of a status line of `## History` and of its date, by which `is_draft_core` and `guppi
    backlog` of `.guppi/guppi/backlog.py` judge (case 996.1) (as set in case 1067)."""
    found: list[tuple[str, str]] = []
    for line in page.sections.get(HISTORY, "").splitlines():
        if not line.startswith("- "):
            continue
        date = HISTORY_DATE.match(line)
        for status in STATUS_SET.findall(line):
            found.append((date.group(1) if date else "", status))
    return found


def is_core(page: "Page") -> bool:
    """True when the page carries `core: true`: it ships in the clean version that `guppi
    ship` writes. The one judgment of the field, which `lint` and `ship` import (case 804.4)."""
    return page.props.get("core") is True


def is_draft_core(page: "Page", by_slug: dict[str, "Page"]) -> bool:
    """True when the page is a rule or an entity that `is_core` accepts, whose `status` is
    `draft`, and that blocks the clean build: its `## History` holds no line that set its
    status to `built`, by `status_lines`, or one of its Estimates, looked up in `by_slug`, stands
    `failed`. A page `built` before that only waits for the reading of a newer Estimate is
    not accepted (case 996.1). The one judgment of a draft page with `core: true`, which `guppi
    ship` of `.guppi/guppi/ship.py` imports, to write no clean version while one stands, and
    `guppi lint` of `.guppi/guppi/lint.py`, to report each one where `ship_stands` answers yes
    (cases 822, 996.1)."""
    if not (
        page.category in ("entities", "rules")
        and is_core(page)
        and str(page.props.get("status")) == "draft"
    ):
        return False
    if not any(status == "built" for _, status in status_lines(page)):
        return True
    value = page.props.get("estimates") or []
    estimates = [by_slug.get(str(slug)) for slug in (value if isinstance(value, list) else [value])]
    return any(e is not None and str(e.props.get("status")) == "failed" for e in estimates)


def list_of(value) -> list[str]:
    """The slugs of a list field, a single value read as a list of one, an empty or absent
    field as none."""
    if not value:
        return []
    return [str(v) for v in value] if isinstance(value, list) else [str(value)]


def is_put_off(page: "Page") -> bool:
    """True when the page is an Estimate that stands `pending` and whose `deferred_by` holds
    at least one slug: a check that a `defer` put off, which keeps no page from `built` and
    earns no `unread` finding, while a `failed` one is counted whatever its `deferred_by`
    holds. The one judgment of a put-off Estimate, which `counted_estimates` and
    `check_unread` of `.guppi/guppi/lint.py` import (case 1097.1)."""
    return (
        page.category == "estimates"
        and str(page.props.get("status")) == "pending"
        and bool(list_of(page.props.get("deferred_by")))
    )


def counted_estimates(page: "Page", by_slug: dict[str, "Page"]) -> list["Page"]:
    """The Estimates that count for the status of a rule or an entity: for each slug of its
    `estimates`, in order, the page `by_slug` gives when that page is of the category
    `estimates`, does not stand `archived` — a `delete` of the same run leaves its file under
    `wiki/estimates/` until `cleanup` (case 328) — and is not accepted by `is_put_off`. A slug
    that names no page, or a page of another category, is not counted. The one judgment of
    the Estimates that count, which `cascade` of `.guppi/guppi/generate.py` and
    `check_status` of `.guppi/guppi/lint.py` import, so the cascade and lint answer alike
    (case 1097.1)."""
    out = []
    for slug in list_of(page.props.get("estimates")):
        estimate = by_slug.get(slug)
        if (
            estimate is not None
            and estimate.category == "estimates"
            and str(estimate.props.get("status")) != "archived"
            and not is_put_off(estimate)
        ):
            out.append(estimate)
    return out


def ship_stands() -> bool:
    """True when the module `guppi.ship` can be found, by `importlib.util.find_spec`: the
    repository of GUPPI holds it, and the clean version that `guppi ship` writes, which a
    project installs, does not. The one judgment of whether the command `ship` stands, which
    `guppi check` of `.guppi/guppi/check.py`, the list of commands of `.guppi/guppi/cli.py`
    and the report of a draft page with `core: true` of `guppi lint` of
    `.guppi/guppi/lint.py` import (cases 820, 822)."""
    return importlib.util.find_spec("guppi.ship") is not None


def has_no_parent(props: dict) -> bool:
    """True when the `parent` field of the props is empty or absent: a root MOC, or a
    placeholder not yet placed. The one judgment of a page with no parent, which `group_of`
    of `.guppi/guppi/glossary.py`, `check_method` of `.guppi/guppi/lint.py` and
    `form_finding` of `.guppi/guppi/prespec.py` import (case 877.1)."""
    return not props.get("parent")


def slug_of(value):
    """The slug inside a `[[slug]]` value; any other value as it is."""
    if isinstance(value, str):
        match = WIKILINK_VALUE.match(value.strip())
        if match:
            return match.group(1).strip()
    return value


def strip_refs(props: dict) -> dict:
    """The props with every ref field read through its brackets, in place."""
    for key in REF_FIELDS:
        value = props.get(key)
        if isinstance(value, list):
            props[key] = [slug_of(v) for v in value]
        elif isinstance(value, str):
            props[key] = slug_of(value)
    return props


@dataclass
class Page:
    category: str
    slug: str
    path: Path
    props: dict = field(default_factory=dict)
    sections: dict[str, str] = field(default_factory=dict)
    error: str | None = None

    def section(self, name: str) -> str | None:
        return self.sections.get(name)


def wiki_root(project_dir: Path) -> Path:
    return project_dir / "vault" / "wiki"


def split_frontmatter(text: str) -> tuple[str | None, str]:
    """`(yaml block, body)`; the block is None when the file does not open with `---`."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            return "\n".join(lines[1:index]), "\n".join(lines[index + 1 :])
    return None, text


def section_starts(lines: list[str]) -> set[int]:
    """The indexes of the lines that open an H2 section of the page. A heading inside a
    `<!-- slug -->` … `<!-- /slug -->` block belongs to the block: a render section may carry
    the headings of the file it produces. The one walk of `split_sections` and
    `history_line`."""
    starts: set[int] = set()
    closed = {m.group(2) for m in map(MARKER.match, lines) if m and m.group(1)}
    open_markers: list[str] = []
    for index, line in enumerate(lines):
        match = MARKER.match(line)
        if match:
            closing, name = match.groups()
            if closing:
                if open_markers and open_markers[-1] == name:
                    open_markers.pop()
            elif name in closed:  # a lone child marker in a frame opens nothing
                open_markers.append(name)
        if line.startswith(SECTION) and not open_markers:
            starts.add(index)
    return starts


def split_sections(body: str) -> dict[str, str]:
    """H2 heading → the text under it, leading and trailing blank lines removed; the
    headings by `section_starts`."""
    sections: dict[str, str] = {}
    current: str | None = None
    buffer: list[str] = []

    def close():
        if current is not None:
            sections[current] = "\n".join(buffer).strip("\n")

    lines = body.splitlines()
    starts = section_starts(lines)
    for index, line in enumerate(lines):
        if index in starts:
            close()
            current = line.strip()
            buffer = []
        elif current is not None:
            buffer.append(line)
    close()
    return sections


def history_line(text: str) -> int | None:
    """The 1-based line of the page's own `## History` heading in the whole file, frontmatter
    included, by the walk of `split_sections`; None when the page has none (case 420.1)."""
    lines = text.splitlines()
    for index in sorted(section_starts(lines)):
        if lines[index].strip() == HISTORY:
            return index + 1
    return None


def read_page(path: Path, category: str) -> Page:
    page = Page(category=category, slug=path.stem, path=path)
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        page.error = f"unreadable: {exc}"
        return page
    block, body = split_frontmatter(text)
    if block is None:
        page.error = "no frontmatter"
    else:
        try:
            props = yaml.safe_load(block) or {}
        except yaml.YAMLError as exc:
            page.error = f"frontmatter is not YAML: {exc}"
            props = {}
        if not isinstance(props, dict):
            page.error = "frontmatter is not a mapping"
            props = {}
        page.props = strip_refs(props)
    page.sections = split_sections(body)
    return page


def page_paths(wiki: Path, category: str) -> list[Path]:
    """The files of a category folder that are pages: each `*.md` but a `schema.md`. The one
    judgment of a page file, which `read_category` and `link_names` of `.guppi/guppi/lint.py`
    share (case 977)."""
    folder = wiki / category
    if not folder.is_dir():
        return []
    return [p for p in sorted(folder.glob("*.md")) if p.stem != "schema"]


def read_category(wiki: Path, category: str) -> list[Page]:
    return [read_page(p, category) for p in page_paths(wiki, category)]


def read_vault(wiki: Path) -> dict[str, list[Page]]:
    return {category: read_category(wiki, category) for category in CATEGORIES}

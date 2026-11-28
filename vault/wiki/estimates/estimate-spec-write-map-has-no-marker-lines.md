---
type: estimate
kind: QA
status: passed
target: "[[rule-spec-write]]"
purpose: Whether the maps of the plan file and of spec.md hold no line that only marks where they start or end, are found by their first line by one function one document at a time, each in a spec.md of several approved documents, and end before a heading, a --- separator or an approval stamp, and whether a map of the old form between two HTML comment lines is still found and rebuilt in the new form
method: uv run --project .guppi pytest .guppi/tests/test_ratified.py .guppi/tests/test_spec.py -k map
origin: raw/2026-11-28/1134/ledger.md#case-1092
sprint: plugin
created: 2026-11-28
tags: [hooks, harness, workflow]
---

## Criterion

When:
The `Stop` hook `uv run --project .guppi guppi ratified` of `.guppi/guppi/ratified.py` writes, places or removes a Case in the Cases file beside the plan file of the session, or in `raw/<date>/<hi HHMM>/spec.md`.
**＋** Or `uv run --project .guppi guppi ratified --boxes` runs after an edit of a `spec.md` of a session folder.
**＋** Or the hook `guppi spec` of `.guppi/guppi/spec.py` appends the approved plan to `raw/<date>/<hi HHMM>/spec.md`.

Then:
The map of the plan file and each map of `spec.md` hold no HTML comment line, and no other line that only marks where the map starts or ends.
**＋** A map opens with its first line, which starts with the bold words `Map of the Cases`, right under the title line of its document: in `spec.md` the text from one approval stamp line to the next, and in the plan file the whole file.
**＋** A map ends just before the first heading, `---` separator line or approval stamp line below its first line, or at the end of its document, and each rebuild replaces it whole, so each document holds one map.
**＋** One function of `.guppi/guppi/ratified.py` finds where a map stands, one document at a time, so that in a `spec.md` of several approved documents it finds the map of each one; the rebuild of the map of the plan file, the rebuild of the maps of `spec.md`, the choice of the documents of `spec.md` that hold a map and the check of `.guppi/guppi/spec.py` whether the approved plan already stands in `spec.md` all use it.
**＋** A map of the old form, which opens and closes with the HTML comment lines that `.guppi/guppi/ratified.py` wrote before this change, is still found: it ends at its closing comment line, or, where that line is missing, where a map of the new form ends, and it is cut out and rebuilt in the new form.
**＋** When the approved plan lands in `spec.md`, the map of its document is rebuilt there and opens with the line of `spec.md`, and a plan that already stands in the file is not appended again, even when the hook runs twice, while a second approval of the session appends under `---` and its stamp.
**－** A line that starts with the words `Map of the Cases` and stands below a Case heading of its document opens no map.

## Result

2026-11-28, Retro of session 1134, `uv run --project .guppi pytest .guppi/tests/test_ratified.py .guppi/tests/test_spec.py -k map`: 31 passed after `ruff format`; the tests assert that no line of a map opens with `<!--`, that each map is found by `map_spans` one document at a time (two documents of a spec.md each found, cut and rebuilt), that a map with no heading below it ends before the `---` separator and the next stamp, that an old map with and without its closing line is rebuilt in the new form, that the head words below a Case heading open no map, and that an approval run twice leaves one copy; the live plan file and spec.md of this session, rebuilt by the hook after the code change, each hold one line that opens with `**Map of the Cases**` and no `<!-- map` or `<!-- /map -->` line (grep)

## History

- 2026-11-28 created · [[decision-case-1092]]
- 2026-11-28 status: pending → passed · raw/2026-11-28/1134/ledger.md#L15

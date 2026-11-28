---
type: estimate
kind: QA
status: pending
target: "[[rule-github-repository]]"
purpose: Whether checks.yml runs guppi test on ubuntu-latest in the job test-linux on each push and pull request, beside its Windows jobs, with no Linux run of style or lint, and whether the ruleset on main leaves that job out of its required checks
method: "by hand: .github/workflows/checks.yml read against the Criterion; by hand, after a push of a branch other than prod to GitHub: the output of gh run view --log of the run of checks.yml on that push and the required checks of the ruleset on main, read on GitHub, read against the Criterion, written into the estimate line"
origin: raw/2026-11-28/1134/ledger.md#case-1094.1
sprint: plugin
created: 2026-11-28
tags: [github, ci, tests]
---

## Criterion

When:
Someone pushes a branch other than `prod` to the repository `GUPPI` on GitHub, or opens a pull request there, and `.github/workflows/checks.yml` runs, as `rule-github-repository` sets it.

Then:
The job `test-linux` runs `uv run --project .guppi guppi test` on `ubuntu-latest` and shows its result on the run.
**＋** The jobs `style`, `test` and `lint` run on `windows-latest`, as before.
**－** The ruleset on `main` does not require the job `test-linux`, so its red result blocks no merge into `main`.
**－** No job of `.github/workflows/checks.yml` runs `uv run --project .guppi guppi style` or `uv run --project .guppi guppi check` on `ubuntu-latest`.

## History

- 2026-11-28 created · [[decision-case-1094.1]]

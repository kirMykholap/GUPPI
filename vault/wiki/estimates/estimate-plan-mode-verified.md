---
type: estimate
kind: QA
status: passed
target: "[[rule-plan-mode]]"
purpose: Across Plan Mode a create whose purpose the vault already carries is named in the Case before ratification, and the pre-spec hook runs before the plan is written, which is still written
method: "uv run --project .guppi pytest .guppi/tests/test_spec.py .guppi/tests/test_prespec.py, the pipeline over the children; by hand, at the Retro of a session whose Spec holds a create without a ref: the context of that Case in the spec.md of the session folder read against the index lines of the category of its slug and the Criterion, that spec.md named in the estimate line"
checked: 2026-10-03
origin: guppi
sprint: guppi
created: 2026-12-01
tags: [session, workflow]
core: true
---

## Criterion

When:
`case-guppi` builds a Case that proposes a `create` without a `ref` and runs the vault query first, and later the person approves the plan at `ExitPlanMode`.

Then:
A `create` for a page whose `purpose` an index line already carries is named in the `context` of the Case before ratification.
**＋** At `ExitPlanMode` the hook of `rule-prespec-hook` runs before the plan is written, and once it lets the call through, the hook of `rule-spec-capture` still writes the plan into the session's `spec.md`.

## Result

2026-10-03, passed in the repository of GUPPI.

## History

- 2026-12-01 shipped with GUPPI

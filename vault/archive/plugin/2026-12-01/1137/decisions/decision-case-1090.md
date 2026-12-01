---
type: decision
case: "1090"
status: archived
update: ["[[rule-clean-branch]]"]
origin: raw/2026-11-28/0041/ledger.md#case-1090
sprint: plugin
created: 2026-11-28
tags: [ci, git, plugin]
---

## Problem

The step of `prod.yml` that tests the clean copy before the commit has never run on GitHub, so its Estimate stays `pending`, `rule-clean-branch` stays `draft` and the milestone The clean branch stays open.

## Recommend

- **The version of the new tag**
  - Recommended: (a) `prod-0.4.0`.
  - Answer: agreed, (a).
- **Who pushes, and when the run is read**
  - Recommended: (a) the agent runs the two test commands on this machine, then pushes `plugin` and the tag after the person's word, waits for the run and keeps its log for the reading in this session.
  - Answer: agreed, (a).
- **Change**
  - Asked: at `/pre-spec`, the owner pushes by hand, by `!`, as `rule-github-repository` sets it, in place of a push by the agent; neither that rule nor the sprint page changes.
  - Taken: the task that opens with `stop:` waits for the owner's action. Work Mode runs the two local tests, then stops and gives the commands whole. The owner runs them, and the agent then watches the run and keeps its log. A `failed` reading now comes only from a failed test step on a run whose `guppi ship` exited 0.

## History

- 2026-11-28 created · raw/2026-11-28/0041/ledger.md#case-1090
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

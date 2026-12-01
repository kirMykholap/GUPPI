---
type: decision
case: "1123"
status: archived
create: ["[[estimate-skill-merge-main-takes-the-base-from-github]]"]
update: ["[[rule-skill-merge-main]]"]
origin: raw/2026-12-01/0033/ledger.md#case-1123
sprint: plugin
created: 2026-12-01
tags: [git, workflow, sprint, harness]
---

## Problem

Step 3 of `/merge-main` takes the base from a local copy of `main` that no fetch keeps up to date. When `main` has moved on, the file lists start from a wrong commit and can show every file of the branch as changed on both sides.

## Recommend

- **Where step 3 takes the base**
  - Recommended: (b) a walk back through main's history on GitHub: keep each listed commit the branch holds, take the newest by `git merge-base --independent`, stop when none or more than one is left.
  - Answer: (b), as recommended.
- **Which shell the commands run in**
  - Recommended: (a) one sentence in the skill: its commands run in the Bash tool.
  - Answer: (a), as recommended.
- **What step 3 does when the file list is cut**
  - Recommended: (a) stop at 300: write into `merge.md` that the list may be cut, build no Case and tell the person.
  - Answer: (a), as recommended.
- **How the fix is checked**
  - Recommended: (b) a new lasting check of the rule, read by hand after the next `/merge-main`.
  - Answer: (b), as recommended.

## History

- 2026-12-01 created · raw/2026-12-01/0033/ledger.md#case-1123
- 2026-12-01 status: current → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

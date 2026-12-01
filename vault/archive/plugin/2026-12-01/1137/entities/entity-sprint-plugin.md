---
type: entity
kind: Leaf
purpose: "GUPPI ships as a Claude Code plugin: a clean version built by CI on a branch of its own, on GitHub with a README and ready for pull requests from others, and the close of a sprint works with no fix by hand"
status: archived
parent: "[[entity-sprint]]"
estimates: ["[[estimate-sprint-plugin-close-steps-run-from-the-line]]", "[[estimate-sprint-plugin-readme-describes-the-project]]", "[[estimate-sprint-plugin-ci-writes-a-clean-branch]]", "[[estimate-sprint-plugin-installs-as-a-plugin]]", "[[estimate-sprint-plugin-check-finds-no-bare-slug-link]]", "[[estimate-sprint-plugin-lesson-root-cause-holds-no-bare-link]]", "[[estimate-sprint-plugin-link-graph-is-gone]]", "[[estimate-sprint-plugin-frontierguard-build-read-its-folders-readers]]", "[[estimate-sprint-plugin-case-guppi-level-trial-decided]]", "[[estimate-sprint-plugin-done-counts-a-one-off-reading]]", "[[estimate-sprint-plugin-uv-build-range-holds-the-uv-of-the-machine]]", "[[estimate-sprint-plugin-passed-one-off-estimate-is-not-read-again]]", "[[estimate-sprint-plugin-skills-name-the-main-branch-by-its-setting]]", "[[estimate-sprint-plugin-vault-writer-texts-name-the-main-branch]]", "[[estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main]]", "[[estimate-sprint-plugin-retro-loads-in-the-cli]]", "[[estimate-sprint-plugin-plugin-milestone-holds-the-merge-and-the-close]]", "[[estimate-sprint-plugin-code-mode-cost-measured]]", "[[estimate-sprint-plugin-code-mode-hooks-answer-its-calls]]", "[[estimate-sprint-plugin-edit-takes-a-file-a-hook-changed]]", "[[estimate-sprint-plugin-first-sketch-picture-is-small]]", "[[estimate-sprint-plugin-review-check-left-the-sprint]]", "[[estimate-sprint-plugin-git-init-step-read-from-the-earlier-trial]]", "[[estimate-sprint-plugin-readings-due-taken-before-the-close]]", "[[estimate-sprint-plugin-clean-branch-milestone-is-closed]]", "[[estimate-sprint-plugin-branch-holds-the-merge-of-main]]", "[[estimate-sprint-plugin-merge-line-is-closed]]"]
origin: raw/2026-10-10/1713/ledger.md#case-756.1
sprint: plugin
created: 2026-10-10
tags: [sprint, workflow]
---

## Purpose

GUPPI ships as a Claude Code plugin: a clean version built by CI on a branch of its own, on GitHub with a README and ready for pull requests from others, and the close of a sprint works with no fix by hand. Done when every Estimate of this page passes, a one-off Estimate, which carries `once: true`, by one reading that passes, a failed one worked on until a reading passes: the close steps run from the close line, the README describes the project, CI writes the clean branch, and the clean branch installs as a plugin. Each Estimate of this page is read before the close of the sprint; one that has not passed by then goes to the archive with this page, its status kept in the record of the close (rule-sprint-close).

## Milestones

### The plugin

- the close of `plugin` — `/sprint-close`, a session of its own

## Backlog

- The category set as data: the person sets the categories of a project, the development set entity, rule, estimate by default, and the harness holds them as data, so a changed set rewrites no rule; taken out of rule-morph (case 802); the categories discussion of session 1119, vault/archive/migration/2026-09-17/1119/raw/categories-discussion.md
- The rest of Work Mode past the skill /work: the test of each Estimate written first and turned green, and the full model the person plans; taken out of rule-work-mode (case 962)
- The Spec box, its second part: a conserved Spec checked against the pages changed after it was conserved, a Case on such a page built again, ratified again and written into the folder of the conserved Spec, and a conserved Spec taken after other Cases of its session; taken out of rule-spec-box (case 962)
- The check of a pull request from another account: a pull request from a second account runs the checks of CI on GitHub and the owner reviews and merges it; taken out of the sprint, since no such pull request will come soon (case 1096)

## Closed

- The sprint turn and GitHub: the repository on GitHub set up so that a pull request from another person is easy to review (case 794)
- The name of the main branch: a project whose main branch is not main sets its name at the setup, and the code and the skills read it (case 1070)
- The clean version made into a Claude Code plugin: written into a local folder by `guppi ship --allow-draft`, it installs into an empty project, `/guppi:install` copies GUPPI there and `/hi` runs there (case 1075)
- The setup of a new project: `rule-morph` and `rule-skill-setup` built, the setup Case at the first `/hi` after `/guppi:install` before the first sprint (case 1075)
- The README on what the project is and what it is for and on its main parts and its use, as the person confirmed it (case 1075)
- The clean branch: CI writes a clean version of the project, with no case references and no session data, to the branch `prod` on a tag of the form `prod-x.y.z`, read on the tag `prod-0.3.0` (case 1119)
- The merge of `main` into `plugin`: `main` at `ab99ab9d424c23400de8090faacd70f6e6d79b73` merged by `/merge-main`, with no file changed (case 1122)

## History

- 2026-10-10 created · [[decision-case-756.1]]
- 2026-10-10 estimate estimate-sprint-plugin-close-steps-run-from-the-line added · [[decision-case-756.2]]
- 2026-10-10 estimate estimate-sprint-plugin-readme-describes-the-project added · [[decision-case-756.3]]
- 2026-10-10 estimate estimate-sprint-plugin-pull-requests-reviewed-on-github added · [[decision-case-756.4]]
- 2026-10-10 estimate estimate-sprint-plugin-ci-writes-a-clean-branch added · [[decision-case-756.5]]
- 2026-10-10 estimate estimate-sprint-plugin-installs-as-a-plugin added · [[decision-case-756.6]]
- 2026-10-11 updated: the note on the opening and the close of a sprint leaves the milestone The sprint turn and GitHub; the Purpose names only the close · [[decision-case-774]]
- 2026-10-13 updated: the milestone The sprint turn and GitHub closed — out of Milestones, named in Closed (case 794) · [[decision-case-794]]
- 2026-10-13 updated: the milestone The plugin names rule-morph, the install step; the Backlog takes the category set as data, out of rule-morph (case 802) · [[decision-case-802]]
- 2026-10-13 updated: the item of The clean branch links rule-clean-branch and the Estimate of the live run (case 804) · [[decision-case-804.7]]
- 2026-10-14 deferred · [[decision-case-805]]
- 2026-10-14 updated: the clean branch: guppi ship removes each bracket that holds a pointer; the pages are reworded by a Case of the next session (case 807.1) · [[decision-case-807.1]]
- 2026-10-14 updated: the milestone The clean branch says what remains after the rewording of the pages · [[decision-case-809]]
- 2026-10-14 updated: the milestone The clean branch says what remains after the fix of guppi ship for the example Case · [[decision-case-815]]
- 2026-10-15 defer by decision-case-805 superseded · [[decision-case-822.1]]
- 2026-10-15 updated: the question put off by decision-case-805 is decided by case 822: the passed Estimates of the shipped pages ship, and the tests ship · [[decision-case-822.1]]
- 2026-10-15 updated: the milestone line of rule-morph names what remains of the install step · [[decision-case-817]]
- 2026-10-15 updated: the milestone line of rule-morph names the setup Case, its order before the first sprint and what remains of it · [[decision-case-825]]
- 2026-10-15 deferred · [[decision-case-830]]
- 2026-10-16 defer by decision-case-830 superseded · [[decision-case-847]]
- 2026-10-16 updated: the milestone The clean branch names the tag form prod-x.y.z and the draft core pages that stop the run; the defer of decision-case-830 taken up · [[decision-case-847]]
- 2026-10-31 updated: the Backlog takes the open work of rule-work-mode and rule-spec-box as notes · [[decision-case-962]]
- 2026-11-01 estimate estimate-sprint-plugin-check-finds-no-bare-slug-link added · [[decision-case-973]]
- 2026-11-01 estimate estimate-sprint-plugin-lesson-root-cause-holds-no-bare-link added · [[decision-case-978]]
- 2026-11-02 updated: the milestone The clean branch names the pages that block the build · [[decision-case-996.2]]
- 2026-11-02 estimate estimate-sprint-plugin-link-graph-is-gone added · [[decision-case-999.1]]
- 2026-11-02 updated: the milestone item of rule-morph says that it carries no core until it is built · [[decision-case-1001]]
- 2026-11-03 updated: the item of rule-morph built but for its readings; the name of the main branch joins the backlog · [[decision-case-1017.4]]
- 2026-11-03 estimate estimate-sprint-plugin-frontierguard-build-read-its-folders-readers added · [[decision-case-1019.3]]
- 2026-11-03 updated: the Backlog asks whether every Estimate that reads a transcript is split into a one-off Estimate and a lasting one · [[decision-case-1019.4]]
- 2026-11-03 deferred · [[decision-case-1021]]
- 2026-11-20 estimate estimate-sprint-plugin-case-guppi-level-trial-decided added · [[decision-case-1029.4]]
- 2026-11-23 updated: the Backlog keeps the MIT license text of the clean copy · [[decision-case-1043.2]]
- 2026-11-25 updated: a one-off Estimate is done once it is read · [[decision-case-1046]]
- 2026-11-25 estimate estimate-sprint-plugin-done-counts-a-one-off-reading added · [[decision-case-1046]]
- 2026-11-25 deferred · [[decision-case-1050]]
- 2026-11-25 updated: the Backlog line of the MIT license text of the clean copy leaves, decided by case 1049 and case 1052 · [[decision-case-1052]]
- 2026-11-25 updated: a one-off Estimate is done when one reading passes, a failed reading not done; the Backlog asks whether a passed one-off Estimate is never read again · [[decision-case-1057.1]]
- 2026-11-26 estimate estimate-sprint-plugin-uv-build-range-holds-the-uv-of-the-machine added · [[decision-case-1059]]
- 2026-11-26 updated: the Backlog question whether a passed one-off Estimate is read again is decided: it is not · [[decision-case-1063.1]]
- 2026-11-26 estimate estimate-sprint-plugin-passed-one-off-estimate-is-not-read-again added · [[decision-case-1063.1]]
- 2026-11-26 updated: the item of the name of the main branch leaves the Backlog for Closed · [[decision-case-1070.3]]
- 2026-11-26 estimate estimate-sprint-plugin-skills-name-the-main-branch-by-its-setting added · [[decision-case-1070.4]]
- 2026-11-26 estimate estimate-sprint-plugin-vault-writer-texts-name-the-main-branch added · [[decision-case-1070.5]]
- 2026-11-26 estimate estimate-sprint-plugin-setup-takes-a-main-branch-other-than-main added · [[decision-case-1070.7]]
- 2026-11-26 updated: the Backlog question whether every Estimate that reads a transcript is split is decided: it is, for each Estimate a Case creates, gives a new method or gives a new Criterion · [[decision-case-1071.1]]
- 2026-11-27 estimate estimate-sprint-plugin-retro-loads-in-the-cli added · [[decision-case-1072.2]]
- 2026-11-27 defer by decision-case-1021 superseded · [[decision-case-1075]]
- 2026-11-27 defer by decision-case-1050 superseded · [[decision-case-1075]]
- 2026-11-27 updated: taken up: the finished items of the milestone The plugin leave for Closed, the merge line stands before the close line; the defers of decision-case-1021 and decision-case-1050 retired · [[decision-case-1075]]
- 2026-11-27 estimate estimate-sprint-plugin-plugin-milestone-holds-the-merge-and-the-close added · [[decision-case-1075]]
- 2026-11-27 estimate estimate-sprint-plugin-code-mode-cost-measured added · [[decision-case-1079.1]]
- 2026-11-27 estimate estimate-sprint-plugin-code-mode-hooks-answer-its-calls added · [[decision-case-1079.2]]
- 2026-11-27 estimate estimate-sprint-plugin-edit-takes-a-file-a-hook-changed added · [[decision-case-1085.9]]
- 2026-11-27 estimate estimate-sprint-plugin-first-sketch-picture-is-small added · [[decision-case-1086]]
- 2026-11-28 updated: the check of a pull request from another account taken out of the sprint into its Backlog · [[decision-case-1096]]
- 2026-11-28 estimate estimate-sprint-plugin-git-init-step-read-from-the-earlier-trial added · [[decision-case-1098.7]]
- 2026-11-30 estimate estimate-sprint-plugin-readings-due-taken-before-the-close added · [[decision-case-1107]]
- 2026-11-30 updated: the milestone The clean branch moves to Closed, its CI run read · [[decision-case-1119]]
- 2026-11-30 estimate estimate-sprint-plugin-clean-branch-milestone-is-closed added · [[decision-case-1119]]
- 2026-12-01 estimate estimate-sprint-plugin-branch-holds-the-merge-of-main added · [[decision-case-1122.1]]
- 2026-12-01 updated: the merge of main ab99ab9d424c23400de8090faacd70f6e6d79b73 into plugin done; the merge line leaves the milestone The plugin for Closed · [[decision-case-1122.2]]
- 2026-12-01 estimate estimate-sprint-plugin-merge-line-is-closed added · [[decision-case-1122.2]]
- 2026-12-01 updated: the close of the sprint, case 1126: its readings taken in the closing session, the close line run by the librarian · [[decision-case-1126]]
- 2026-12-01 status: draft → built · cascade
- 2026-12-01 status: built → archived · the close of sprint plugin (sprint-close)
- 2026-12-01 archived · cleanup

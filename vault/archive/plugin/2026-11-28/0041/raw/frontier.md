# Frontier — 2026-11-28 0041

## Cases

- [-] C1 — `rule-clean-branch`, `estimate-sprint-plugin-ci-writes-a-clean-branch`, The clean branch: CI writes a clean version of the project to a branch of its own; waits for the owner to push `plugin` and a tag `prod-x.y.z` on its last commit, and for the CI run it starts to be read · sprint · defer
- [x] C2 — The first Plan Mode on the new code, the live check of Case 1087: the plan view shows the map alone, the Cases stand in `<plan stem>.cases.md`, the approval writes both into `spec.md`; `estimate-spec-write-shows-the-boxes-in-the-plan-file` stays open for it · brief · work
- [x] C3 — The two tests of `plan_path` with Windows paths fail on the Linux runner of `prod.yml` (`test_event.py:82`, `test_gate.py:157`), so the run of `prod-0.4.0` wrote nothing to `prod` · person · case 1091

Backlog: 5 items

## Work

- [x] W1 — `estimate-spec-write-readers-take-the-cases-file` — its reading, `read` line 830 of the 2214 Spec · brief · work

## Ask

- [x] A1 — case 1090 — the owner runs by hand, after `!`, `git push origin plugin`, `git tag prod-0.4.0 plugin` and `git push origin prod-0.4.0`, and tells the agent the three commands have run · stop · work
- [x] A2 — case 1091 — the owner runs by hand, after the fix is committed on `plugin`, `! git push origin plugin`, `! git tag prod-0.4.1 plugin` and `! git push origin prod-0.4.1`, and says that they ran · stop · work

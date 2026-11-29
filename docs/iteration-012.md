# Iteration 012

Date: 2026-11-29 (Asia/Shanghai)

Iteration 011 produced Q0=98.25 and D0=76.625 with 10/10 external judgments.
Four tasks passed Stage2, but Stage3 exposed two general defects. Scalar
resource recipes could append a file basename to `{output}`, producing an
invalid `file/file` path before download. The Chinese and English Solver
instruction assets also had a stale hash mapping, so the runtime correctly
refused to deliver an unbound guidance pair.

Commit `01f6140` normalizes the impossible scalar file-child form while
preserving directory subpaths, updates the checked-in guidance mapping to the
actual current assets, and adds tests binding the mapping hashes. The focused
resource tests and full deterministic suite pass (69 tests, one opt-in Docker
test skipped). A CrossDock URL returned HTTP 404 in Iteration 011; the pipeline
retains that source failure and does not substitute another dataset.

The new fixed-pool sample uses seed `20261203` from the unchanged 100-task pool:

`S017, S006, S023, S040, S035, S011, S070, S047, S012, S082`.

All ten have immutable Stage1 bindings. Selection precedes readiness checks;
all ten remain in the denominator. The run uses four Stage2 constructors, one
serial Q/D grading stream, and serial Stage3 execution for construction-ready
packages. Main remains unchanged until complete comparable Q/D/T evidence.


## Completed cohort (2026-11-29)

The frozen ten-task cohort completed real Stage2 construction and two external
Q/D judgments per task using the unchanged task-quality-rubric-v1: Q0 **99.50**,
D0 **66.1875**, both with 10/10 score coverage. Stage2 construction readiness
was 5/10 (S035, S011, S070, S047, S082). These five received real Stage3 calls;
all failed before Solver start. Full T0 remains null for all ten and must not
be inferred from query quality or partial mechanical observations. Main was not
promoted. Different random cohorts do not establish a causal score improvement.

Raw `formal-resource-cache/*/attempt-*/prepare.log` showed:

- S035 generated files below a scalar output path; its validator also contained
  invalid `===` syntax and omitted the file argument.
- S070 tried to read a dependency underneath its output file path.
- S047 passed `--source` to a preparation script that did not accept that flag;
  its input declarations also included Solver-produced weights.
- S082 failed importing scientific libraries because CuPy tried to create
  `/.cupy` on the read-only container filesystem.
- S011 selected `prompts/stage3/solver_guidance.mapping.json`, which still bound
  old prompt hashes. Updating only the implementation assets had missed the
  actual default CLI pair. The earlier asset-only unit test did not cover it.

The old outputs and scores are preserved. A separate, unscored Stage3 CLI
`--dry-run` at `iteration-012/interface-checks/guidance-after-fix` now prepares
S011 successfully and exports the correct two prompt hashes. This is interface
validation, not a new Solver trajectory or a replacement cohort result.

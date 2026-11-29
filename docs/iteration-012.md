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

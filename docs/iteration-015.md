# Iteration 015: resource readiness checklist in all construction prompts

This candidate follows the fixed 100-task pool and Q/D/T rubric. Seed
`20261206` selected `S077, S009, S097, S035, S084, S041, S070, S045, S050,
S095` before readiness filtering. Historical preflight was 2 ready, 5
downloadable and 3 partial. All ten selected tasks have frozen Stage1 source
bindings.

The candidate synchronizes the resource readiness gate into both normal and
fast Stage2 construction/review prompts. Before PASS, every required deferred
resource must have a declared origin, exact schema/path, executable command and
independent validator; Solver-produced outputs are not treated as pre-run
inputs; unavailable external sources remain explicit. This is a generic
pipeline change, not a task or case edit.

The candidate is commit `88bf308` on branch
`iteration-010-evidence-interfaces`. Four Stage2 workers started at
`2026-11-30 14:39:46 Asia/Shanghai`; serial Q/D and Stage3 follow automatically.
Main promotion remains disabled pending comparable complete evidence.


## Interim findings for the next candidate

S009, S035 and S097 terminated blocked while other frozen-cohort tasks are
still running. Their final diagnostics repeatedly identify stale scoring-smoke
or calibration evidence. S035's final review additionally points to a preserved
report digest mismatch. This is not a complete cohort result or a Stage3 trace.

The next candidate preserves all rejection checks and the fixed Q/D/T rubric,
but includes the changed implementation/config/protocol filenames in stale
smoke feedback, changed calibration input names, and the exact failed report
binding path. No report is automatically rehashed, accepted or rewritten.
A real subprocess smoke regression checks that editing the adapter after a
passing run remains rejected and names `metric_adapter.py` in the feedback.
The full 75-test suite passed with two opt-in Docker tests skipped.

The active iteration-015 workers use their original immutable code snapshot
`88bf308`; these diagnostic changes apply only to later runs.


## Completed cohort

The ten-task cohort completed real Stage2, serial external Q/D and the Stage3
handoff. Q0 was **98.50** and D0 was **60.8125**, both with 10/10 Q/D
coverage. Stage2 construction readiness was **0/10**, so no Solver trajectory
was produced and T0 remains unknown. The dominant failures were missing or
invalid formal preparation recipes, task-scope/evaluator mismatches, stale or
incomplete calibration/scoring-smoke evidence, and missing source-backed paper
comparison entries. These were retained as blocked evidence; no case was
edited and main was not promoted.

The separate full Stage1 downloader `full_stage1_depth4_20261130_r6` is still
running under another account. Its run directory is currently unreadable from
this workspace, so this pipeline does not count those bytes as available until
complete manifests can be inspected and hash-bound.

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

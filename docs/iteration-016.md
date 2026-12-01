# Iteration 016: frozen cohort after full Stage1 download handoff began

Seed `20261207` selected `S020, S014, S090, S019, S083, S043, S040, S039,
S011, S004` from the unchanged 100-task pool before readiness filtering.
Historical preflight was 4 ready, 2 downloadable and 4 partial. All ten have
source bindings from the currently visible Stage1 results; the separate
3000-task downloader is not used until its manifests are readable and verified.

The candidate is commit `4cabc29` on branch `iteration-010-evidence-interfaces`.
It uses four Stage2 constructors, serial external Q/D, and serial Stage3. Main
promotion remains disabled until complete comparable Q/D/T evidence exists.


## Stage3 diagnosis

S090 failed before Solver because its formal data preparation received HTTP
403 from the declared public source; the alternate source did not materialize a
verified dataset. S039 and S011 are different: their Solver runs exported
trajectories and scientific evaluator results, and their separate semantic
process reviews produced `process-review.json`. The HTTP 404 came from the
Stage3 `04_run_verify` validity Judge, not the T0 semantic process Judge.

The workflow passed the OpenAI-compatible API origin ending in `/v1` directly
to `validity_judge.request_text_verdict`, which POSTed to `/v1` instead of
`/v1/chat/completions`. The same endpoint worked in `semantic_scoring.py`,
which already normalized the path. The next candidate adds one shared-style
normalizer to the validity Judge and a regression test. This fix is generic and
preserves the current iteration-016 immutable evidence; it does not rewrite or
regrade the old runs.

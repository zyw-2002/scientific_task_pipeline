# Iteration 016: frozen cohort after full Stage1 download handoff began

Seed `20261207` selected `S020, S014, S090, S019, S083, S043, S040, S039,
S011, S004` from the unchanged 100-task pool before readiness filtering.
Historical preflight was 4 ready, 2 downloadable and 4 partial. All ten have
source bindings from the currently visible Stage1 results; the separate
3000-task downloader is not used until its manifests are readable and verified.

The candidate is commit `4cabc29` on branch `iteration-010-evidence-interfaces`.
It uses four Stage2 constructors, serial external Q/D, and serial Stage3. Main
promotion remains disabled until complete comparable Q/D/T evidence exists.

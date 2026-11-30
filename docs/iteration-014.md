# Iteration 014: early resource recipe contract gate

This iteration uses the same fixed 100-task pool and unchanged Q/D/T rubric.
The candidate contains only generic resource-interface validation; no case or
scientific source was edited.

## Frozen selection

Seed `20261205`, uniform sampling before readiness filtering:
`S002, S093, S053, S080, S003, S082, S051, S057, S073, S024`.
The historical preflight count was 2 ready, 2 downloadable and 6 partial.
Nine source bundles were hash-bound. S057 has no complete local Stage1 source
bundle and remains a null member of the ten-task denominator.

## Candidate change

The Stage2 resource contract now rejects scalar resources whose recipes use
`{output}/child` or pass `{output}` to directory-only flags such as
`--data-dir`. This catches a deterministic interface error during construction,
without downloading data or changing scientific acceptance. Formal preparation
failures now retain the immutable `prepare.log` path in their raised diagnostic.

## Launch

The frozen candidate is commit `8510924` on branch
`iteration-010-evidence-interfaces`. The supervisor started at
`2026-11-30 10:12:31 Asia/Shanghai`, with four Stage2 constructors, serial
external Q/D judgments, and serial Stage3 execution. Main promotion remains
 disabled until comparable complete Q/D/T evidence exists.

# Iteration 014: early resource recipe contract gate

This cohort used the unchanged 100-task pool and fixed Q/D/T rubric. Seed
`20261205` selected `S002, S093, S053, S080, S003, S082, S051, S057, S073,
S024` before readiness filtering. Nine source bundles were bound; S057 had no
complete Stage1 source and remained in the denominator as null.

## Results

External Q/D completed for 9/10 tasks: Q0 **98.4722**, D0 **63.5417**.
Stage2 produced **0/10 construction-ready packages**. Stage3 therefore had no
accepted package and T0 remains **unknown**, with no trajectory score assigned.
The batch was not promoted to main.

The Stage2 logs show recurring generic defects: invalid or missing runtime
preparation recipes, inconsistent scope/evaluator bindings, malformed scoring
smoke and calibration declarations, and worker failures. This is not a case
change: the pipeline correctly retained these tasks as blocked. The new
candidate makes the resource readiness checklist explicit to both construction
and review workers, while the scalar output ABI gate from the previous round
remains active. External 404s and changed repositories stay explicit resource
failures and cannot be repaired by substituting unrelated data.

The full ten-task evidence is under `runs/iterations/iteration-014`; raw
external responses, null S057 accounting, Stage2 reports and no-trajectory T0
summary are preserved.

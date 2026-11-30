# Iteration 013: explicit preparation ABI and actual prompt binding

This candidate addresses the real iteration-012 failures without editing task
cases or reducing scientific acceptance. It retains the fixed Q0/D0/T0 rubric,
source-fidelity rules, public leakage checks and full ten-task denominator.

## Changes

- Correct the same-directory public guidance hash binding actually selected by
  the default Stage3 CLI; test both project and implementation prompt pairs.
- Set writable temporary HOME and library caches in the existing disposable
  preparation container. Preserve the read-only root and data identity checks.
- Add `{output_dir}` and declared `{input:resource_id}` dependency placeholders
  to both resource implementations. Keep `{output}` as the exact resource path.
- Check inline Python preparation/validation syntax during construction without
  importing task code or downloading resources. Invalid syntax is a repairable
  construction error; deferred scientific data is still eligible for Stage3.
- Explain file/directory argv, validators, CLI checks on small private fixtures,
  and the distinction between input resources and Solver deliverables in both
  normal and fast constructor/reviewer prompts.
- Preserve a digest-bound preparation log reference on failure. Remove a
  speculative fallback that rewrote paths after arbitrary command failure;
  failed acquisition never silently changes its data source or repeats under
  guessed semantics. Add tests for explicit dependency binding and no such retry.

## Selection and evidence policy

Pool SHA256 remains
`ae391af3c2c9da24df4b09d6fecde339995e4e3465e2f663a84784cca03cd2ca`.
Seed **20261204**, uniform sampling of ten before readiness inspection:
**S094, S063, S002, S046, S011, S027, S099, S023, S013, S068**.
Historical preflight: 5 ready, 3 downloadable, 2 partial. This does not establish
new execution readiness. Nine Stage1 bundles were found and hash-bound. S046
currently lacks a complete local Stage1 bundle in the inspected historical
attempts and remains in the ten-task denominator; it is not replaced or rebuilt
from an answer/trajectory. Its missing source evidence is recorded separately.

Stage2 uses four concurrent constructors in the existing image. Q/D uses two
serial external judgments per collectable task and retains null rows for missing
packages. Stage3 runs accepted packages and exports real execution evidence;
unknown T0 stays null. The candidate code is archived as a batch-owned immutable
snapshot before launch. Main promotion requires complete comparable evidence.


## Validation before launch

The full unittest suite ran 75 checks: 73 passed, and two explicitly opt-in
Docker checks were skipped in the ordinary run. Both Docker checks passed when
run separately against `orginalbench:trajectory-qwen0251-v1`: actual disposable
public/private preparation and real CuPy import with writable temporary cache.
The actual Stage3 CLI also passed the unscored S011 preparation dry-run. No
scientific score or T0 was assigned from these infrastructure checks.


## Launch

At **2026-11-29 20:27:48 Asia/Shanghai** the supervisor started from frozen code
commit `0773b9f160052c3896da5628256974435d0eec2b` (initial PID 838468).
The first four Stage2 workers are S094, S063, S002 and S011; all reached
`construct_worker/start`. The code snapshot, source archive hash, selection hash,
runner hash and concurrency are saved in `iteration-013/recovery-plan.json`.
S046 remains a source-unavailable member of the frozen ten. No iteration-013
Q/D/T scores are available at launch. The supervisor will grade the cohort and
run Stage3 on accepted packages; it does not promote main automatically.


## Completed results

The frozen cohort completed real Stage2 and serial Stage3 attempts. External
Q/D scoring produced Q0 **95.7639** and D0 **60.5556** over 9 scoreable tasks;
S046 remained null because its complete Stage1 source bundle was unavailable.
The tenth-task denominator is preserved in the batch summaries. Stage2 readiness
was 2/10 (S002, S094); the other available tasks were blocked or failed at the
construction contract. Both ready packages entered real Stage3 preparation, but
neither started Solver, so T0 is **unknown** and no trajectory score is assigned.

The new preparation logs identify two distinct classes. S002's declared public
archive returned HTTP 404, and S094's repository download completed but no
longer contained the declared benchmark directories. These are external source
failures, not evidence to substitute another dataset. The remaining Stage2
failures include malformed resource contracts, missing resource recipes, and
worker failure diagnostics.

The next candidate adds a generic Stage2 gate for scalar resources: `{output}`
may only denote the declared file, never `{output}/child` or a directory-only
flag such as `--data-dir`. It also propagates the immutable preparation log path
into the formal-resource error. This does not alter any case or relax scientific
checks; it moves a deterministic interface error earlier and leaves genuine
external resource failures explicit.

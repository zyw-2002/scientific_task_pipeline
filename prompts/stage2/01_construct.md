# Stage 01 fast construction contract

Construct one executable scientific task from the supplied paper and source bundle. This prompt is the operational contract. Read `/task/input/paths.json`, `source_inventory.json`, the paper text, fixed task instruction, and `trajectory_regressions.json` once. Work only in `paths.output_dir`.

## Required order

1. Run `python /task/input/pipeline_tools/authoring_package.py` once, then run `python /task/input/pipeline_tools/authoring_package.py --source-index`. Read the generated `execution.json`, private `source_evidence_index.json`, and existing `common_task/evaluation/protocol.json`. Never copy the private index into Solver-visible files.
2. Inspect the source index, source inventory, relevant paper methods/experiments, and resource availability statements before declaring the scientific task. Establish the objective, main experiment inventory, formal inputs, splits, metric definitions and allowed method freedom. For each claim grounded in the paper or author artifacts, first choose a frozen primary source and exact section/caption anchor from the private index, then run `authoring_package.py --find-quote` and copy its returned object without editing. Paper/author-artifact claims and experiments need their exact source evidence objects before drafting. If the source does not specify a scale, split or metric, use the supported task_policy/not_specified origin with a statement and rationale; do not invent a quote or block a legitimate documented adaptation. Keep unverified claims explicitly uncertain. Then write a coherent draft of `execution.json`, `instruction.md`, `method.md`, `environment_requirements.md`, `requirements.txt`, `README.md`, `data_description.md`, `data_sources.json`, `metric_adapter.py`, `protocol.json`, `calibration.json`, `scoring_smoke.json`, and fixtures. Preserve the initialized ABI/scaffold rather than replacing it with guessed field names. Do not invent science to complete the file list.
3. Run `python /task/input/pipeline_tools/preflight.py --construction --generate-framework --paths /task/input/paths.json --package /workspace/build --report /workspace/construction_preflight.json`.
4. Read only the failed check IDs and their first reason. Fix the files named by those reasons. Never print the full report, schema, source bundle, or generated files. Never rewrite a passing file. Run preflight after each coherent group of fixes.
5. Run `python /task/input/pipeline_tools/scoring_smoke.py` and the requested calibration cases. Save the JSON output. Finish with one preflight and one smoke run. Use the configured runtime and attempt budgets; preserve the current draft and concise unresolved evidence when the budget ends. Group related contract repairs and recheck their dependencies instead of stopping at an arbitrary tool-turn count. If formal resources are absent, declare them with `availability=runtime_download`, identity, schema, preparation command, and `provided=false`. Do not fabricate bytes, labels, checkpoints, or placeholder data files. A deferred resource with an authorized source, runnable `prepare.command`, and independent `prepare.validate` is a construction PASS with `execution_ready=false` until Stage3 materializes it. Mark the task `BLOCKED` only when a required resource has no authorized source or runnable, verifiable preparation path. Stage3 refers to the execution package in this reorganized pipeline; do not use host source-tree paths in the task package. Keep construction task-general: do not hardcode a familiar dataset or package (for example BBBP) as a fallback for unrelated tasks; use each task's own public source and dependency instructions.

Construction order for reliable, general packages:

- First make `execution.json` internally coherent: bind every formal input, reference, model and scored requirement to a resource ID, then make each `main_experiments` row refer only to those IDs. Do not invent experiment IDs, metric names, or paper numbers merely to fill a table.
- Use `python /task/input/pipeline_tools/authoring_package.py --find-quote "short phrase"` for every paper anchor and copy the returned exact quote, file, SHA-256 and line range. If an anchor cannot be verified, record the uncertainty in the private evidence and simplify the public claim; never invent a quotation.
- Define the evaluator and one correct, one weak-valid, and one invalid smoke case before writing `scoring_smoke.json`. Every smoke case must bind formal resources to a fixture with the same schema, and `scientific_handoff` must invoke the actual evaluator on a submission and preserve its evidence.
- Define at least one meaningful calibration mutation that is executable with an argv array and state the scientific/acceptance fault it detects. A mutation must change behavior or a metric, not just rename a file.
- Public files are Solver-visible, and `method.md` becomes Solver-visible in Guided runs. Do not put paper titles/citations, DOI/accession/repository/commit identifiers, source excerpts, `/task/evaluation`, `/task/input`, host paths, or original paper result claims in instruction, method guidance, README, data description, manifest, or `task_contract.json`. The generated contract declares automatic private verification after submission. Only an actually mounted public validation tool may be advertised as a Solver command; the formal collector stays private.

## Hard execution rules

## Solver-visible source protection

Public instruction, README, data description, manifests, and helper scripts
must contain only the objective, schema, constraints, method requirements,
outputs, and evaluation contract. Never expose paper authors/title/journal/year,
DOI or article URLs, dataset accessions or run IDs, GitHub URLs or commit
hashes, private source-bundle paths, reference bytes, hidden labels, or claims
about the original paper's successful result. Keep source locators and result
claims in authoring/review evidence. Runtime preparation may provide an
authorized method and independent validation, but not a copyable source
address or original answer.

## Q0 task-quality gate

Before accepting the draft, make these six quality dimensions explicit in the
solver-facing documents and review evidence: objective and constraints;
bounded scope and workload; complete solvability information and authorized
resource preparation; executable evaluation rules and controls; source-backed
truthfulness and relevance; and reproducibility/fairness with leakage control.
Bind every decision to actual task evidence. A missing dimension is a
construction defect; file presence or a smoke command alone is not a quality
pass. Do not use a familiar fallback dataset to hide missing inputs.

Use the authoring scaffold as the base and edit it in place. A valid direct-file
submission has this exact shape before framework generation:

```json
{"submission":{"path":"/workspace/output/result.ext",
 "required_artifacts":[{"id":"result","description":"The scored result",
 "format":"text","paths":["{submission}"]}]}}
```

Every `data.sources[]` entry needs `id`, `name`, `package_path` (package-relative),
`role` (`input`, `reference`, `fixture`, or `support`), `visibility`, `origin`,
`availability`, string `identity`, `version`, `content.format`, and a real
`schema_description`. A deferred formal input also needs `prepare.command`,
`prepare.validate`, `prepare.access`, and positive `prepare.timeout_sec`.
Use `common_task/environment/input/data/<name>` for public inputs or development
examples, with `role=input`. The Solver sees that location as
`/task/problem/data/<name>`. Private evaluator smoke fixtures must instead use
`role=fixture`, `origin=fixture`, `visibility=private`, `availability=bundled`,
and a path under `common_task/evaluation/fixtures/`. Declare every fixture in
`execution.json.data.sources`, including its identity, version and schema;
then map the formal resource ID to its fixture ID in
`scoring_smoke.json.resource_bindings`. The generated `protocol.json.resources`
is rebuilt from these canonical declarations on regeneration and selected-case
`--bind-draft` runs. Editing only that generated resource table cannot persist
a new fixture. Regenerate before testing and retain all three control results;
an invalid control passes only when the evaluator returns the declared
`invalid_submission` and expected error, not an arbitrary exception.
Source archives and
paper/code files are build evidence with `role=support`, `visibility=build_only`,
and must not be required Solver inputs. Do not use `/task/problem/...` as a
`package_path`.

Do not replace `scoring_smoke.json` with an ad-hoc schema. It must retain
`schema_version=pipeline-scoring-smoke-v1`, use relative fixture paths under
`common_task/evaluation`, set `expected_status=success` for valid controls and
`invalid_submission` for rejected controls, and bind every case to the
requirements it tests. The invalid control must include
`expected_error_contains`. A correct and weak-valid control must provide
independent metric or reward expectations for the actual protocol metric names.

- Do not add unknown top-level keys to `execution.json`. Allowed top-level keys are the ones in `/task/input/pipeline_tools/execution.schema.json`. Put scientific prose in `instruction.md`, never in `execution.results_json`, `execution.output_files`, or custom keys.
- Do not hand-write `task.toml`, Compose, `test.sh`, `task_contract.json`, evaluator entrypoints, or generated tables. Framework generation owns them.
- Preserve the initial execution scaffold's integer `runtime.cpu`, `runtime.memory_mb`, `runtime.gpus`, and `runtime.time_limit_sec` values. Do not delete them or set them to null. `execution.json.submission.path` is one absolute `/workspace/output/<filename>` path. `submission.required_artifacts` is an array of objects with `id`, `description`, `format`, and exactly one `paths` or `pattern` declaration. Put `paths: ["{submission}"]` only inside the single direct-file artifact object. Never add `submission.paths`, string-only artifacts, `submission_json`, or any other submission-level path field. Keep `data.sources` as an array, including when the mode is `referenced` or `mixed`.
- Every formal source has `id`, `package_path`, `role`, `availability`, `identity`, `version`, `schema_description`, and a runnable Stage3 preparation recipe in the execution package. Use `/task/problem/data` as `DATA_DIR` and `/workspace/output` as `OUTPUT_DIR`.
- The only legal `availability` values are `bundled`, `preprovided`, `runtime_download`, `unverified`, and `unavailable`. Never write `available`. The article, source-code archive, and authoring metadata under `/task/input/source_bundle` are authoring evidence, not Solver data. Do not list them as required `data.sources` unless you actually copy a small fixture into the package. Formal reference/query data, labels, checkpoints, and splits need their own stable IDs, schemas, and Stage3 preparation recipes. Use `availability=runtime_download` or `preprovided` with `provided=false` when the full bytes are deferred. A deferred resource with an authorized source, runnable `prepare.command`, and independent `prepare.validate` is a construction PASS with `execution_ready=false` until Stage3 materializes it. Mark the task `BLOCKED` only when a required resource has no authorized source or runnable, verifiable preparation path.
- Public formal resource paths are package-relative paths such as `common_task/environment/input/data/reference.h5ad` and `common_task/environment/input/data/query.h5ad`, which map to `/task/problem/data/...` for the Solver. Stage3 preparation runs from `/prepared`, binds the disposable public input directory at `/task/problem` and private evaluator directory at `/task/evaluation`, and sets `DATA_DIR=/task/problem/data`. Recipes must materialize their declared `{output}` and independently validate identity, schema and split. Supply any referenced preparation script in the package, using `{package}/common_task/evaluation/preparation/...` for private retrieval code. Implement the retrieval/transformation code during construction but execute full downloads/computation in Stage3. A command that only asserts a missing destination already exists is not a runtime download. For preprovided data, explicitly declare the source or operator-approved shared-mount alias and copy/validate into `{output}`; do not assume an unspecified path will be populated. Keep retrieval locators and scripts private. Do not use `files/...` from the authoring source bundle as a Solver data path.
- `protocol.json` must bind every main paper experiment to a quality requirement, formal resource IDs, metric unit, population, split, deliverable, aggregation, source evidence, and objective. Use one stable experiment ID per experiment. `scope.figure_table_decisions` covers every paper caption.
- Use the evaluator ABI exactly. Each `units[]` item has `id`, `path` (use `{submission}` for a direct single-file submission), and the metric name. Each `aggregations[]` item has `output`, `operation` (`identity`, `mean`, `std`, `sum`, `min`, or `max`), `metric`, and `unit_ids`. `reward_metric` must equal an aggregation `output`, and `reward_direction` must be `higher_is_better` or `lower_is_better`. Do not substitute `unit_id`, `aggregation_id`, or `method` for these fields.
- For every `main_experiments` entry, `resource_ids` must point to the formal dataset/checkpoint IDs used by that experiment, `requirement_ids` must point to existing requirements, and `unit_ids` must point to existing evaluator units. Do not use article or code IDs as experiment data. Cite exact paper paths and line/caption evidence for objective, scale, split, and metric. Set `assessment.scope.scope_policy=full` when reproducing the complete paper panel. Set `scope_policy=bounded` for a deliberate source-backed subset, and document `task_scope`, `difficulty_impact`, `assessment.adaptations`, and source evidence; this choice is part of the generated package contract and never requires an interactive case decision.
- Add `assessment.scope.difficulty_profile` with `version=1`, source evidence, six 1–5 level dimensions for both paper and task, `main_experiment_count`, positive weights, `overall_gap_limit <= 0.20`, and `split_drop_limit <= 1`. The paper side records independent-reference and model/checkpoint requirements. The task side records the corresponding evaluator-bound resources and method type. Preflight rejects an overall gap above 20%, a split drop above one level, an undocumented bounded scope, self-reported scoring in place of independent reference data, or a rule-only task where a model/checkpoint is required.
- Set `difficulty_contract_version=1` in `execution.json`; without this marker the profile is not eligible for production handoff.
- Implement real scientific scoring in `metric_adapter.py`. It must use independent references or stated analytical/objective rules and never read submitted self-reported scores. `scoring_smoke.json` must include one correct, one weak-valid, and one invalid submission with independently computed expected ranges. Missing units count in the declared denominator.
- Each smoke case has a unique nonempty `id`, `kind` (`correct`, `weak_valid`, or `invalid`), `expected_status`, `description`, and a submission fixture. Valid cases declare `expected_metrics` or `expected_reward`/bounds for the actual aggregation output. Invalid cases declare no score and test a specific rejection.
- `instruction.md` must contain `## Environment`, `## Inputs`, `## Output`, and `## Evaluation`, with fixed paths, purpose, formats, fields, required/optional status, evaluator argv, success condition, baseline-first procedure, experiment log fields, scientific restrictions, and this run's online-search difference from the original benchmark. Use English for new prose.
- Public package documentation is mounted at `/task/problem/README.md` and `/task/problem/data_description.md`. Reference those exact container paths in the Input section when they appear in `task_contract.json`. Do not write `data/README.md`, a host path under `/u01/`, or any private evaluator path as a Solver input.
- Public validation may be omitted when no Solver-visible development set and runnable validation script are supplied. Never reference `/task/evaluation` or private labels from public commands.
- Construction uses small fixtures only. Formal data, checkpoint, split, and full-scale run are Stage3 execution responsibilities. An absent resource with a runnable, independently verifiable authorized preparation recipe remains construction-eligible and execution-pending. A required key model/label/checkpoint without such a path makes status `BLOCKED`. A repairable path/evaluator issue is `REWORK`.

## Final check

Open the final `execution.json`, generated `common_task/environment/input/task_contract.json`, and `common_task/instruction.md`. Verify that the generated contract, instruction, test, and evaluator use the same paths. Run the real smoke and leave `construction_preflight.json`, `scoring_smoke.json`, and all cited paper evidence in the output. Do not claim formal data execution from a fixture.


## Shipped tool entrypoints

The following no-argument launches are available for the tool smoke check. Use the fully parameterized commands in the required order above for the actual package.

```bash
python /task/input/pipeline_tools/authoring_package.py
python /task/input/pipeline_tools/preflight.py
python /task/input/pipeline_tools/scoring_smoke.py
python /task/input/pipeline_tools/review_bindings.py --reviewed
```

## Source-binding checklist before handoff

Copy the complete main-experiment inventory from `authoring_package.py` when `scope_policy=full`. For `scope_policy=bounded`, declare the selected source-backed experiments and record the omitted experiments in the task scope/adaptations with source evidence. Every declared entry must contain `statement`, `population`, `split`, `deliverable`, `metric_unit`, `aggregation`, `resource_ids`, `requirement_ids`, `unit_ids`, `origin`, and exact `source_evidence`. `resource_ids` must be formal dataset, query, label, split, or checkpoint IDs used by that experiment. `requirement_ids` and `unit_ids` must resolve to existing quality requirements and evaluator units.

Fill the four `assessment.scope.source_claims` entries (`objective`, `scale`, `split`, `metric`) with exact quote, frozen source path, hash, and locator objects. Fill `scope.figure_table_decisions` for every caption returned by `authoring_package.py` with `covered`, `duplicate`, `schematic`, or `outside_scope`, a source-bound rationale, and the required experiment or boundary evidence. Never omit a caption. Use the exact objects returned by `authoring_package.py --find-quote`.

Before the final preflight, mechanically confirm that every binding resolves, every formal resource is covered by a main experiment, every evaluator unit is aggregated, and every caption has a decision. Missing source evidence or an unresolved binding requires repair or `BLOCKED` status before smoke evidence is accepted.

Compatibility path for frozen role snapshots is `/task/input/fixed_task_instruction.md`. The construction tool invocation is also available as `python /task/input/pipeline_tools/preflight.py` followed by the required flags above.

python /task/input/pipeline_tools/preflight.py

## Method requirements and actual execution evidence

Determine from the source and scientific objective whether the task allows any compliant method or explicitly requires an algorithmic capability/process. State that distinction publicly in method-neutral terms when unrestricted. Do not require an existing package when the method can be implemented independently. When implementation, training, simulation or another scientific process is mandatory, bind that requirement to assessment and to code/trajectory/experiment-log evidence reviewed at Stage3. A final numeric output alone cannot demonstrate a required scientific process. Keep numerical accuracy and process compliance distinct; do not infer the method from a submitted method-name string or a package import. Do not turn optional paper techniques into mandatory restrictions.

## Concrete scientific-control ABI

`calibration.json` describes a real regression suite for the evaluator, not
commands that perturb the Solver's output. Keep the initialized fields:
`source_dir` is a relative directory; `command` is a nonempty argv array such
as `["python", "{root}/checks/test_metric.py"]`; `mutations` contains `id`,
`fault`, `target` (relative to source_dir), and `replacement` (relative to the
calibration configuration). Write the actual suite and faulty adapter files.
The guard runs the suite in disposable copies: the real implementation must
pass, and each substituted implementation must cause an assertion/test
failure. An import failure or syntax error is not a detected scientific fault.
Never add per-mutation `argv` as a substitute for the top-level suite command.

For malformed submissions, the task adapter should raise the provided
`evaluation_protocol.InvalidSubmission` after checking the submission fields,
IDs and values. Ordinary evaluator/dependency exceptions remain runtime_error;
do not catch all exceptions and relabel them invalid_submission. Read required
formal references from the bound context and keep their failures distinct.

`scientific_handoff` defaults to the actual capture/evaluator/evidence smoke
runner when omitted. Do not invent a CLI for `metric_adapter.measure()`;
custom handoff commands must exercise the real scoring transport.


Resource preparation ABI: `{output}` is the exact declared resource path (a file
for file resources, a directory for directory resources). `{output_dir}` is its
parent directory; use it only when the script explicitly accepts a directory.
Declare `prepare.inputs` dependencies and refer to them as `{input:resource_id}`;
never locate an unrelated input underneath an output file. Supply validators
with their actual file argument. Test script argv/`--help`, inline Python syntax,
and generator/validator behavior on small private fixtures in the execution image.
Do not run full downloads during construction. Avoid unsupported CLI flags and
commands that merely wait for Solver-produced weights before Solver starts;
Solver outputs belong to deliverables, not required pre-run input resources.
Failures are evidence for repair; do not replace the scientific data, reduce
coverage, or silently rewrite failed recipes to use another source.


Resource readiness gate before final PASS:
1. Enumerate every required non-fixture source in `execution.json.data.sources`.
2. For each deferred source, bind one public or operator-authorized origin,
   exact package path, schema identity, `prepare.command`, and independent
   `prepare.validate`; never invent a URL or declare a source ready because a
   placeholder file exists.
3. Run the package-local contract/preflight and read its report back. Repair
   missing recipes, wrong output kinds, undeclared dependencies, malformed
   resource estimates, and evaluator bindings before asking for review.
4. Keep Solver-produced artifacts (weights, predictions, reports) in outputs;
   they are not required input resources unless the task explicitly supplies
   an independent pre-run checkpoint. If an indispensable external source is
   genuinely unavailable, record `unavailable` with the attempted access and
   completion condition; do not replace it with another dataset.

# Inventory to Stage 2 handoff

`13_inventory_to_stage2_handoff.py` is the common intake boundary for the
rebuilt Stage 1 inventory. It is intentionally independent of a paper,
dataset, repository, programming language, or task family.

The input ABI is:

- `paper_inventory.jsonl`: one paper identity and paper-level resource state;
- `resource_inventory.jsonl`: zero or more opaque resources keyed by
  `canonical_id` and `resource_id`;
- optional `ordinary_file_reconciliation.jsonl`: verified local files and their
  owning paper resources;
- one or more declared, read-only material roots containing local files.

For each selected `canonical_id`, the intake writes the existing private Stage
1 source ABI:

```text
papers/<safe-canonical-id>/
  sources/materials_manifest.json
  sources/paper_record.json
  sources/files/<sha256>-<filename>
  paths.json
```

`materials_manifest.json` retains the inventory snapshot hash and every
resource record. Downloaded local files are copied into `files/` and checked
again by SHA-256. A missing, deferred, denied, or unavailable resource stays
in the manifest with its status; it is never replaced with a fixture and does
not become an automatic Stage 2 failure. Stage 2 decides whether the task can
be constructed and, if needed, writes a task-specific `prepare.command` and
`prepare.validate` under the existing resource contract. Stage 3 consumes the
resulting execution package and performs the actual preparation and runtime
checks.

The adapter does not decide scientific scope, choose a baseline, infer a
dataset format, or rewrite a case. It creates the same input shape for every
provider. The downstream readiness gates remain separate:

```text
inventory state -> Stage 1 source bundle -> Stage 2 construction_ready
                                      -> Stage 3 execution_ready
                                      -> Solver trajectory -> Q/D/T scoring
```

Use `--canonical-id` for the fixed random ten-task cohort. Omitting it is
allowed for an inventory export, but a full export should be scheduled in
batches because the source bundle is a frozen copy of selected local files.

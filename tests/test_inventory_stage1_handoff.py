import importlib.util
import json
from pathlib import Path


SCRIPT = Path(__file__).parents[1] / "src/pipeline/_implementation/stage1-datacard&downlond/code/13_inventory_to_stage2_handoff.py"
SPEC = importlib.util.spec_from_file_location("inventory_handoff", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


def write_jsonl(path, rows):
    path.write_text("".join(json.dumps(row) + "\n" for row in rows))


def test_inventory_emits_common_source_bundle(tmp_path):
    papers = tmp_path / "papers.jsonl"
    resources = tmp_path / "resources.jsonl"
    ordinary = tmp_path / "ordinary.jsonl"
    root = tmp_path / "materials"
    (root / "paper-a" / "data").mkdir(parents=True)
    payload = root / "paper-a" / "data" / "values.csv"
    payload.write_text("id,value\na,1\n")
    write_jsonl(papers, [{"canonical_id": "paper-a", "title": "General task",
                          "paper_state": "has_unfinished_resources",
                          "resource_status_counts": {"downloaded_or_local": 1}}])
    write_jsonl(resources, [{"resource_id": "data-a", "canonical_id": "paper-a",
                             "kind": "data", "base_status": "downloaded_or_local"},
                            {"resource_id": "data-b", "canonical_id": "paper-a",
                             "kind": "data", "base_status": "deferred_specialized"}])
    write_jsonl(ordinary, [])

    out = tmp_path / "handoff"
    result = MODULE.prepare_inventory(papers=papers, resources=resources, ordinary=ordinary,
                                      material_roots=[root], output=out)
    assert result["status"] == "prepared"
    bundle = out / "papers" / "paper-a" / "sources"
    manifest = json.loads((bundle / "materials_manifest.json").read_text())
    assert manifest["canonical_id"] == "paper-a"
    assert manifest["summary"]["available_files"] == 1
    assert manifest["inventory"]["resource_index"]["resource_count"] == 2
    copied = list((bundle / "files").glob("*")
                  )
    assert len(copied) == 1
    assert copied[0].read_text() == "id,value\na,1\n"


def test_inventory_selection_is_explicit_and_duplicate_free(tmp_path):
    papers = tmp_path / "papers.jsonl"
    resources = tmp_path / "resources.jsonl"
    write_jsonl(papers, [{"canonical_id": "paper-a", "title": "A"}])
    write_jsonl(resources, [])
    try:
        MODULE.prepare_inventory(papers=papers, resources=resources,
                                 canonical_ids=["paper-a", "paper-a"], output=tmp_path / "out")
    except ValueError as error:
        assert "duplicate" in str(error)
    else:
        raise AssertionError("duplicate selection must be rejected")

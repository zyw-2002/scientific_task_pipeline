#!/usr/bin/env python3
"""Convert the rebuilt resource inventory into the common Stage 2 source ABI.

This is deliberately a resource adapter, not a task adapter.  It consumes the
stable inventory fields (canonical/resource IDs, status, and verified local
files) and emits the same private Stage 1 source bundle used by the existing
handoff.  No paper-, dataset-, or package-specific rules live here.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from typing import Any

HERE = Path(__file__).resolve().parent
STAGE2_CODE = HERE.parents[1] / "stage2-TasksConstruction&Verify" / "code"
sys.path.insert(0, str(STAGE2_CODE))
from source_intake import prepare_sources  # noqa: E402
from worker_runtime import file_sha256, snapshot  # noqa: E402


def _read_jsonl(path: Path) -> tuple[list[dict[str, Any]], str]:
    digest = hashlib.sha256()
    rows: list[dict[str, Any]] = []
    with path.open("rb") as stream:
        for number, raw in enumerate(stream, 1):
            digest.update(raw)
            if not raw.strip():
                continue
            value = json.loads(raw)
            if not isinstance(value, dict):
                raise ValueError(f"{path}:{number}: expected JSON object")
            rows.append(value)
    return rows, digest.hexdigest()


def _safe(value: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("canonical_id must be a nonempty string")
    return re.sub(r"[^A-Za-z0-9_.-]", "-", value).strip(".-")[:100] or "paper"


def _sha256(path: Path) -> tuple[str, int]:
    h = hashlib.sha256()
    size = 0
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
            size += len(chunk)
    return h.hexdigest(), size


def _under(path: Path, roots: tuple[Path, ...]) -> bool:
    return any(path.is_relative_to(root) for root in roots)


def _discover_files(canonical_id: str, roots: tuple[Path, ...]) -> list[Path]:
    """Find material files under a canonical resource directory.

    The inventory deliberately does not prescribe a storage layout.  We only
    accept a directory whose basename is the canonical ID, and never search
    arbitrary host paths.  Ordinary-file reconciliation paths are handled
    separately by ``_ordinary_paths``.
    """
    names = {canonical_id, _safe(canonical_id)}
    candidates: list[Path] = []
    for root in roots:
        for name in names:
            directory = root / name
            if directory.is_dir() and not directory.is_symlink():
                candidates.extend(p for p in directory.rglob("*")
                                  if p.is_file() and not p.is_symlink())
    return candidates


def _ordinary_paths(rows: list[dict[str, Any]], canonical_id: str) -> list[Path]:
    result: list[Path] = []
    for row in rows:
        members = row.get("paper_resources") or []
        if any(isinstance(item, dict) and item.get("canonical_id") == canonical_id for item in members):
            path = row.get("path")
            if isinstance(path, str) and path:
                result.append(Path(path))
    return result


def _resource_rows(rows: list[dict[str, Any]], canonical_id: str) -> list[dict[str, Any]]:
    return [row for row in rows if row.get("canonical_id") == canonical_id]


def _records_row(paper: dict[str, Any], artifacts: list[Path], resources: list[dict[str, Any]]) -> dict[str, Any]:
    # This is the common source_intake input ABI.  The adapter does not infer
    # scientific content; it only records title/identity and local evidence.
    return {
        "canonical_id": paper["canonical_id"],
        "title": paper.get("title", ""),
        "paper_content": {"local_artifacts": [
            {"path": str(path), "kind": "material", "valid_file": True}
            for path in artifacts
        ]},
        "resources": {"code_urls": [], "data_urls": [], "supplementary_urls": []},
        # Stage 2 receives the same opaque resource records regardless of
        # provider.  It may use these records to declare a deferred recipe;
        # it must not infer scientific claims from the status alone.
        "resource_inventory": resources,
        "resource_status": {"inventory": paper.get("paper_state", "unknown")},
    }


def prepare_inventory(*, papers: Path, resources: Path, output: Path,
                      ordinary: Path | None = None, material_roots: list[Path] | None = None,
                      canonical_ids: list[str] | None = None) -> dict[str, Any]:
    if output.exists():
        raise ValueError(f"refusing to overwrite output: {output}")
    paper_rows, paper_hash = _read_jsonl(papers)
    resource_rows, resource_hash = _read_jsonl(resources)
    ordinary_rows, ordinary_hash = _read_jsonl(ordinary) if ordinary else ([], None)
    by_id = {row.get("canonical_id"): row for row in paper_rows}
    if len(by_id) != len(paper_rows) or any(not isinstance(key, str) for key in by_id):
        raise ValueError("paper inventory must have unique nonempty canonical_id values")
    selected = canonical_ids or list(by_id)
    if not selected or any(key not in by_id for key in selected):
        raise ValueError("selection is empty or canonical_id is absent from paper inventory")
    if len(set(selected)) != len(selected):
        raise ValueError("duplicate canonical_id selection")
    scan_roots = tuple(Path(root).resolve() for root in (material_roots or []))
    for root in scan_roots:
        if not root.is_dir() or root.is_symlink():
            raise ValueError(f"material root must be a real directory: {root}")

    # Reconciled ordinary files are explicit inventory evidence.  Admit their
    # real parent directories as additional roots, after rejecting missing or
    # symlinked paths; no arbitrary host path is searched.
    ordinary_roots = []
    for row in ordinary_rows:
        path = row.get("path")
        if not isinstance(path, str) or not path:
            continue
        candidate = Path(path).resolve()
        if candidate.is_file() and not Path(path).is_symlink():
            ordinary_roots.append(candidate.parent)
    roots = tuple(dict.fromkeys([*scan_roots, *ordinary_roots]))
    output.mkdir(parents=True)
    work = output / ".inventory-input"
    work.mkdir()
    records_path = work / "paper_records.jsonl"
    download_path = work / "ordinary_downloads.jsonl"
    items: list[dict[str, Any]] = []
    record_rows: list[dict[str, Any]] = []
    download_rows: list[dict[str, Any]] = []
    for canonical_id in selected:
        paper = by_id[canonical_id]
        discovered = _discover_files(canonical_id, scan_roots)
        ordinary_paths = _ordinary_paths(ordinary_rows, canonical_id)
        artifacts = []
        for path in [*discovered, *ordinary_paths]:
            path = path.resolve()
            if path.is_file() and not path.is_symlink() and path not in artifacts:
                if roots and not _under(path, roots) and path not in {p.resolve() for p in ordinary_paths}:
                    raise ValueError(f"material path is outside declared roots: {path}")
                artifacts.append(path)
        source_resources = _resource_rows(resource_rows, canonical_id)
        record_rows.append(_records_row(paper, artifacts, source_resources))
        for path in ordinary_paths:
            if path.is_file() and not path.is_symlink():
                if path.resolve() in artifacts:
                    continue
                sha256, size = _sha256(path)
                download_rows.append({"canonical_id": canonical_id, "kind": "material",
                                      "local_path": str(path), "status": "reused_verified",
                                      "sha256": sha256, "bytes": size})
        items.append({"canonical_id": canonical_id, "title": paper.get("title", ""),
                      "paper_state": paper.get("paper_state"),
                      "resource_count": len(source_resources),
                      "resource_status_counts": paper.get("resource_status_counts", {}),
                      "discovered_file_count": len(artifacts),
                      "source_resources": source_resources})
    records_path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in record_rows))
    download_path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in download_rows))
    manifest = {"schema_version": "pipeline-stage1-handoff-v1", "status": "preparing",
                "records": {"path": str(records_path.resolve()), "sha256": file_sha256(records_path)},
                "downloads": {"path": str(download_path.resolve()), "sha256": file_sha256(download_path)},
                "inventory": {"papers": str(papers.resolve()), "papers_sha256": paper_hash,
                              "resources": str(resources.resolve()), "resources_sha256": resource_hash,
                              "ordinary": str(ordinary.resolve()) if ordinary else None,
                              "ordinary_sha256": ordinary_hash},
                "material_roots": [str(root) for root in roots],
                "public_data_policy": "Inventory resources are private Builder input; Stage2 decides public/guided/private delivery.",
                "items": []}
    (output / "inventory_handoff_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    try:
        for item in items:
            directory = output / "papers" / _safe(item["canonical_id"])
            sources = directory / "sources"
            prepared = prepare_sources(records_path, item["canonical_id"], sources, download_path,
                                       material_roots=roots)
            prepared["inventory"] = {"paper": item, "resource_index": {
                "path": str(resources.resolve()), "sha256": resource_hash,
                "resource_count": item["resource_count"]}}
            by_kind = {}
            for resource in item["source_resources"]:
                kind = resource.get("kind", "material")
                by_kind.setdefault(kind, []).append(resource)
            for entry in prepared.get("resources", []):
                entry["inventory_resources"] = by_kind.get(entry.get("kind"), [])
            manifest_path = sources / "materials_manifest.json"
            # source_intake seals its manifest read-only; add the inventory
            # provenance before sealing it again.
            manifest_path.chmod(0o644)
            manifest_path.write_text(json.dumps(prepared, ensure_ascii=False, indent=2) + "\n")
            manifest_path.chmod(0o444)
            paths = directory / "paths.json"
            worker_config = directory / "worker_config.json"
            destination = output / "stage2" / _safe(item["canonical_id"])
            paths.parent.mkdir(parents=True, exist_ok=True)
            paths.write_text(json.dumps({"source_bundle": str(sources), "output_dir": str(destination)}, indent=2) + "\n")
            worker_config.write_text("{}\n")
            pending = [r for r in item["source_resources"]
                       if r.get("base_status") not in {"downloaded_or_local", "file_reconciled"}]
            manifest["items"].append({"canonical_id": item["canonical_id"], "sources": str(sources),
                                      "paths_file": str(paths), "worker_config": str(worker_config),
                                      "input_files": snapshot(directory),
                                      "inventory_state": item["paper_state"],
                                      "resource_count": item["resource_count"],
                                      "discovered_file_count": item["discovered_file_count"],
                                      "material_summary": prepared["summary"],
                                      "pending_resources": [{"resource_id": r.get("resource_id"),
                                                              "status": r.get("base_status"),
                                                              "kind": r.get("kind")}
                                                             for r in pending],
                                      "multimodal": {"status": "not_requested"},
                                      "stage2_eligible": True, "run_ready": False,
                                      "stage2_command": [sys.executable,
                                          str(STAGE2_CODE / "pipeline.py"), "run", "--paths", str(paths),
                                          "--task-id", _safe(item["canonical_id"]), "--worker-config",
                                          str(worker_config), "--construction-only"]})
            (output / "inventory_handoff_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
        queue = output / "stage2_queue.jsonl"
        queue.write_text("".join(json.dumps(item, ensure_ascii=False) + "\n" for item in manifest["items"]))
        manifest["queue"] = {"path": str(queue), "sha256": file_sha256(queue)}
    finally:
        # Keep source indexes for reproducibility; they are not Solver input.
        pass
    manifest.update(status="prepared", paper_count=len(items))
    (output / "inventory_handoff_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--papers", type=Path, required=True)
    parser.add_argument("--resources", type=Path, required=True)
    parser.add_argument("--ordinary", type=Path)
    parser.add_argument("--material-root", type=Path, action="append", default=[])
    parser.add_argument("--canonical-id", action="append")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        value = prepare_inventory(papers=args.papers, resources=args.resources, ordinary=args.ordinary,
                                  material_roots=args.material_root, canonical_ids=args.canonical_id,
                                  output=args.output)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.error(str(error))
    print(json.dumps({"status": value["status"], "paper_count": value["paper_count"],
                      "manifest": str((args.output / "inventory_handoff_manifest.json").resolve())}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

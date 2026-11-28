"""Evidence registration and search functions."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Any

from case_manager import DEFAULT_CASES_FILE, search_case
from hash_utils import calculate_sha256
from storage import DATA_DIR, load_json, save_json

DEFAULT_EVIDENCE_FILE = DATA_DIR / "evidence.json"


def register_evidence(
    evidence_id: str,
    case_id: str,
    file_path: str | Path,
    evidence_file: str | Path = DEFAULT_EVIDENCE_FILE,
    cases_file: str | Path = DEFAULT_CASES_FILE,
) -> dict[str, Any]:
    """Register an evidence file, recording its size and SHA-256 hash."""
    evidence_id = evidence_id.strip()
    case_id = case_id.strip()
    if not evidence_id:
        raise ValueError("Evidence ID cannot be empty.")
    if search_case(case_id, cases_file=cases_file) is None:
        raise ValueError(f"Case ID '{case_id}' does not exist. Register the case first.")

    items: list[dict[str, Any]] = load_json(evidence_file, [])
    if any(item.get("evidence_id") == evidence_id for item in items):
        raise ValueError(f"Duplicate Evidence ID: '{evidence_id}' already exists.")

    path = Path(file_path)
    sha256_digest = calculate_sha256(path)
    file_size = path.stat().st_size

    record = {
        "evidence_id": evidence_id,
        "case_id": case_id,
        "original_filename": path.name,
        "file_path": str(path),
        "file_size": file_size,
        "sha256_hash": sha256_digest,
        "registered_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    items.append(record)
    save_json(evidence_file, items)
    return record


def search_evidence(
    evidence_id: str,
    evidence_file: str | Path = DEFAULT_EVIDENCE_FILE,
) -> dict[str, Any] | None:
    """Return the evidence dict matching evidence_id, or None if not found."""
    items: list[dict[str, Any]] = load_json(evidence_file, [])
    for item in items:
        if item.get("evidence_id") == evidence_id.strip():
            return item
    return None


def get_all_evidence(evidence_file: str | Path = DEFAULT_EVIDENCE_FILE) -> list[dict[str, Any]]:
    """Return all registered evidence items."""
    return load_json(evidence_file, [])


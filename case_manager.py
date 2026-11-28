"""Case registration and search functions."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Any

from storage import DATA_DIR, load_json, save_json

DEFAULT_CASES_FILE = DATA_DIR / "cases.json"


def register_case(
    case_id: str,
    submitted_by: str,
    description: str,
    received_at: str | None = None,
    cases_file: str | Path = DEFAULT_CASES_FILE,
) -> dict[str, Any]:
    """Register a new case with a unique Case ID."""
    case_id = case_id.strip()
    if not case_id:
        raise ValueError("Case ID cannot be empty.")

    cases: list[dict[str, Any]] = load_json(cases_file, [])
    if any(c.get("case_id") == case_id for c in cases):
        raise ValueError(f"Duplicate Case ID: '{case_id}' already exists.")

    record = {
        "case_id": case_id,
        "received_at": received_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "submitted_by": submitted_by.strip(),
        "description": description.strip(),
    }
    cases.append(record)
    save_json(cases_file, cases)
    return record


def search_case(case_id: str, cases_file: str | Path = DEFAULT_CASES_FILE) -> dict[str, Any] | None:
    """Return the case dict matching case_id, or None if not found."""
    cases: list[dict[str, Any]] = load_json(cases_file, [])
    for case in cases:
        if case.get("case_id") == case_id.strip():
            return case
    return None


def get_all_cases(cases_file: str | Path = DEFAULT_CASES_FILE) -> list[dict[str, Any]]:
    """Return all registered cases."""
    return load_json(cases_file, [])


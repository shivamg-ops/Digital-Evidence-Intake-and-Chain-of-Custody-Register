"""Append-only chain-of-custody transfer management."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Any

from evidence_manager import DEFAULT_EVIDENCE_FILE, search_evidence
from storage import DATA_DIR, load_json, save_json

DEFAULT_CUSTODY_FILE = DATA_DIR / "custody.json"


def record_custody_transfer(
    evidence_id: str,
    giver: str,
    receiver: str,
    purpose: str,
    timestamp: str | None = None,
    custody_file: str | Path = DEFAULT_CUSTODY_FILE,
    evidence_file: str | Path = DEFAULT_EVIDENCE_FILE,
) -> dict[str, Any]:
    """Append a new custody transfer event. Earlier events are never overwritten."""
    evidence_id = evidence_id.strip()
    if search_evidence(evidence_id, evidence_file=evidence_file) is None:
        raise ValueError(f"Invalid Evidence ID: '{evidence_id}' not found.")

    events: list[dict[str, Any]] = load_json(custody_file, [])
    event = {
        "event_number": len(events) + 1,
        "evidence_id": evidence_id,
        "giver": giver.strip(),
        "receiver": receiver.strip(),
        "purpose": purpose.strip(),
        "timestamp": timestamp or datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    events.append(event)
    save_json(custody_file, events)
    return event


def get_custody_history(
    evidence_id: str,
    custody_file: str | Path = DEFAULT_CUSTODY_FILE,
) -> list[dict[str, Any]]:
    """Return all custody events for a given evidence_id in chronological order."""
    events: list[dict[str, Any]] = load_json(custody_file, [])
    return [ev for ev in events if ev.get("evidence_id") == evidence_id.strip()]


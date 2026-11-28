"""JSON storage utilities for cases, evidence, and custody records."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

DATA_DIR = Path(__file__).resolve().parent / "data"


def load_json(file_path: str | Path, default: Any) -> Any:
    """Load JSON data from file_path, returning default if the file does not exist."""
    path = Path(file_path)
    if not path.exists():
        return default
    try:
        with path.open("r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Malformed JSON in {path}: {exc}") from exc
    except PermissionError as exc:
        raise PermissionError(f"Permission denied reading {path}") from exc


def save_json(file_path: str | Path, data: Any) -> None:
    """Save JSON data to file_path, creating parent directories if needed."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with path.open("w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
            f.write("\n")
    except PermissionError as exc:
        raise PermissionError(f"Permission denied writing {path}") from exc


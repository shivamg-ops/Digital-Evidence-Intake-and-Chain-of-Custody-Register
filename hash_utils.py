"""SHA-256 hashing utilities using Python's standard library hashlib."""

from __future__ import annotations

import hashlib
from pathlib import Path


def calculate_sha256(file_path: str | Path) -> str:
    """Calculate the SHA-256 hex digest of a file in 4096-byte chunks."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    if not path.is_file():
        raise IsADirectoryError(f"Expected a file, got directory: {path}")

    sha256_hash = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256_hash.update(chunk)
    return sha256_hash.hexdigest()


def verify_sha256(file_path: str | Path, expected_hash: str) -> tuple[bool, str]:
    """Compare a file's current SHA-256 digest with expected_hash."""
    current_hash = calculate_sha256(file_path)
    return current_hash.lower() == expected_hash.strip().lower(), current_hash


"""Hashing helpers for provenance.

Checksums are used throughout GUCM-H manifests to bind outputs to specific inputs and
to detect cache mismatches.
"""

from __future__ import annotations

import hashlib
import pathlib


def sha256_bytes(data: bytes) -> str:
    """Return SHA-256 hex digest for a bytes payload."""

    h = hashlib.sha256()
    h.update(data)
    return h.hexdigest()


def sha256_file(path: str | pathlib.Path, chunk_size: int = 1024 * 1024) -> str:
    """Return SHA-256 hex digest for a file on disk."""

    p = pathlib.Path(path)
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(chunk_size), b""):
            h.update(chunk)
    return h.hexdigest()

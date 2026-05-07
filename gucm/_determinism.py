"""Determinism helpers.

The GUCM-H is a stochastic simulation engine; reproducibility depends on deriving all
randomness from explicit seeds tied to run coordinates (run_id, peril, stage, year).
"""

from __future__ import annotations

import hashlib


def derive_seed(base_seed: int, run_id: str, peril_key: str, stage: str, year: int | None = None) -> int:
    """
    Deterministically derive a 32-bit seed from run coordinates.

    The returned seed is suitable for initializing NumPy's ``default_rng``.
    """
    payload = f"{base_seed}|{run_id}|{peril_key}|{stage}|{'' if year is None else year}".encode()
    digest = hashlib.sha256(payload).digest()
    return int.from_bytes(digest[:4], byteorder="little", signed=False)

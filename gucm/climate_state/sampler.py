"""Climate-state sampling utilities.

In Phase 0/1 we provide an offline synthetic sampler used for tests and dry-runs.
Later phases will add historical (ERA5 joint distribution) and scenario-conditioned
sampling with explicit, versioned semantics.
"""

from __future__ import annotations

import json

import numpy as np

from gucm._config import RNG_SEED
from gucm._determinism import derive_seed
from gucm._hash import sha256_bytes
from gucm.climate_state.state import CLIMATE_STATE_SCHEMA_VERSION, ClimateState


def climate_state_stream_id(mode: str, run_id: str, n_years: int) -> str:
    """Return a short identifier for a sampled ClimateState stream.

    The stream id is recorded in manifests and catalog outputs so integrated multi-peril
    catalogs can assert they consumed the same per-year climate-state draws.
    """

    payload = json.dumps(
        {"schema_version": CLIMATE_STATE_SCHEMA_VERSION, "mode": mode, "run_id": run_id, "n_years": n_years},
        sort_keys=True,
    ).encode("utf-8")
    return sha256_bytes(payload)[:16]


def sample_synthetic(mode: str, run_id: str, n_years: int) -> list[ClimateState]:
    """Sample a deterministic synthetic ClimateState stream for offline tests.

    This function is *not* scientifically meaningful; it is an engineering tool that
    exercises the ClimateState plumbing without requiring downloads.
    """

    stream: list[ClimateState] = []
    for y in range(n_years):
        seed = derive_seed(RNG_SEED, run_id, "climate_state", "sample", y)
        rng = np.random.default_rng(seed)
        fields = {"ENSO34": float(rng.normal(0.0, 1.0))}
        stream.append(
            ClimateState(
                year_index=y,
                source="synthetic",
                fields=fields,
                feature_cache_checksums={},
            )
        )
    return stream


def to_manifest_year_entries(states: list[ClimateState], fields_used: list[str]) -> list[dict]:
    """Convert ClimateState objects into a per-year manifest payload."""

    entries: list[dict] = []
    for s in states:
        entries.append(
            {
                "year": int(s.year_index),
                "fields_used": {k: float(s.fields[k]) for k in fields_used if k in s.fields},
            }
        )
    return entries

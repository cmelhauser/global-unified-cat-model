"""Sparse catalog serialization contract (NPZ).

The implementation plan defines a canonical on-disk representation for event catalogs
(``event_peaks.npz``). This module provides a minimal writer/reader to support
offline contract tests and early pipeline scaffolding.

Important:
- This format is designed to be *append-friendly* via CSR-style pointers (`event_ptr`).
- Any incompatible change must bump the schema version.
"""

from __future__ import annotations

import pathlib
from dataclasses import dataclass

import numpy as np

SPARSE_NPZ_SCHEMA_VERSION = "1.0"


@dataclass(frozen=True)
class SparseCatalog:
    """A sparse event catalog in CSR-like form.

    ``event_ptr`` partitions the flattened ``rows/cols/vals`` arrays into per-event
    slices, enabling random access without scanning.
    """

    peril_key: str
    peril_id: int
    intensity_metric: str
    grid_key: str
    climate_state_stream_id: str | None
    event_id: np.ndarray  # int32[nevents]
    year: np.ndarray  # int32[nevents]
    event_ptr: np.ndarray  # int64[nevents+1]
    rows: np.ndarray  # int16[nnz]
    cols: np.ndarray  # int16[nnz]
    vals: np.ndarray  # float32[nnz]


def write_event_peaks_npz(path: str | pathlib.Path, cat: SparseCatalog) -> None:
    """Write ``event_peaks.npz`` for a catalog using deterministic field names."""

    p = pathlib.Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)

    np.savez_compressed(
        p,
        schema_version=np.array(SPARSE_NPZ_SCHEMA_VERSION),
        peril_key=np.array(cat.peril_key),
        peril_id=np.array(cat.peril_id, dtype=np.int32),
        intensity_metric=np.array(cat.intensity_metric),
        grid_key=np.array(cat.grid_key),
        climate_state_stream_id=np.array("" if cat.climate_state_stream_id is None else cat.climate_state_stream_id),
        event_id=cat.event_id.astype(np.int32, copy=False),
        year=cat.year.astype(np.int32, copy=False),
        event_ptr=cat.event_ptr.astype(np.int64, copy=False),
        rows=cat.rows.astype(np.int16, copy=False),
        cols=cat.cols.astype(np.int16, copy=False),
        vals=cat.vals.astype(np.float32, copy=False),
    )


def read_event_peaks_npz(path: str | pathlib.Path) -> dict[str, np.ndarray]:
    """Read an ``event_peaks.npz`` file into a dict of arrays (no pickle)."""

    with np.load(path, allow_pickle=False) as z:
        return {k: z[k] for k in z.files}

"""Core sparse event schema used across GUCM-H perils.

The GUCM-H stores events as sparse triples ``(rows, cols, vals)`` rather than dense
``(n_events, n_rows, n_cols)`` cubes. This is a non-negotiable engineering contract
that keeps global stochastic catalogs memory-safe.

This module defines the minimal in-memory event representation and validation.
On-disk catalog serialization is defined separately (see :mod:`gucm._sparse_npz`).
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from gucm._config import GRID_GLOBAL_0P05_V1, GridSpec

SPARSE_EVENT_SCHEMA_VERSION = "1.0"


@dataclass(frozen=True)
class SparseEvent:
    """A single hazard event represented sparsely on a regular grid."""

    peril_id: int
    event_id: int
    year: int
    rows: np.ndarray
    cols: np.ndarray
    vals: np.ndarray
    intensity_metric: str


def validate_sparse_event(event: SparseEvent, grid: GridSpec = GRID_GLOBAL_0P05_V1) -> None:
    """Validate a :class:`SparseEvent` against dtype and bounds contracts.

    This is intentionally strict: violations should fail fast at stage boundaries.
    """

    if event.rows.shape != event.cols.shape or event.rows.shape != event.vals.shape:
        raise ValueError("rows/cols/vals must have identical shapes")

    if event.rows.ndim != 1:
        raise ValueError("rows/cols/vals must be 1D arrays")

    if event.vals.dtype != np.float32:
        raise TypeError("vals must be float32")

    if event.rows.dtype not in (np.int16, np.int32):
        raise TypeError("rows must be int16 or int32")
    if event.cols.dtype not in (np.int16, np.int32):
        raise TypeError("cols must be int16 or int32")

    if np.isnan(event.vals).any() or np.isinf(event.vals).any():
        raise ValueError("vals must not contain NaN/inf")

    if (event.rows < 0).any() or (event.rows >= grid.nrows).any():
        raise ValueError("row indices out of bounds")
    if (event.cols < 0).any() or (event.cols >= grid.ncols).any():
        raise ValueError("col indices out of bounds")

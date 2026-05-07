"""Climate-state interface used to synchronize multi-peril stochastic simulation.

The GUCM-H "unified" architecture requires that every simulated year draw a single
`ClimateState` from the shared NWP/reanalysis backbone, and that every peril consume
that same draw during stochastic catalog generation.

This module defines the minimal, versioned in-memory representation.
"""

from __future__ import annotations

from dataclasses import dataclass

CLIMATE_STATE_SCHEMA_VERSION = "1.0"


@dataclass(frozen=True)
class ClimateState:
    """A per-year (optionally per-season) climate state used for conditioning.

    Attributes:
        year_index: Simulated year index (0..N-1) within a catalog run.
        source: Provenance label (e.g. ``"ERA5"``, ``"scenario_perturbed"``, ``"synthetic"``).
        fields: Scalar conditioning fields (indices and derived summaries).
        feature_cache_checksums: Checksums tying fields to a specific feature-cache snapshot.
    """

    year_index: int
    source: str  # "ERA5" | "scenario_perturbed" | "synthetic"
    fields: dict[str, float]
    feature_cache_checksums: dict[str, str]

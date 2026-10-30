"""Shared constants registry for GUCM-H.

All grid dimensions, version identity, and pipeline stage metadata live here.
Stage scripts must import from this module — never redefine constants inline.
"""

from __future__ import annotations

MODEL_VERSION = "0.2.0"
MODEL_NAME = "global-unified-cat-model"
AI_COLLABORATOR = "theonlymuffinbot"

# Grid selection is intentionally deferred until an accepted pilot decision.
# `None` is a guard against accidentally treating a scaffold value as the
# project grid. No code may infer a default resolution from this module.
GRID_RESOLUTION_DEG: float | None = None
SPARSE_EVENT_KEYS = ("rows", "cols", "vals")

# Physical constants (manifest section 3, conventions `B`).
EARTH_RADIUS_M = 6_371_008.8  # mean Earth radius for analytic spherical cell area
STANDARD_GRAVITY_M_S2 = 9.80665  # g0, converts surface geopotential to height

# No random seed is defined here. The substrate and the GF4-A rehearsal are
# deterministic, and the H01 block bootstrap's per-stratum PCG64 seeds are derived
# in ``scripts/h01/config.py`` (``stratum_seed``) and recorded in manifest
# section 4, never defaulted in code.

# Stage registry grows as peril pipelines are designed from the research corpus.
PIPELINE_STAGES: tuple[tuple[int, str, str], ...] = (
    (0, "bootstrap", "Repository substrate / dry-run placeholder"),
)

PERILS_IN_SCOPE: tuple[str, ...] = (
    "tc",
    "hail",
    "flood",
    "wildfire",
    "drought",
    "coastal",
)

PERILS_OUT_OF_SCOPE: tuple[str, ...] = (
    "earthquake",
    "tsunami",
    "volcanic",
)

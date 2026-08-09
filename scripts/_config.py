"""Shared constants registry for GUCM-H.

All grid dimensions, version identity, and pipeline stage metadata live here.
Stage scripts must import from this module — never redefine constants inline.
"""

from __future__ import annotations

MODEL_VERSION = "0.0.1"
MODEL_NAME = "global-unified-cat-model"
AI_COLLABORATOR = "theonlymuffinbot"

# Placeholder global grid — finalize in Phase C with a version bump.
# Values are intentionally unset-scale placeholders until corpus + methodology
# lock the resolution.
GRID_RESOLUTION_DEG = 0.05
# Full global 0.05° would be huge; do not materialize dense arrays at this scale.
SPARSE_EVENT_KEYS = ("rows", "cols", "vals")

RNG_SEED = 42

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

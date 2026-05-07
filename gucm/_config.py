"""Global configuration registry for GUCM-H.

This module is the *single source of truth* for model-wide constants and contracts that
must remain consistent across perils and across pipeline stages.

Key responsibilities:
- Define the v1.0 output grid (0.05° global) and any legacy ingest grids.
- Provide canonical return periods and catalog lengths.
- Define the canonical climate-index names present in :class:`gucm.climate_state.state.ClimateState`.
- Define stochastic determinism defaults (base RNG seed).
- Define sparse-safety constraints used by CI/tests to prevent dense-global allocations in stochastic loops.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class GridSpec:
    """A regular lat/lon grid specification.

    The GUCM-H treats the grid as a contract: any change to the global output grid
    requires a major version bump and a full rerun of catalogs.
    """

    grid_key: str
    dx_deg: float
    lat_min: float
    lat_max: float
    lon_min: float
    lon_max: float
    nrows: int
    ncols: int


# v1.0 output grid contract (0.05° global)
DX = 0.05
LAT_MIN = -90.0
LAT_MAX = 90.0
LON_MIN = -180.0
LON_MAX = 180.0

# Include poles and wrap-around cell convention explicitly.
NROWS_GLOBAL = int(round((LAT_MAX - LAT_MIN) / DX)) + 1  # 3600 + 1
NCOLS_GLOBAL = int(round((LON_MAX - LON_MIN) / DX)) + 1  # 7200 + 1

GRID_GLOBAL_0P05_V1 = GridSpec(
    grid_key="global_0p05_v1",
    dx_deg=DX,
    lat_min=LAT_MIN,
    lat_max=LAT_MAX,
    lon_min=LON_MIN,
    lon_max=LON_MAX,
    nrows=NROWS_GLOBAL,
    ncols=NCOLS_GLOBAL,
)

# Legacy companion-model (CONUS) ingest grid
NROWS_CONUS = 520
NCOLS_CONUS = 1180

RP_YEARS = (10, 25, 50, 100, 200, 250, 500, 1000, 5000, 10000)

N_SIM_YEARS_SMOKE = 1_000
N_SIM_YEARS_SHORT = 10_000
N_SIM_YEARS_FULL = 100_000

CLIMATE_INDICES = ("ENSO34", "AMO", "PDO", "NAO")

RNG_SEED = 42

# Dense allocation ceiling inside stochastic loops.
SPARSE_DENSE_FORBIDDEN_BYTES = 256 * 1024 * 1024  # 256 MiB

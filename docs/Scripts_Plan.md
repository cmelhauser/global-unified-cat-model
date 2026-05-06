# GUCM Scripts Implementation Plan

> **Repo sync (implementation):** on `main`, scripts **`00`–`05`** plus **`run_pipeline.py`** exist under `scripts/`;
> `gucm/` includes **`gucm/hazard/base.py`**, **`gucm/hazard/registry.py`**, registered **`TCHazardBuilder`**,
> **`gucm/pipeline_baseline.py`**, **`gucm/outputs/run_dir.py`**, and **`gucm/uncertainty.py`**. CI: **Ruff** + **pytest**
> on every push/PR (`.github/workflows/ci.yml`); optional **manual** integration workflow (`.github/workflows/integration.yml`).
> For the pause point and next steps, see **`CHANGELOG.md`** (Unreleased) and **`README.md`** (“Resume work here”).

## Overview

This document is the authoritative engineering plan for translating the
phased GUCM `docs/Implementation_Plan.md` into runnable Python. It specifies the
exact repository layout, what every script and module does step by step, what
every test file exercises, and how GitHub Actions will enforce quality gates.
This plan is intended to be concrete and testable, but it should be treated as
a roadmap until the repository actually transitions from documentation-first to
an implementation repository.

---

## Repository layout after scaffolding

```
global-unified-cat-model/
├── gucm/                          # installable Python package
│   ├── __init__.py                # version string only
│   ├── config.py                  # seeds, canonical paths, schema constants
│   ├── exposure.py                # OED-compatible exposure load/validate
│   ├── hazard/
│   │   ├── __init__.py
│   │   ├── base.py                # HazardBuilder Protocol — all perils implement this
│   │   ├── centroids.py           # centroid builders aligned to exposure
│   │   ├── tc.py                  # TropCyclone hazard builder (peril: TC)
│   │   ├── flood.py               # stub — Flood hazard builder (peril: FL)
│   │   └── registry.py            # maps peril string → HazardBuilder class
│   ├── impact/
│   │   ├── __init__.py
│   │   ├── base.py                # ImpactFuncBuilder Protocol — all perils implement this
│   │   ├── functions.py           # ImpactFuncSet builders (TC; stubs for FL, SCS, EQ)
│   │   └── engine.py              # peril-agnostic impact runner + output assembly
│   └── outputs/
│       ├── __init__.py
│       ├── persist.py             # write ELT, EP curves, run metadata
│       └── validate.py            # directional sanity checks
│
├── scripts/
│   ├── run_pipeline.py            # top-level CLI entry point (calls 00→04); --peril flag
│   ├── 00_verify_env.py           # Phase 0-1: env + CLIMADA smoke test
│   ├── 01_build_exposure.py       # Phase 3: load, validate, save exposure
│   ├── 02_build_hazard_tc.py      # Phase 4: centroids + TropCyclone hazard
│   ├── 03_run_impact.py           # Phase 5-6: impact functions + engine
│   ├── 04_validate_baseline.py    # Phase 7: baseline validation + checks
│   └── 05_uncertainty.py          # Phase 8: uncertainty + sensitivity
│
├── tests/
│   ├── conftest.py                # shared pytest fixtures (synthetic data)
│   ├── unit/
│   │   ├── test_config.py
│   │   ├── test_exposure.py
│   │   ├── test_centroids.py
│   │   ├── test_hazard_base.py    # Protocol conformance tests for all perils
│   │   ├── test_hazard_tc.py
│   │   ├── test_hazard_registry.py
│   │   ├── test_impact_functions.py
│   │   ├── test_impact_engine.py
│   │   ├── test_persist.py
│   │   └── test_validate.py
│   └── integration/
│       ├── test_pipeline_smoke.py # minimal end-to-end with synthetic data
│       └── test_pipeline_e2e.py   # full run gated behind CLIMADA_DATA env var
│
├── data/                          # gitignored; raw + cached intermediates
│   ├── raw/
│   ├── processed/
│   ├── cache/
│   └── outputs/                   # versioned run directories land here
│
├── notebooks/                     # exploratory work (gitignored for large outputs)
├── pyproject.toml                 # package metadata, deps, tool config
└── .github/
    └── workflows/
        ├── ci.yml                 # lint + type-check + unit + smoke (every push/PR)
        └── integration.yml        # full pipeline (manual trigger / nightly)
```

> **Note on `.gitignore`**: `data/` (all subdirs), `notebooks/*.ipynb` outputs,
> `*.hdf5`, `*.parquet`, and `__pycache__/` must be listed. A `.gitkeep` is added
> to `data/raw/`, `data/processed/`, `data/cache/`, and `data/outputs/` so the
> directory structure is committed without data files.

If `data/` is gitignored, `.gitkeep` will also be ignored unless the `.gitignore`
explicitly re-includes it (e.g., add `!data/**/.gitkeep` after the `data/` rule).

---

## `pyproject.toml` — package and toolchain

```toml
[build-system]
requires = ["setuptools>=68", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "gucm"
version = "0.1.0"
requires-python = ">=3.10"
dependencies = [
    # Pick and pin a single CLIMADA major version for reproducibility.
    # Docs in this repository cite CLIMADA 6.x, so plan against that API surface
    # and pin an exact version once a baseline run works.
    "climada>=6.0",
    "numpy>=1.26",
    "pandas>=2.2",
    "scipy>=1.13",
    "matplotlib>=3.9",
    "pydantic>=2.7",         # exposure schema validation
    "click>=8.1",            # CLI interface for all scripts
    "rich>=13",              # progress + logging output
    "h5py>=3.11",            # HDF5 for hazard persistence
    # Many CLIMADA workflows use GeoDataFrames; tests/fixtures below assume this.
    "geopandas>=1.0",
    "shapely>=2.0",
    "pyproj>=3.6",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.2",
    "pytest-cov>=5.0",
    "ruff>=0.4",
    "mypy>=1.10",
    "pandas-stubs",
    "types-tqdm",
]

[tool.setuptools.packages.find]
where = ["."]
include = ["gucm*"]

[tool.ruff]
line-length = 120

[tool.ruff.lint]
select = ["E", "F", "W", "I", "UP", "ANN"]
ignore = ["ANN101", "ANN201"]

[tool.mypy]
strict = true
ignore_missing_imports = true

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-v --tb=short"
markers = [
    "integration: requires CLIMADA_DATA env var and IBTrACS download",
    "slow: long-running test",
]
```

---

## `gucm/config.py`

**Purpose**: Single source of truth for reproducibility-critical constants.
Nothing else in the codebase hard-codes a seed, path, or schema field name.

```python
from pathlib import Path

# Reproducibility
GLOBAL_SEED: int = 42

# Canonical directory layout (resolved at import; overridable via env vars)
REPO_ROOT     = Path(__file__).resolve().parents[1]
DATA_DIR      = REPO_ROOT / "data"
RAW_DIR       = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
CACHE_DIR     = DATA_DIR / "cache"
OUTPUT_DIR    = DATA_DIR / "outputs"

# OED-compatible exposure column names
# impf_TC is the TC-specific impact function ID column; additional perils add
# their own columns (e.g. impf_FL for flood) but share the base required cols.
EXPOSURE_BASE_REQUIRED_COLS = ("latitude", "longitude", "value")
EXPOSURE_OPTIONAL_COLS      = ("region_id", "occupancy", "construction", "id")

# Per-peril required columns (merged with base at validation time)
PERIL_IMPF_COL: dict[str, str] = {
    "TC": "impf_TC",
    "FL": "impf_FL",
    "SCS": "impf_SCS",
    "EQ": "impf_EQ",
    "WF": "impf_WF",
}

# Supported perils (expand as builders are implemented)
SUPPORTED_PERILS: tuple[str, ...] = ("TC",)   # FL, SCS, EQ, WF — stubs only

# Output artifact filenames (versioned by run_id at runtime)
ELT_FILENAME      = "event_loss_table.parquet"
EP_FILENAME       = "ep_curves.parquet"
METADATA_FILENAME = "run_metadata.json"
HAZARD_CACHE_FILE = "hazard_{peril}.hdf5"   # .format(peril=peril) at runtime
```

**Tests**: `tests/unit/test_config.py`

| Test | Assert |
|------|--------|
| `test_all_path_constants_are_Path` | `DATA_DIR`, `RAW_DIR`, `PROCESSED_DIR`, `CACHE_DIR`, `OUTPUT_DIR` are all `Path` instances |
| `test_output_dir_is_under_data` | `OUTPUT_DIR.parent == DATA_DIR` |
| `test_global_seed_positive_int` | `GLOBAL_SEED` is `int`; value > 0 |
| `test_base_required_cols_present` | Tuple contains `latitude`, `longitude`, `value` |
| `test_peril_impf_col_keys` | `PERIL_IMPF_COL` has at least `TC` key |
| `test_supported_perils_subset_of_impf_keys` | Every item in `SUPPORTED_PERILS` is a key in `PERIL_IMPF_COL` |
| `test_hazard_cache_file_has_format_placeholder` | `HAZARD_CACHE_FILE.format(peril="TC")` contains `"TC"` |

---

## `gucm/exposure.py`

**Purpose**: Load an exposure CSV/Parquet into a validated `climada.entity.Exposures`
object. Enforces OED-compatible schema, catches common data quality issues early.

### Public API

```python
def load_exposure(
    path: Path | str,
    *,
    peril: str = "TC",
    value_unit: str = "USD",
    seed: int = GLOBAL_SEED,
) -> Exposures:
    """Load, validate, and return a CLIMADA Exposures object.

    peril: used to derive the required impf_<PERIL> column name from config.
    value_unit: assigned to exposures.value_unit; defaults to 'USD'.
    """

def validate_exposure_df(df: pd.DataFrame, *, peril: str = "TC") -> None:
    """Raise ExposureValidationError with a clear message on any violation."""

class ExposureValidationError(ValueError):
    pass
```

### `load_exposure` — step by step

1. Resolve `path` to an absolute `Path`. Raise `FileNotFoundError` if missing.
2. Read into `pd.DataFrame`. Support `.csv` and `.parquet` by extension only;
   raise `ValueError` for any other extension.
3. Derive required columns: `EXPOSURE_BASE_REQUIRED_COLS + (PERIL_IMPF_COL[peril],)`.
4. Call `validate_exposure_df(df, peril=peril)`.
5. Construct `climada.entity.Exposures` from the dataframe.
6. Set `exposures.ref_year` to the current calendar year.
7. Assign `exposures.value_unit = value_unit`.
8. Return the object.

### `validate_exposure_df` — checks in order

1. All required columns present → `ExposureValidationError` lists missing columns.
2. No null values in required columns.
3. `latitude` values in `[-90, 90]`; `longitude` values in `[-180, 180]`.
4. All `value` entries are strictly positive (`> 0`).
5. No duplicate `(latitude, longitude)` pairs (warn via `warnings.warn`; do not raise).
6. `impf_<PERIL>` values are integers ≥ 1.

### `tests/unit/test_exposure.py`

| Test | Setup | Assert |
|------|-------|--------|
| `test_load_csv_happy_path` | Temp CSV with 5 valid rows | Returns `Exposures` with `gdf` length 5 |
| `test_load_parquet` | Temp Parquet with 5 valid rows | Returns `Exposures` |
| `test_load_unsupported_extension` | Path ending in `.xlsx` | `ValueError` |
| `test_missing_required_column` | Drop `value` column | `ExposureValidationError` mentioning `value` |
| `test_null_in_latitude` | Set one latitude to NaN | `ExposureValidationError` |
| `test_out_of_range_latitude` | latitude = 91 | `ExposureValidationError` |
| `test_out_of_range_longitude` | longitude = 181 | `ExposureValidationError` |
| `test_negative_value` | value = -1 | `ExposureValidationError` |
| `test_zero_value` | value = 0 | `ExposureValidationError` |
| `test_duplicate_coords_warns` | Two rows with identical lat/lon | `warnings.warn` called; no exception |
| `test_impf_TC_zero_raises` | `impf_TC` = 0 | `ExposureValidationError` |
| `test_value_unit_kwarg` | `value_unit="GBP"` | `exposures.value_unit == "GBP"` |
| `test_peril_fl_requires_impf_fl` | Valid FL exposure (has `impf_FL`) | Returns `Exposures` without error |
| `test_peril_fl_missing_impf_fl` | FL exposure without `impf_FL` | `ExposureValidationError` mentioning `impf_FL` |

---

## `gucm/hazard/base.py`

**Purpose**: Defines the `HazardBuilder` `Protocol` that every peril module
must satisfy. This is the multi-peril extensibility contract — adding a new
peril means implementing this interface and registering it in `registry.py`.
No existing code changes.

```python
from typing import Protocol, runtime_checkable
from climada.hazard import Hazard
from climada.hazard import Centroids

@runtime_checkable
class HazardBuilder(Protocol):
    """Protocol every peril hazard builder must satisfy."""

    peril_id: str   # e.g. "TC", "FL", "SCS", "EQ", "WF"

    def build(
        self,
        centroids: Centroids,
        **kwargs: object,
    ) -> Hazard:
        """Return a validated CLIMADA Hazard object for this peril."""

    def sanity_check(self, hazard: Hazard) -> dict[str, float]:
        """Return diagnostic scalars; raise on critical failure."""
```

**Multi-peril hook**: When a new peril (e.g. Flood) is implemented,
the developer creates `gucm/hazard/flood.py` with a class that satisfies
`HazardBuilder`, then registers it in `registry.py`. Nothing else changes.

---

## `gucm/hazard/registry.py`

**Purpose**: Maps peril string identifiers to their `HazardBuilder` classes.
`run_pipeline.py` and `03_run_impact.py` use this to resolve `--peril` at
runtime without hard-coded `if/elif` chains.

```python
from gucm.hazard.base import HazardBuilder

_REGISTRY: dict[str, type[HazardBuilder]] = {}

def register(peril_id: str):
    """Decorator: @register("TC") on a HazardBuilder class."""
    def decorator(cls: type[HazardBuilder]) -> type[HazardBuilder]:
        _REGISTRY[peril_id] = cls
        return cls
    return decorator

def get_builder(peril_id: str) -> type[HazardBuilder]:
    """Return the HazardBuilder class for peril_id, or raise KeyError."""
    if peril_id not in _REGISTRY:
        raise KeyError(
            f"No hazard builder registered for peril '{peril_id}'. "
            f"Registered: {sorted(_REGISTRY)}"
        )
    return _REGISTRY[peril_id]

def list_perils() -> list[str]:
    return sorted(_REGISTRY)
```

Usage in `gucm/hazard/tc.py`:
```python
@registry.register("TC")
class TCHazardBuilder:
    peril_id = "TC"
    def build(self, centroids, **kwargs): ...
    def sanity_check(self, hazard): ...
```

### `tests/unit/test_hazard_registry.py`

| Test | Assert |
|------|--------|
| `test_tc_is_registered` | `get_builder("TC")` returns a class |
| `test_unknown_peril_raises` | `get_builder("XYZ")` raises `KeyError` with helpful message |
| `test_list_perils_contains_tc` | `"TC"` in `list_perils()` |
| `test_registered_class_satisfies_protocol` | `isinstance(get_builder("TC")(), HazardBuilder)` is `True` |

---

## `gucm/impact/base.py`

**Purpose**: `ImpactFuncBuilder` Protocol — mirrors `HazardBuilder` for the
vulnerability layer. Ensures each peril's impact function set is built via
the same interface.

```python
from typing import Protocol, runtime_checkable
from climada.entity import ImpactFuncSet

@runtime_checkable
class ImpactFuncBuilder(Protocol):
    peril_id: str

    def build(self, *, region: str = "global", impf_id: int = 1) -> ImpactFuncSet:
        """Return a validated ImpactFuncSet for this peril and region."""

    def list_regions(self) -> list[str]:
        """Return calibrated regions; 'global' is always present."""
```

When a new peril is implemented, its `ImpactFuncBuilder` is registered
analogously to the hazard registry — a second `_REGISTRY` dict in
`gucm/impact/functions.py` maps `peril_id → ImpactFuncBuilder`.

---

## `gucm/hazard/centroids.py`

**Purpose**: Build a `climada.hazard.Centroids` object aligned to an
`Exposures` object. Optionally expand with a buffer grid around the exposure
bounding box.

### Public API

```python
def centroids_from_exposures(
    exposures: Exposures,
    *,
    buffer_deg: float = 0.0,
    res_deg: float | None = None,
) -> Centroids:
    """
    If res_deg is None: create centroids at exact exposure point locations.
    If res_deg is set: create a regular grid covering bbox + buffer, then
    subset to centroids within buffer_deg of at least one exposure point.
    """
```

### Step by step

1. Extract `lat`, `lon` arrays from `exposures.gdf`.
2. If `res_deg is None`: construct `Centroids` directly from lat/lon arrays.
3. If `res_deg` is set: compute bounding box, expand by `buffer_deg`, build
   regular grid via `np.arange`, filter to points within `buffer_deg` of the
   nearest exposure, construct `Centroids`.
4. Attach CRS `EPSG:4326`.
5. Return `Centroids` object.

### `tests/unit/test_centroids.py`

| Test | Assert |
|------|--------|
| `test_exact_alignment` | `len(centroids)` == number of exposure rows; each centroid matches an exposure point |
| `test_grid_mode_covers_bbox` | All exposure points are within `buffer_deg` of at least one centroid |
| `test_zero_buffer` | Works without error for exact mode |
| `test_empty_exposure_raises` | `ValueError` for 0-row `Exposures` |

---

## `gucm/hazard/tc.py`

**Purpose**: Load IBTrACS TC tracks and compute a `TropCyclone` hazard object.

### Public API

```python
def load_tracks(
    source: str = "ibtracs_all",
    *,
    basin: str | None = None,
    years: tuple[int, int] | None = None,
    cache_dir: Path = CACHE_DIR,
    force_reload: bool = False,
) -> TCTracks:
    """Load IBTrACS tracks, optionally filter by basin and year range.

    On first call: reads from IBTrACS and writes to cache.
    On subsequent calls: loads from cache unless force_reload=True.
    """

def build_tc_hazard(
    tracks: TCTracks,
    centroids: Centroids,
    *,
    provider: str = "H08",
) -> TropCyclone:
    """Compute wind speed footprints for all tracks at all centroids.

    Uses the TropCyclone constructor method for the pinned CLIMADA version.
    """

def sanity_check_hazard(hazard: TropCyclone) -> dict[str, float]:
    """
    Return a dict of diagnostic scalars. Raise HazardSanityError if any
    critical check fails.
    """

class HazardSanityError(RuntimeError):
    pass
```

This module also decorates `TCHazardBuilder` with `@registry.register("TC")`
so that `run_pipeline.py` can resolve it via `registry.get_builder("TC")`.

### `load_tracks` — step by step

1. Set `np.random.seed(GLOBAL_SEED)` before any stochastic operations.
2. Compute cache path: `cache_dir / f"tc_tracks_{source}_{basin}_{years[0]}-{years[1]}.hdf5"`.
3. **If cache file exists and `force_reload=False`**: load via `TCTracks.from_hdf5(cache_path)`
   and return immediately (skip IBTrACS download).
4. Instantiate `TCTracks()`.
5. Call `tracks.read_ibtracs_netcdf(provider=source, year_range=years, basin=basin)`.
   If `year_range` is `None`, load all available years.
6. Log the number of tracks loaded.
7. Write to cache: `tracks.write_hdf5(cache_path)`.
8. Return `TCTracks`.

### `build_tc_hazard` — step by step

CLIMADA APIs have changed across major versions. Use the hazard construction
method appropriate for the pinned CLIMADA major version (e.g., classmethod-based
construction in recent versions).

```python
tc_hazard = TropCyclone.from_tracks(tracks, centroids=centroids, intensity_thres=0)
```

Steps:
1. Log number of tracks and number of centroids.
2. Call `TropCyclone.from_tracks(tracks, centroids=centroids, intensity_thres=0)`.
   (`intensity_thres=0` retains all footprint values for inspection; the default
   clips low values to zero which can suppress diagnostic output.)
3. Confirm `tc_hazard.check()` passes without error.
4. Log summary: event count, centroid count, max intensity.
5. Return `TropCyclone`.

> **CLIMADA API note**: the impact calculation entry point differs across
> versions. Align `gucm/impact/engine.py` and the scripts to the pinned CLIMADA
> major version and avoid mixing call patterns.

### `sanity_check_hazard` — checks

| Check | Failure condition | Configurable? |
|-------|-----------------|---------------|
| `max_wind_ms` | max intensity ≤ 0 or > 110 m/s | Upper bound via `max_wind_cap` kwarg |
| `events_with_nonzero_footprint` | fewer than 1% of events have any non-zero intensity at any centroid | Threshold via `min_nonzero_pct` kwarg (default 0.01) |
| `spatial_extent_ok` | All non-zero intensity centroids are over open ocean only | Warn only; does not raise |

Returns `{"max_wind_ms": float, "events_nonzero_pct": float}`.
Raises `HazardSanityError` if any critical check fails.

> **Threshold note**: for narrow year ranges or small geographic regions,
> `events_nonzero_pct` can legitimately be low. Pass `min_nonzero_pct=0.0`
> to disable this check during development.

### `tests/unit/test_hazard_tc.py`

Mocking strategy: CLIMADA I/O is mocked via `unittest.mock.patch`. Tests
exercise logic without hitting disk or network.

| Test | Mock | Assert |
|------|------|--------|
| `test_load_tracks_calls_read_ibtracs` | Patch `TCTracks.read_ibtracs_netcdf` + `write_hdf5`; no cache file | `read_ibtracs_netcdf` called once with correct args; cache written |
| `test_load_tracks_uses_cache` | Cache HDF5 file exists; patch `TCTracks.from_hdf5` | `read_ibtracs_netcdf` NOT called; `from_hdf5` called once |
| `test_load_tracks_force_reload_bypasses_cache` | Cache file exists; `force_reload=True`; patch read + write | `read_ibtracs_netcdf` called; cache overwritten |
| `test_build_hazard_calls_from_tracks` | Patch `TropCyclone.from_tracks` + `.check` | Both called exactly once |
| `test_build_hazard_returns_tropcyclone` | Patch returns mock `TropCyclone` | Return value is a `TropCyclone` |
| `test_sanity_check_passes_for_valid_hazard` | Synthetic sparse intensity matrix, max wind 50 m/s | Returns dict with keys `max_wind_ms`, `events_nonzero_pct` |
| `test_sanity_check_raises_on_zero_wind` | All-zero intensity matrix | `HazardSanityError` |
| `test_sanity_check_raises_on_extreme_wind` | Max wind 200 m/s | `HazardSanityError` |
| `test_sanity_check_min_nonzero_pct_configurable` | 0 non-zero events, `min_nonzero_pct=0.0` | No exception raised |
| `test_tc_builder_satisfies_protocol` | `TCHazardBuilder` instantiation | `isinstance(builder, HazardBuilder)` is `True` |

---

## `gucm/impact/functions.py`

**Purpose**: Build CLIMADA `ImpactFuncSet` objects for TC (and eventually
other perils). Keeps impact function definitions version-controlled and
separate from execution.

### Public API

```python
def tc_impact_funcset(
    *,
    region: str = "global",
    impf_id: int = 1,
) -> ImpactFuncSet:
    """
    Return an ImpactFuncSet with one TC impact function.
    region: 'global' | 'NA' | 'WP' | 'EP' | 'NI' | 'SI' | 'SP' | 'SA'
    Uses sigmoid-family damage curves calibrated per the CLIMADA literature.
    """

def list_available_regions() -> list[str]:
    """Return the regions for which impact functions are defined."""
```

### `tc_impact_funcset` — step by step

1. Validate `region` against `list_available_regions()`. Raise `ValueError` if unknown.
2. Define intensity axis: `np.linspace(0, 120, 13)` in m/s (0 to 120 m/s, 10 m/s steps).
3. Define mean damage ratio (MDR) from a lookup table of sigmoid parameters `(v_half, scale)`
   drawn from Eberenz et al. (2021) regional calibration:
   - `global`: v_half=74.7, scale=0.14
   - `NA`:     v_half=59.6, scale=0.11
   - `WP`:     v_half=84.5, scale=0.21
   - (remaining regions use global as fallback until calibrated)
4. Compute MDR using `1 / (1 + (v_half / v)^scale)` for v > 0; MDR=0 for v=0.
5. Clip MDR to [0, 1].
6. Build `ImpactFunc` object; set `haz_type="TC"`, `id=impf_id`.
7. Wrap in `ImpactFuncSet`; call `.check()`.
8. Return.

### `tests/unit/test_impact_functions.py`

| Test | Assert |
|------|--------|
| `test_global_mdr_monotone` | MDR values are non-decreasing with intensity |
| `test_global_mdr_bounded` | All MDR values in [0, 1] |
| `test_global_mdr_zero_at_zero_wind` | MDR(0) == 0.0 |
| `test_regional_na` | Returns `ImpactFuncSet`; `.check()` passes |
| `test_unknown_region_raises` | `ValueError` containing region name |
| `test_list_available_regions_nonempty` | Returns list with at least `'global'` |
| `test_funcset_passes_climada_check` | `impf_set.check()` raises no exception |

---

## `gucm/impact/engine.py`

**Purpose**: Run the CLIMADA impact engine and assemble output DataFrames.
Peril-agnostic: accepts any `Hazard` subclass alongside any `ImpactFuncSet`.

### Public API

```python
@dataclass
class ImpactResult:
    elt: pd.DataFrame         # event loss table
    aal: float                # annual average loss (aai_agg)
    ep_oep: pd.DataFrame      # OEP (occurrence exceedance probability)
    ep_aep: pd.DataFrame      # AEP (aggregate exceedance probability)
    impact_obj: Impact        # raw CLIMADA Impact for inspection
    # Note: if save_mat=False (default), impact_obj.imp_mat is None.
    # For large portfolios, do not set save_mat=True in production runs
    # unless the location-level matrix is explicitly needed.

def compute_impact(
    exposures: Exposures,
    hazard: Hazard,            # accepts any CLIMADA Hazard subclass
    impf_set: ImpactFuncSet,
    *,
    save_mat: bool = False,
) -> ImpactResult:
    """Run the CLIMADA impact calculation and return structured result."""
```

### `compute_impact` — step by step

CLIMADA has changed its impact calculation entry points across major versions.

1. Call the impact calculation entry point for the pinned CLIMADA version
   (e.g., `ImpactCalc(exposures, impf_set, hazard).impact(save_mat=save_mat)` in
   recent versions). Avoid mixing deprecated call patterns.
2. Build ELT: `pd.DataFrame` with columns
   `["event_id", "event_name", "year", "loss", "loss_ratio"]`.
   - `event_id`: `hazard.event_id`
   - `event_name`: `hazard.event_name`
   - `year`: extracted from `hazard.date` via `pd.DatetimeIndex`
   - `loss`: `impact.at_event`
   - `loss_ratio`: `impact.at_event / exposures.gdf["value"].sum()` (portfolio fraction)
3. Compute `aal = float(impact.aai_agg)`.
4. **OEP curve**: call `freq_curve = impact.calc_freq_curve()`. Build DataFrame
   with columns `["return_period_yr", "loss"]` from `freq_curve.return_per` and
   `freq_curve.impact`. Tag with `curve_type = "OEP"`.
5. **AEP curve**: annual aggregate losses require an annual process model. Two
   defensible options are:
   - **Simulation-based AEP**: simulate many years by sampling event counts
     (e.g., Poisson with rate = sum of event frequencies) and sampling event
     severities from the event-loss distribution (with replacement, weighted by
     event frequencies), then compute exceedance on annual sums.
   - **Catalog-year AEP** (only if the catalog explicitly encodes simulated
     years): sum losses within each simulated year and compute exceedance on the
     annual sums.

   Do **not** assume that `hazard.date` years define a valid annual aggregation
   for AEP unless the event set was generated as a year-based catalog. Build a
   DataFrame with `curve_type = "AEP"`.
6. Return `ImpactResult`.

> **CLIMADA API note**: `impact.calc_freq_curve()` returns a `FreqCurve`
> named-tuple with fields `return_per`, `impact`, `unit`, `label`. Access
> `.return_per` and `.impact` for the DataFrame columns.

### `tests/unit/test_impact_engine.py`

| Test | Mock | Assert |
|------|------|--------|
| `test_compute_impact_calls_impact_calc` | Patch `ImpactCalc` | `ImpactCalc(exp, impf, haz).impact()` called once |
| `test_elt_has_required_columns` | Synthetic `Impact` with 3 events | ELT has `event_id`, `event_name`, `year`, `loss`, `loss_ratio` |
| `test_elt_loss_nonnegative` | Synthetic data | All `loss` values ≥ 0 |
| `test_elt_loss_ratio_in_unit_interval` | Synthetic data | All `loss_ratio` values in [0, 1] |
| `test_aal_is_scalar_float` | Synthetic data | `aal` is `float`; `aal >= 0` |
| `test_oep_return_periods_ascending` | Synthetic EP curve | Return periods strictly ascending |
| `test_aep_return_periods_ascending` | Synthetic annual aggregation | Return periods strictly ascending |
| `test_oep_loss_nondecreasing` | Synthetic data | OEP losses non-decreasing with return period |
| `test_save_mat_false_default` | Default call | `impact_obj.imp_mat` is `None` |
| `test_save_mat_true_preserves_matrix` | `save_mat=True` | `impact_obj.imp_mat` is not `None` |

---

## `gucm/outputs/persist.py`

**Purpose**: Write run outputs (ELT, EP curves, metadata) to versioned
directories so every run is independently reproducible.

### Public API

```python
def make_run_dir(
    base: Path = OUTPUT_DIR,
    *,
    run_id: str | None = None,
) -> Path:
    """Create and return a timestamped run directory under base/."""

def write_outputs(
    result: ImpactResult,
    run_dir: Path,
    *,
    metadata: dict,
) -> None:
    """Write ELT, EP curves, and metadata to run_dir."""

def build_metadata(
    exposures: Exposures,
    hazard: TropCyclone,
    impf_set: ImpactFuncSet,
    *,
    extra: dict | None = None,
) -> dict:
    """Build a JSON-serializable metadata dict for a run."""
```

### `make_run_dir` — step by step

1. If `run_id` is `None`, set `run_id = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")`.
2. Create `base / run_id` with `mkdir(parents=True, exist_ok=False)`.
   Raise `FileExistsError` if already present.
3. Return the new directory.

### `write_outputs` — step by step

1. Write `result.elt` to `run_dir / ELT_FILENAME` as Parquet.
2. Write `result.ep_oep` and `result.ep_aep` to `run_dir / EP_FILENAME` as
   Parquet (multi-key with `curve_type` column: `"OEP"` / `"AEP"`).
3. Serialize `metadata` to `run_dir / METADATA_FILENAME` as JSON with
   `indent=2`, `ensure_ascii=False`.

### `build_metadata` — fields

```json
{
  "run_id":          "20260505T120000Z",
  "climada_version": "<climada.__version__>",
  "gucm_version":    "<gucm.__version__>",
  "timestamp_utc":   "2026-05-05T12:00:00Z",
  "n_exposure_pts":  1000,
  "n_events":        500,
  "n_centroids":     1000,
  "peril":           "TC",
  "region":          "NA",
  "track_source":    "ibtracs_all",
  "year_range":      [1980, 2020],
  "basin":           "NA",
  "wind_provider":   "H08",
  "seed":            42,
  "aal":             1234567.89,
  "extra":           {}
}
```

`track_source`, `year_range`, `basin`, and `wind_provider` are essential for
reproducibility — a run cannot be replicated without knowing the exact IBTrACS
configuration. These are passed via the `extra` dict from the calling script
if not provided directly to `build_metadata`.

### `tests/unit/test_persist.py`

| Test | Assert |
|------|--------|
| `test_make_run_dir_creates_directory` | Directory exists after call |
| `test_make_run_dir_auto_timestamp` | `run_id=None` → directory name matches `%Y%m%dT%H%M%SZ` pattern |
| `test_make_run_dir_idempotent_run_id` | Second call with same `run_id` raises `FileExistsError` |
| `test_write_elt_readable` | Parquet file exists; read back matches original ELT |
| `test_write_ep_both_curves` | Parquet contains rows for both `"OEP"` and `"AEP"` |
| `test_metadata_json_valid` | Metadata file is valid JSON; contains all required keys |
| `test_build_metadata_has_climada_version` | `climada_version` key is a non-empty string |
| `test_build_metadata_has_track_fields` | `track_source`, `year_range`, `basin` keys all present |
| `test_build_metadata_extra_merged` | `extra={"foo": "bar"}` → `metadata["extra"]["foo"] == "bar"` |

---

## `gucm/outputs/validate.py`

**Purpose**: Directional sanity checks on `ImpactResult`. These are the
acceptance-criteria checks for Phase 7.

### Public API

```python
@dataclass
class ValidationReport:
    passed: bool
    checks: list[dict]   # [{"name": str, "passed": bool, "detail": str}, ...]

def run_validation(
    result: ImpactResult,
    *,
    expected_aal_range: tuple[float, float] | None = None,
) -> ValidationReport:
    """
    Run all directional checks and return a ValidationReport.
    Does not raise; the caller decides how to handle failures.
    """
```

### Checks in `run_validation`

| Check name | Logic | Passes if |
|-----------|-------|-----------|
| `elt_nonempty` | `len(result.elt) > 0` | True |
| `losses_nonnegative` | `result.elt["loss"].min() >= 0` | True |
| `aal_positive` | `result.aal > 0` | True |
| `oep_monotone` | OEP loss non-decreasing with return period | True |
| `p100_gt_aal` | 100-yr OEP loss > AAL | True |
| `aal_in_range` | If `expected_aal_range` given, AAL within range | True or range not given |

### `tests/unit/test_validate.py`

| Test | Setup | Assert |
|------|-------|--------|
| `test_all_pass_for_valid_result` | Synthetic clean `ImpactResult` | `report.passed == True` |
| `test_fails_on_empty_elt` | Zero-row ELT | `report.passed == False`; `elt_nonempty` check fails |
| `test_fails_on_negative_loss` | ELT with one negative loss | `losses_nonnegative` fails |
| `test_fails_on_zero_aal` | AAL = 0 | `aal_positive` fails |
| `test_fails_if_p100_less_than_aal` | OEP 100-yr loss artificially set below AAL | `p100_gt_aal` fails |
| `test_fails_if_oep_not_monotone` | OEP losses decreasing with return period | `oep_monotone` fails |
| `test_fails_if_aal_out_of_range` | AAL = 1e9, range (0, 1e6) | `aal_in_range` fails |
| `test_range_not_given_skips_check` | `expected_aal_range=None` | `aal_in_range` not in `report.checks` |
| `test_report_structure` | Any result | Each item in `checks` has `name`, `passed`, `detail` keys |
| `test_report_passed_is_conjunction` | Mix of passing and failing checks | `report.passed == False` iff any check failed |

---

## Scripts — detailed specifications

### `scripts/00_verify_env.py` (Phase 0–1)

**Purpose**: Confirm that Python ≥ 3.10, CLIMADA, and all GUCM dependencies
import correctly. Run a 10-second CLIMADA smoke test (small synthetic hazard).
Exit 0 on success, exit 1 with clear diagnostics on failure.

**CLI**:
```
python scripts/00_verify_env.py [--verbose]
```

**Steps**:
1. Check `sys.version_info >= (3, 10)`. Print version.
2. Import `climada`; print `climada.__version__`.
3. Import all `gucm.*` submodules; log each.
4. Run smoke test: create a 5-event synthetic `TropCyclone` + 10-centroid
   `Exposures` + global `ImpactFuncSet`; run the impact calculation using the
   CLIMADA API for the pinned major version (e.g., `ImpactCalc(...).impact()` in
   recent CLIMADA versions).
5. Assert AAL > 0 and event count == 5.
6. Print `✓ Environment verified` and write
   `data/outputs/env_check.json` with CLIMADA version, Python version,
   and timestamp.
7. Exit 0.

On any exception: print traceback, write `env_check.json` with `"status": "FAILED"`,
exit 1.

---

### `scripts/01_build_exposure.py` (Phase 3)

**Purpose**: Load a raw exposure file, validate it, and write a validated
Parquet copy plus a summary to `data/processed/`.

**CLI**:
```
python scripts/01_build_exposure.py \
    --input data/raw/exposure.csv \
    --output data/processed/exposure_validated.parquet \
    [--plot]
```

**Steps**:
1. Parse args with `click`.
2. Call `gucm.exposure.load_exposure(input)`.
3. Print validation summary: row count, lat/lon bounding box, value range,
   unique `impf_TC` values.
4. Write `exposures.gdf` to `--output` as Parquet via `pandas`.
5. If `--plot`: render a scatter plot of exposure locations coloured by
   `value` (log scale) and save to `data/processed/exposure_map.png`.
6. Print acceptance criteria: `✓ {n} exposure points loaded; no validation errors.`

**Failure modes**:
- `ExposureValidationError`: print message, exit 1.
- `FileNotFoundError`: print message, exit 1.

---

### `scripts/02_build_hazard_tc.py` (Phase 4)

**Purpose**: Load IBTrACS tracks, build centroids, compute `TropCyclone`
hazard footprints, run sanity checks, and write the hazard to HDF5 cache.

**CLI**:
```
python scripts/02_build_hazard_tc.py \
    --exposure data/processed/exposure_validated.parquet \
    --basin NA \
    --years 1980 2020 \
    --output data/cache/tc_hazard.hdf5 \
    [--force-reload] \
    [--plot]
```

**Steps**:
1. Load validated exposure Parquet → `Exposures` (re-validates; raises on failure).
2. Call `gucm.hazard.centroids.centroids_from_exposures(exposures)`.
   Log centroid count.
3. Call `gucm.hazard.tc.load_tracks(basin=basin, years=(y0, y1),
   cache_dir=CACHE_DIR, force_reload=force_reload)`.
   Log track count.
4. Call `gucm.hazard.tc.build_tc_hazard(tracks, centroids)`.
5. Call `gucm.hazard.tc.sanity_check_hazard(hazard)`.
   Print diagnostic scalars.
6. Write hazard to `--output` via `hazard.write_hdf5(output)`.
7. Print acceptance criteria:
   `✓ TC hazard computed: {n_events} events, {n_centroids} centroids, max wind {v:.1f} m/s.`

**Failure modes**:
- `HazardSanityError`: print message with guidance, exit 1.
- `MemoryError` during `TropCyclone.from_tracks`: suggest reducing `--years`
  range or using a narrower `--basin`, exit 1.
- Network failure during IBTrACS download: print retry guidance; note that
  `--force-reload` can be omitted on retry if a partial cache exists, exit 1.

---

### `scripts/03_run_impact.py` (Phases 5–6)

**Purpose**: Load exposure + hazard, build the impact function set, run the
impact engine, write all outputs to a new versioned run directory.

**CLI**:
```
python scripts/03_run_impact.py \
    --exposure data/processed/exposure_validated.parquet \
    --hazard   data/cache/tc_hazard.hdf5 \
    --region   NA \
    [--run-id  <string>] \
    [--save-mat]
```

**Steps**:
1. Load exposure and hazard from disk.
2. Call `gucm.impact.functions.tc_impact_funcset(region=region)`.
3. Call `gucm.impact.engine.compute_impact(exposures, hazard, impf_set,
   save_mat=save_mat)`.
4. Call `gucm.outputs.persist.make_run_dir(run_id=run_id)`.
5. Build metadata via `gucm.outputs.persist.build_metadata(...)`.
6. Call `gucm.outputs.persist.write_outputs(result, run_dir, metadata=meta)`.
7. Print summary table:
   ```
   ✓ Impact run complete
     Run directory : data/outputs/20260505T120000Z/
     Events        : 500
     AAL           : $1,234,567
     100-yr OEP    : $8,765,432
   ```

**Failure modes**:
- CLIMADA `Impact.calc` raises `MemoryError`: suggest `--no-save-mat`, exit 1.
- Missing hazard or exposure file: clear message, exit 1.

---

### `scripts/04_validate_baseline.py` (Phase 7)

**Purpose**: Load a completed run directory and run the full validation suite.
Optionally compare to a reference run to check directional consistency.

**CLI**:
```
python scripts/04_validate_baseline.py \
    --run-dir data/outputs/20260505T120000Z \
    [--reference-run data/outputs/<ref_run_id>] \
    [--expected-aal-min 1e6] \
    [--expected-aal-max 1e10]
```

**Steps**:
1. Load ELT from `run_dir / ELT_FILENAME`.
2. Load EP curves from `run_dir / EP_FILENAME`.
3. Load metadata from `run_dir / METADATA_FILENAME`.
4. Reconstruct `ImpactResult` (lightweight; no CLIMADA object needed for
   validation — only the DataFrames and AAL from metadata).
5. Call `gucm.outputs.validate.run_validation(result, expected_aal_range=...)`.
6. If `--reference-run`: load reference ELT and compare AAL directionally.
   Check: `current_aal / ref_aal` within `[0.5, 2.0]` (flag if outside).
7. Print full `ValidationReport` as a coloured table.
8. Exit 0 if all checks pass, exit 1 if any fail.

---

### `scripts/05_uncertainty.py` (Phase 8)

**Purpose**: Run a first-pass uncertainty and sensitivity analysis using
CLIMADA's `unsequa` module. Sample uncertain inputs, compute output
distributions, and produce a sensitivity ranking.

**CLI**:
```
python scripts/05_uncertainty.py \
    --exposure data/processed/exposure_validated.parquet \
    --hazard   data/cache/tc_hazard.hdf5 \
    --region   NA \
    --n-samples 100 \
    --output   data/outputs/uncertainty/
```

**Steps**:

The CLIMADA `unsequa` module builds `InputVar` objects (callable + `scipy.stats`
distributions) and runs **`CalcImpact`** with paired SALib sampling and
sensitivity methods (`make_sample` → `uncertainty` → `sensitivity`). Exact
signatures evolve by CLIMADA minor release; treat the
[UNSEQUA tutorial](https://climada-python.readthedocs.io/en/latest/tutorial/climada_engine_unsequa.html)
as authoritative.

**Implemented in `gucm/uncertainty.py` / `scripts/05_uncertainty.py`:**

1. Load exposure and hazard via the same loaders as `03_run_impact.py`.

2. Define two `InputVar` instances:

   - **Exposure:** scale `Exposures.gdf["value"]` by `portfolio_value_scale` ∼ Uniform on
     `[portfolio_scale_min, portfolio_scale_max]` (CLI defaults 0.9–1.1).
   - **Vulnerability:** rebuild the TC `ImpactFuncSet` while treating regional sigmoid
     **`v_half`** as Normal(mean = calibrated regional value, std =
     `v_half_relative_std × mean`) while holding regional **scale** fixed.

3. Instantiate `CalcImpact(exp_iv, impf_iv, hazard)` with a **fixed** hazard object.

4. Sample with `make_sample(N=n_samples, sampling_method=...)`: **Morris** when
   `n_samples < 200`, **Saltelli** when `n_samples ≥ 200` (paired with **Morris**
   vs **Sobol** sensitivity respectively).

5. Run `uncertainty(..., rp=<return periods>)` and merge parameter draws with metric
   columns (`aai_agg`, `rp100`, …) into `uncertainty_samples.parquet`.

6. Run `sensitivity(...)`; persist `get_largest_si()` (when available) to
   `sensitivity_indices.json`. Failures are captured as a string field instead of
   aborting the script.

7. Compute headline summaries (mean / std / 5–95% on `aai_agg`, mean `rp*` losses).

8. Write outputs:
   - `output / uncertainty_samples.parquet` — sample inputs + `aai_agg` (+ `rp*` columns).
   - `output / sensitivity_indices.json` — ranked sensitivity by input (`top_drivers_aai_agg`).
   - `output / uncertainty_report.md` — human-readable summary (mean±std AAL,
     CI bounds, top drivers).

9. Print top uncertainty drivers to console.

---

### `scripts/run_pipeline.py` (top-level entry point)

**Purpose**: One-command baseline run that chains scripts 01→04 in order
with sensible defaults. Calls each script's underlying Python functions
directly (not subprocess). Resolves the hazard builder and impact function
builder via the peril registry, so adding a new peril requires no changes
to this script.

**Implemented:** `scripts/run_pipeline.py` calls **`gucm.pipeline_baseline.run_tc_baseline_pipeline`**
(`TcBaselinePipelineConfig`). TC impact functions remain explicit (`tc_impact_funcset`) until a separate
impact-function registry exists. Ensure **`import gucm.hazard.tc`** (or **`import gucm.hazard`**) has run so
``registry.list_perils()`` includes ``"TC"``.

**CLI**:
```
python scripts/run_pipeline.py \
    --exposure data/raw/exposure.csv \
    --peril    TC \
    --basin    NA \
    --years    1980 2020 \
    --region   NA \
    [--run-id  <string>] \
    [--force-reload] \
    [--skip-validate]
```

`--peril` defaults to `TC`. Any peril registered in `gucm.hazard.registry`
is accepted; an unregistered value exits 1 with a helpful message listing
available perils.

**Steps**:
1. Validate `--peril` against `registry.list_perils()`; exit 1 if unknown.
2. Load + validate exposure (`01_build_exposure` logic), passing `peril`.
3. Look up `HazardBuilder = registry.get_builder(peril)`.
4. Build centroids + hazard via `HazardBuilder.build(centroids, ...)`.
5. Look up `ImpactFuncBuilder` for peril; build `ImpactFuncSet`.
6. Run impact engine + persist (`03_run_impact` logic).
7. Unless `--skip-validate`: run validation (`04_validate_baseline` logic)
   and exit 1 if any check fails.
8. Print final run summary with run directory path.

---

## Tests — integration

### `tests/integration/test_pipeline_smoke.py`

**Current repo:** lightweight checks without IBTrACS — registry presence, Parquet round-trip validation
via **`gucm.outputs.run_dir`**, and pipeline **configuration errors** (unknown / unregistered perils) that
fail before any CLIMADA download.

The **target** design below still applies for a richer smoke test (synthetic `TropCyclone` + exposures)
once CLIMADA is available in CI or local dev with ``.[climada]``.

**Fixtures** (in `tests/conftest.py`, auto-discovered by all unit and integration tests — optional expansion):

```python
@pytest.fixture
def synthetic_exposures() -> Exposures:
    """20-point OED-compatible exposure in the Gulf of Mexico."""
    rng = np.random.default_rng(42)
    gdf = gpd.GeoDataFrame({
        "latitude":  rng.uniform(24, 30, 20),
        "longitude": rng.uniform(-97, -80, 20),
        "value":     rng.uniform(1e5, 1e7, 20),
        "impf_TC":   np.ones(20, dtype=int),
        "geometry":  gpd.points_from_xy(...),
    })
    exp = Exposures(gdf)
    exp.ref_year = 2020
    exp.value_unit = "USD"
    return exp

@pytest.fixture
def synthetic_tc_hazard(synthetic_exposures) -> TropCyclone:
    """
    10-event TropCyclone built by directly populating the sparse intensity
    matrix — no IBTrACS download, no network.
    """
    from scipy.sparse import csr_matrix
    n_events, n_centroids = 10, len(synthetic_exposures.gdf)
    rng = np.random.default_rng(42)
    data = rng.uniform(20, 80, n_events * n_centroids).reshape(n_events, n_centroids)
    tc = TropCyclone()
    tc.haz_type = "TC"
    tc.intensity = csr_matrix(data)
    tc.event_id = np.arange(1, n_events + 1)
    tc.event_name = [f"SYN_{i:03d}" for i in range(n_events)]
    tc.date = np.array([
        datetime.ordinal(datetime(2010 + i, 9, 1)) for i in range(n_events)
    ])
    tc.frequency = np.full(n_events, 1.0 / n_events)
    tc.centroids = centroids_from_exposures(synthetic_exposures)
    tc.check()
    return tc

@pytest.fixture
def tmp_output_dir(tmp_path) -> Path:
    return tmp_path / "outputs"
```

| Test | Steps | Assert |
|------|-------|--------|
| `test_smoke_exposure_to_impact` | Load exposure → compute impact → persist | Run directory created; ELT non-empty; AAL > 0 |
| `test_smoke_validation_passes` | Run validation on smoke result | `report.passed == True` |
| `test_smoke_metadata_written` | Read metadata JSON | Contains all required keys |
| `test_smoke_ep_curves_readable` | Read EP Parquet | Both `"OEP"` and `"AEP"` present |

### `tests/integration/test_pipeline_e2e.py`

Gated behind `CLIMADA_DATA=1` environment variable. Skipped in CI unless
the `integration` workflow is triggered manually or nightly.

```python
pytestmark = pytest.mark.skipif(
    not os.environ.get("CLIMADA_DATA"),
    reason="requires CLIMADA_DATA env var and IBTrACS download"
)
```

| Test | Steps | Assert |
|------|-------|--------|
| `test_e2e_full_pipeline_na` | `run_pipeline.py` with a real 5-point Gulf exposure, NA basin, 2010-2015 | Run completes; AAL > 0; validation passes |
| `test_e2e_hazard_sanity` | Check hazard diagnostics from full run | Max wind plausible (10–90 m/s); >50% events have non-zero footprint |

---

## GitHub Actions — CI

### `.github/workflows/ci.yml` — runs on every push and PR to `main`

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: pip install ruff
      - run: ruff check gucm/ scripts/ tests/

  typecheck:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: pip install -e ".[dev]"
      - run: mypy gucm/

  unit-tests:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.10", "3.11", "3.12"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - run: pip install -e ".[dev]"
      - run: |
          pytest tests/unit/ tests/integration/test_pipeline_smoke.py \
            --cov=gucm --cov-report=xml --cov-report=term-missing \
            --cov-fail-under=100
      - uses: codecov/codecov-action@v4
        with:
          files: coverage.xml
        if: matrix.python-version == '3.11'
```

**Gates**:
- Linting failure → PR blocked.
- Type check failure → PR blocked.
- Any unit test or smoke test failure → PR blocked.
- Coverage below **100%** for the `gucm/` package → PR blocked.

> **100% coverage policy**: the `--cov=gucm` flag measures only the `gucm/`
> package (not scripts). Every line and branch in `gucm/` must be exercised by
> either a unit test or the smoke integration test before a PR can merge.
> Use `# pragma: no cover` only for genuinely unreachable defensive branches
> (e.g. `assert False, "unreachable"`), and require a comment explaining why.
> Scripts in `scripts/` are not included in coverage measurement — they are
> tested indirectly through the underlying `gucm` functions they call.

---

### `.github/workflows/integration.yml` — manual trigger or nightly

```yaml
name: Integration

on:
  workflow_dispatch:
  schedule:
    - cron: "0 3 * * 1"   # Monday 03:00 UTC

jobs:
  integration:
    runs-on: ubuntu-latest
    env:
      CLIMADA_DATA: "1"
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: pip install -e ".[dev]"
      - name: Download IBTrACS (lightweight year range)
        run: |
          python -c "
          from climada.hazard import TCTracks
          t = TCTracks()
          t.read_ibtracs_netcdf(basin='NA', year_range=(2010, 2015))
          t.write_hdf5('data/cache/tc_tracks_test.hdf5')
          "
      - run: pytest tests/integration/ -m integration -v
      - name: Archive run outputs
        uses: actions/upload-artifact@v4
        with:
          name: integration-run-outputs
          path: data/outputs/
          retention-days: 14
```

---

## Acceptance criteria summary (cross-reference to `docs/Implementation_Plan.md`)

| Phase | Script | Key acceptance criteria |
|-------|--------|------------------------|
| 0–1 | `00_verify_env.py` | CLIMADA imports without error; smoke test completes; `env_check.json` written |
| 3 | `01_build_exposure.py` | No missing required fields; coordinate bounds valid; exits 0 |
| 4 | `02_build_hazard_tc.py` | Hazard passes `sanity_check_hazard`; HDF5 written; max wind plausible |
| 5–6 | `03_run_impact.py` | ELT non-empty; AAL > 0; all output files written; metadata complete |
| 7 | `04_validate_baseline.py` | All six `run_validation` checks pass; exits 0 |
| 8 | `05_uncertainty.py` | AAL confidence interval computed; top-3 drivers ranked; files written |

---

## Multi-peril extensibility — how to add a new peril

The architecture is designed so that adding a second peril (e.g. Flood) requires
**no changes to existing modules**. The recipe is:

### Step 1 — Add `gucm/hazard/flood.py`

```python
from climada.hazard import Flood   # or whichever CLIMADA class applies
from gucm.hazard import registry
from gucm.hazard.base import HazardBuilder

@registry.register("FL")
class FloodHazardBuilder:
    peril_id = "FL"

    def build(self, centroids, *, source="JRC", return_periods=(10,25,100,250), **kwargs):
        # ... load flood depth rasters, compute Flood hazard object
        haz = Flood.from_raster(...)
        haz.check()
        return haz

    def sanity_check(self, hazard):
        # peril-specific checks
        ...
```

### Step 2 — Add `gucm/impact/flood_functions.py` (or extend `functions.py`)

Implement `ImpactFuncBuilder` protocol for `"FL"`, register it in the impact
function registry. Flood depth-damage curves differ structurally from TC
wind curves — separate files keep them auditable.

### Step 3 — Update `config.py`

Add `"FL"` to `SUPPORTED_PERILS` and `PERIL_IMPF_COL`.

### Step 4 — Add unit tests

`tests/unit/test_hazard_flood.py` follows the same mock-and-assert pattern as
`test_hazard_tc.py`. Add `test_hazard_base.py` conformance test for the new builder.

### Step 5 — Nothing else changes

`run_pipeline.py` automatically picks up `"FL"` via `registry.list_perils()`.
The impact engine (`engine.py`), persist layer, and validation module are
already peril-agnostic — they operate on `Hazard`, `Exposures`, `ImpactFuncSet`,
and `Impact` base types.

### Planned future perils (stubs in `gucm/hazard/`)

| Peril | Module stub | Primary data source |
|-------|------------|---------------------|
| Flood (FL) | `flood.py` | JRC/Copernicus flood depth rasters |
| Severe convective storm (SCS) | `scs.py` | ERA5 ingredient proxies |
| Wildfire (WF) | `wildfire.py` | MODIS/FWI conditioning |
| Earthquake (EQ) | `eq.py` | OpenQuake / USGS ShakeMap |

Each stub contains only the class skeleton and a `raise NotImplementedError`
in `build()`, so the registry and tests can confirm the protocol is satisfied
before implementation begins.

---

## Implementation sequence (build order)

1. `pyproject.toml` + `.gitignore` + `gucm/__init__.py` + `gucm/config.py` + `tests/unit/test_config.py`
2. `gucm/hazard/base.py` + `gucm/impact/base.py` + `gucm/hazard/registry.py`
   + `tests/unit/test_hazard_base.py` + `tests/unit/test_hazard_registry.py`
3. `gucm/exposure.py` + `tests/unit/test_exposure.py`
4. `gucm/hazard/centroids.py` + `tests/unit/test_centroids.py`
5. `gucm/hazard/tc.py` (registers `"TC"`) + `tests/unit/test_hazard_tc.py`
6. `gucm/impact/functions.py` + `tests/unit/test_impact_functions.py`
7. `gucm/impact/engine.py` + `tests/unit/test_impact_engine.py`
8. `gucm/outputs/persist.py` + `tests/unit/test_persist.py`
9. `gucm/outputs/validate.py` + `tests/unit/test_validate.py`
10. `tests/conftest.py` + `tests/integration/test_pipeline_smoke.py`
11. `.github/workflows/ci.yml` + `.github/workflows/integration.yml`
    *(CI gate closed here — all future PRs must pass)*
12. `scripts/00_verify_env.py` through `scripts/run_pipeline.py`
13. `tests/integration/test_pipeline_e2e.py`
14. `scripts/05_uncertainty.py`
15. Peril stubs: `gucm/hazard/flood.py`, `gucm/hazard/scs.py`,
    `gucm/hazard/wildfire.py`, `gucm/hazard/eq.py`
    (each raises `NotImplementedError`; registry + protocol tests pass)

Each numbered step above is a single PR. PRs 1–10 build the testable library;
PR 11 closes the CI gate; PRs 12–14 add the runnable scripts; PR 15 lays the
multi-peril scaffolding so future perils can be added one-at-a-time without
touching existing code.

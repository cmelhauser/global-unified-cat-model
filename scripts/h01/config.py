"""Frozen H01 configuration: the single source of every manifest-frozen value.

Each value here transcribes the owner-accepted H01 execution manifest
(docs/GF4_DP_01_EXECUTION_MANIFEST.md, accepted 2026-10-04 at commit
``0a47a02``). The configuration digest is the SHA-256 of
:func:`canonical_json`, the sorted-key compact JSON of :func:`as_dict`. Any
change to a value here changes the digest and is a manifest revision that
needs review before it binds; it is never an execution-time adjustment.

Polygon vertices are ``(longitude, latitude)`` pairs in degrees, WGS84
(EPSG:4326), longitudes in ``[-180, 180]``. Exclusion polygons are subtracted
from their host basin; their edges were checked against Natural Earth 1:10m
land v5.1.1 on 2026-10-04 (every edge on land except the declared strait cuts
and edges lying on the host basin's own boundary).
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass

from scripts._config import EARTH_RADIUS_M, STANDARD_GRAVITY_M_S2

CONFIG_VERSION = "H01-CONFIG-v1"

Vertex = tuple[float, float]
Ring = tuple[Vertex, ...]


@dataclass(frozen=True)
class Basin:
    """One reporting basin (or the named-unsupported ``SEP`` region)."""

    basin_id: str
    name: str
    reporting: bool
    parts: tuple[Ring, ...]
    exclusions: tuple[str, ...] = ()


@dataclass(frozen=True)
class Exclusion:
    """A marginal sea removed from its host basin, with its declared cut edges."""

    exclusion_id: str
    host_basin: str
    ring: Ring
    cut_edges: tuple[int, ...]


# Land-path divides (manifest section 3, corrected 2026-10-02). Each lies wholly
# on land, so moving a vertex along land never changes which water goes where.
NA_ENP_DIVIDE: Ring = (
    (-75.0, 0.0),
    (-76.8, 7.5),
    (-77.7, 8.5),
    (-78.3, 8.8),
    (-78.9, 9.2),
    (-79.7, 9.2),
    (-81.0, 8.4),
    (-82.8, 9.0),
    (-83.7, 9.9),
    (-85.5, 12.5),
    (-87.5, 14.5),
    (-90.5, 15.0),
    (-93.5, 17.0),
    (-97.0, 18.5),
    (-99.0, 20.0),
    (-99.0, 40.0),
)
NI_WNP_DIVIDE: Ring = (
    (100.0, 30.0),
    (99.0, 14.0),
    (98.85, 10.2),
    (98.9, 9.0),
    (100.3, 7.0),
    (101.5, 4.0),
    (103.9, 1.5),
    (104.0, 1.5),
    (104.0, 0.0),
)

BASINS: tuple[Basin, ...] = (
    Basin(
        "NA",
        "North Atlantic",
        True,
        (((20.0, 0.0), (20.0, 30.0), (-6.0, 30.0), (-6.0, 40.0), *NA_ENP_DIVIDE[::-1]),),
    ),
    Basin(
        "ENP",
        "Eastern North Pacific",
        True,
        (((-180.0, 0.0), *NA_ENP_DIVIDE, (-180.0, 40.0)),),
    ),
    Basin(
        "WNP",
        "Western North Pacific",
        True,
        (((180.0, 0.0), (180.0, 40.0), (100.0, 40.0), *NI_WNP_DIVIDE),),
    ),
    Basin(
        "NI",
        "North Indian",
        True,
        (((40.0, 0.0), *NI_WNP_DIVIDE[::-1], (40.0, 30.0)),),
        ("RED_SEA", "PERSIAN_GULF"),
    ),
    Basin(
        "SI", "South Indian", True, (((20.0, -40.0), (135.0, -40.0), (135.0, 0.0), (20.0, 0.0)),)
    ),
    Basin(
        "SP",
        "South Pacific",
        True,
        (
            ((135.0, -40.0), (180.0, -40.0), (180.0, 0.0), (135.0, 0.0)),
            ((-180.0, -40.0), (-120.0, -40.0), (-120.0, 0.0), (-180.0, 0.0)),
        ),
    ),
    Basin(
        "SA", "South Atlantic", True, (((-68.0, -40.0), (20.0, -40.0), (20.0, 0.0), (-68.0, 0.0)),)
    ),
    Basin(
        "MED",
        "Mediterranean",
        True,
        (((-6.0, 30.0), (37.0, 30.0), (37.0, 46.0), (-6.0, 46.0)),),
        ("BAY_OF_BISCAY", "BLACK_SEA_MARMARA_AZOV"),
    ),
    Basin(
        "SEP",
        "South-east Pacific (named unsupported)",
        False,
        (((-120.0, -40.0), (-68.0, -40.0), (-68.0, 0.0), (-120.0, 0.0)),),
    ),
)

EXCLUSIONS: tuple[Exclusion, ...] = (
    Exclusion(
        "RED_SEA",
        "NI",
        ((40.0, 12.6), (43.5, 12.6), (43.5, 30.0), (40.0, 30.0)),
        (0, 1, 3),
    ),
    Exclusion(
        "PERSIAN_GULF",
        "NI",
        (
            (47.0, 23.0),
            (56.0, 23.0),
            (56.0, 25.4),
            (56.2, 26.0),
            (56.3, 26.05),
            (56.3, 26.2),
            (56.3, 30.0),
            (47.0, 30.0),
        ),
        (5, 6),
    ),
    Exclusion(
        "BAY_OF_BISCAY",
        "MED",
        ((-6.0, 40.0), (0.0, 40.0), (0.0, 46.0), (-6.0, 46.0)),
        (1, 2, 3),
    ),
    Exclusion(
        "BLACK_SEA_MARMARA_AZOV",
        "MED",
        (
            (26.4, 40.0),
            (37.0, 40.0),
            (37.0, 46.0),
            (27.0, 46.0),
            (27.0, 40.8),
            (26.8, 40.55),
            (26.65, 40.45),
            (26.45, 40.3),
            (26.35, 40.25),
            (26.3, 40.175),
            (26.275, 40.15),
            (26.25, 40.1),
        ),
        (1, 2, 11),
    ),
)

REPORTING_BASIN_IDS: tuple[str, ...] = tuple(b.basin_id for b in BASINS if b.reporting)
CIRCULARITY_FLAG_BASINS: tuple[str, ...] = ("ENP", "SP")

# Calendar (manifest sections 3 and P1--P2). Months are (year, month) tuples.
STUDY_START = (1982, 1)
STUDY_END = (2024, 12)
PURGE_MONTHS = 3
SEASONS: tuple[tuple[str, tuple[int, int, int]], ...] = (
    ("DJF", (12, 1, 2)),
    ("MAM", (3, 4, 5)),
    ("JJA", (6, 7, 8)),
    ("SON", (9, 10, 11)),
)
# Development and outer folds: (fold_id, first month, last month).
E1 = ("E1", (1982, 1), (1996, 12))
T1 = ("T1", (1997, 1), (2010, 12))
T2 = ("T2", (2011, 1), (2024, 12))
OUTER_FOLDS = (T1, T2)
# P1-a inner split inside E1 (development-only check, never scored).
INNER_FIT = ((1982, 1), (1989, 9))
INNER_TUNE = ((1990, 4), (1996, 12))
EXPECTED_ELIGIBLE_SEASON_YEARS = {"DJF": 13, "MAM": 13, "JJA": 14, "SON": 14}

# Source paths (manifest section 1 and source-support rows).
PATH_OISST = "oisst-daily"
PATH_ERA5 = "era5-monthly-200/850"
PATH_MERRA2 = "merra2-monthly-200/850"
REFERENCE_WIND_PATH = PATH_ERA5
SENSITIVITY_WIND_PATH = PATH_MERRA2
MERRA2_DEPENDENT_SPAN = ((1982, 1), (2006, 3))
PRESSURE_LEVELS_HPA = (200, 850)
ERA5_FINAL_EXPVER = "0001"

# Static water definitions and guards (2026-10-03 support rules).
ERA5_WATER_LAND_SEA_MASK_BELOW = 0.5
MERRA2_WATER_FROCEAN_AT_LEAST = 0.5
ELEVATION_GUARD_M = 1000.0
INLAND_COMPONENT_MIN_AREA_KM2 = 100_000.0
# MERRA-2 marks below-ground points with fill 1e15; any fill makes a cell-month
# invalid (H01-T-SHEAR-v1 and the section 3 source-support rows).
MERRA2_BELOW_GROUND_FILL = 1.0e15

# Coverage, support, and stability (P2, P3, P7).
COVERAGE_THRESHOLD = 0.90
MIN_ELIGIBLE_SEASON_YEARS = 12
MIN_EFFECTIVE_BLOCKS = 10
TEMPORAL_TOLERANCE = 0.20
SOURCE_TOLERANCE = 0.15
CROSSWALK_TOLERANCE = 0.15

# Resampling, null, and multiplicity (P4, P5, R1).
BOOTSTRAP_REPLICATES = 10_000
PERMUTATION_REPLICATES = 10_000
INTERVAL_LEVEL = 0.95
FDR_Q = 0.05
PRIMARY_FAMILY_SIZE = 128
SEED_LABEL_TEMPLATE = "GUCM-H|H01|{kind}|v1|{basin}|{season}|{fold}"
SEED_KINDS = ("block-bootstrap", "block-permutation")
SEED_TABLE_DIGESTS = {
    "block-bootstrap": "ff7ad931ba29da6b0d74cfc8aa32eb0c39c8147b5508e14b2c85fa33b4050be6",
    "block-permutation": "ebdeac57acb9da59eab72ebe7fd9629adc54e20bf6e9dcc5020b72e2ac911373",
}

# Regime sensitivity (R2 option (b), RONI).
REGIME_THRESHOLD_C = 0.5
REGIME_MIN_CONSECUTIVE_SEASONS = 5
REGIME_MIN_REMAINING_SEASON_YEARS = 8

# Identifiers.
TRANSFORM_IDS = (
    "H01-T-OISST-D2M-v1",
    "H01-T-SHEAR-v1",
    "H01-T-RONI-PHASE-v1",
)
SERIES_TRANSFORMS = ("raw", "season-adjusted", "detrended")
PRIMARY_SERIES_TRANSFORM = "season-adjusted"
NULL_ID = "H01-NULL-BLOCKPERM-v1"
CROSSWALK_VARIANTS = ("fractional-overlap", "centroid", "full-containment")
BASELINE_CROSSWALK = "fractional-overlap"
COMPONENTS = ("U200-U850", "V200-V850")
RESULT_CLASSES = ("unsupported", "exploratory", "replicated descriptive")

# Frozen method choices (P4, P5, conventions B) and output identifiers. They are
# manifest values transcribed here so that the configuration digest binds them.
PRIMARY_MEASURE = "pearson"  # P5-a primary association measure
ROBUSTNESS_MEASURE = "spearman"  # pre-registered rank robustness measure
MEASURES = (PRIMARY_MEASURE, ROBUSTNESS_MEASURE)
MULTIPLICITY_PROCEDURE = "benjamini-yekutieli"  # P5-d, at FDR_Q over the primary family
INTERVAL_METHOD = "percentile on the Fisher z scale, back-transformed"  # P4
BIT_GENERATOR = "PCG64"  # P4 / section 4 seed scope
BOOTSTRAP_DRAW = "integers(0, n, size=(replicates, n))"  # section 4 draw shape
PERMUTATION_DRAW = "permutation(n) once per replicate, in order"  # R1
PRIMARY_FAMILY_ID = "H01-FAMILY-PRIMARY-v1"
SENSITIVITY_FAMILY_ID = "unadjusted-sensitivity"
SST_VARIABLE = "sst"
ERR_DIAGNOSTIC = "err"
MAGNITUDE_VARIABLE = "shear-magnitude"  # secondary diagnostic, never replaces a component
WIND_VARIABLES = (*COMPONENTS, MAGNITUDE_VARIABLE)
AREA_MODEL_BASELINE = "spherical"  # conventions B
AREA_MODEL_SENSITIVITY = "wgs84-ellipsoidal"  # conventions B declared sensitivity
WGS84_SEMI_MAJOR_AXIS_M = 6_378_137.0  # EPSG:7030
WGS84_INVERSE_FLATTENING = 298.257223563  # EPSG:7030

# Section 1 asset rules and collection DOIs.
OISST_FINAL_FILENAME_PATTERN = r"oisst-avhrr-v02r01\.([0-9]{8})\.nc"
MERRA2_GRANULE_FILENAME_PATTERN = r"MERRA2_([0-9]{3})\.instM_3d_asm_Np\.([0-9]{4})([0-9]{2})\.nc4"
MERRA2_STREAMS = ((1991, "100"), (2000, "200"), (2010, "300"), (2024, "400"))  # last year
MERRA2_REPROCESSED_STREAM = "401"
MERRA2_REPROCESSED_MONTHS = ((2019, 4), (2020, 9), (2021, 6), (2021, 7), (2021, 8), (2021, 9))
DOI_OISST = "10.25921/RE9P-PT57"
DOI_ERA5_PRESSURE_LEVELS_MONTHLY = "10.24381/cds.6860a573"
DOI_ERA5_SINGLE_LEVELS_MONTHLY = "10.24381/cds.f17050d7"
DOI_MERRA2_M2IMNPASM = "10.5067/2E096JV59PK7"
DOI_MERRA2_M2C0NXASM = "10.5067/ME5QX6Q5IGGU"


def as_dict() -> dict[str, object]:
    """Return every frozen value as a JSON-serializable dictionary."""
    return {
        "config_version": CONFIG_VERSION,
        "constants": {
            "earth_radius_m": EARTH_RADIUS_M,
            "standard_gravity_m_s2": STANDARD_GRAVITY_M_S2,
        },
        "basins": [asdict(b) for b in BASINS],
        "exclusions": [asdict(e) for e in EXCLUSIONS],
        "circularity_flag_basins": list(CIRCULARITY_FLAG_BASINS),
        "calendar": {
            "study_start": STUDY_START,
            "study_end": STUDY_END,
            "purge_months": PURGE_MONTHS,
            "seasons": SEASONS,
            "development": E1,
            "outer_folds": OUTER_FOLDS,
            "inner_fit": INNER_FIT,
            "inner_tune": INNER_TUNE,
            "expected_eligible_season_years": EXPECTED_ELIGIBLE_SEASON_YEARS,
        },
        "paths": {
            "oisst": PATH_OISST,
            "era5": PATH_ERA5,
            "merra2": PATH_MERRA2,
            "reference_wind": REFERENCE_WIND_PATH,
            "sensitivity_wind": SENSITIVITY_WIND_PATH,
            "merra2_dependent_span": MERRA2_DEPENDENT_SPAN,
            "pressure_levels_hpa": PRESSURE_LEVELS_HPA,
            "era5_final_expver": ERA5_FINAL_EXPVER,
        },
        "support": {
            "era5_water_land_sea_mask_below": ERA5_WATER_LAND_SEA_MASK_BELOW,
            "merra2_water_frocean_at_least": MERRA2_WATER_FROCEAN_AT_LEAST,
            "elevation_guard_m": ELEVATION_GUARD_M,
            "inland_component_min_area_km2": INLAND_COMPONENT_MIN_AREA_KM2,
            "merra2_below_ground_fill": MERRA2_BELOW_GROUND_FILL,
            "coverage_threshold": COVERAGE_THRESHOLD,
        },
        "stability": {
            "min_eligible_season_years": MIN_ELIGIBLE_SEASON_YEARS,
            "min_effective_blocks": MIN_EFFECTIVE_BLOCKS,
            "temporal_tolerance": TEMPORAL_TOLERANCE,
            "source_tolerance": SOURCE_TOLERANCE,
            "crosswalk_tolerance": CROSSWALK_TOLERANCE,
        },
        "inference": {
            "bootstrap_replicates": BOOTSTRAP_REPLICATES,
            "permutation_replicates": PERMUTATION_REPLICATES,
            "interval_level": INTERVAL_LEVEL,
            "fdr_q": FDR_Q,
            "primary_family_size": PRIMARY_FAMILY_SIZE,
            "seed_label_template": SEED_LABEL_TEMPLATE,
            "seed_kinds": SEED_KINDS,
            "seed_table_digests": SEED_TABLE_DIGESTS,
            "null_id": NULL_ID,
        },
        "regime": {
            "threshold_c": REGIME_THRESHOLD_C,
            "min_consecutive_seasons": REGIME_MIN_CONSECUTIVE_SEASONS,
            "min_remaining_season_years": REGIME_MIN_REMAINING_SEASON_YEARS,
        },
        "methods": {
            "primary_measure": PRIMARY_MEASURE,
            "robustness_measure": ROBUSTNESS_MEASURE,
            "measures": MEASURES,
            "multiplicity_procedure": MULTIPLICITY_PROCEDURE,
            "interval_method": INTERVAL_METHOD,
            "bit_generator": BIT_GENERATOR,
            "bootstrap_draw": BOOTSTRAP_DRAW,
            "permutation_draw": PERMUTATION_DRAW,
            "area_model_baseline": AREA_MODEL_BASELINE,
            "area_model_sensitivity": AREA_MODEL_SENSITIVITY,
            "wgs84_semi_major_axis_m": WGS84_SEMI_MAJOR_AXIS_M,
            "wgs84_inverse_flattening": WGS84_INVERSE_FLATTENING,
        },
        "assets": {
            "oisst_final_filename_pattern": OISST_FINAL_FILENAME_PATTERN,
            "merra2_granule_filename_pattern": MERRA2_GRANULE_FILENAME_PATTERN,
            "merra2_streams": MERRA2_STREAMS,
            "merra2_reprocessed_stream": MERRA2_REPROCESSED_STREAM,
            "merra2_reprocessed_months": MERRA2_REPROCESSED_MONTHS,
            "dois": {
                "oisst": DOI_OISST,
                "era5_pressure_levels_monthly": DOI_ERA5_PRESSURE_LEVELS_MONTHLY,
                "era5_single_levels_monthly": DOI_ERA5_SINGLE_LEVELS_MONTHLY,
                "merra2_m2imnpasm": DOI_MERRA2_M2IMNPASM,
                "merra2_m2c0nxasm": DOI_MERRA2_M2C0NXASM,
            },
        },
        "identifiers": {
            "primary_family_id": PRIMARY_FAMILY_ID,
            "sensitivity_family_id": SENSITIVITY_FAMILY_ID,
            "sst_variable": SST_VARIABLE,
            "err_diagnostic": ERR_DIAGNOSTIC,
            "wind_variables": WIND_VARIABLES,
            "transform_ids": TRANSFORM_IDS,
            "series_transforms": SERIES_TRANSFORMS,
            "primary_series_transform": PRIMARY_SERIES_TRANSFORM,
            "crosswalk_variants": CROSSWALK_VARIANTS,
            "baseline_crosswalk": BASELINE_CROSSWALK,
            "components": COMPONENTS,
            "result_classes": RESULT_CLASSES,
        },
    }


def canonical_json() -> str:
    """Return the canonical (sorted-key, compact) JSON of :func:`as_dict`."""
    return json.dumps(as_dict(), sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def configuration_digest() -> str:
    """Return the SHA-256 configuration digest recorded at the Stage A gate."""
    return hashlib.sha256(canonical_json().encode("utf-8")).hexdigest()


def seed_label(kind: str, basin: str, season: str, fold: str) -> str:
    """Return the stratum label from which a PCG64 seed is derived."""
    if kind not in SEED_KINDS:
        raise ValueError(f"unknown seed kind: {kind}")
    return SEED_LABEL_TEMPLATE.format(kind=kind, basin=basin, season=season, fold=fold)


def stratum_seed(kind: str, basin: str, season: str, fold: str) -> int:
    """Return the 128-bit seed: the first 32 hex digits of SHA-256(label)."""
    label = seed_label(kind, basin, season, fold)
    return int(hashlib.sha256(label.encode("utf-8")).hexdigest()[:32], 16)


def seed_table(kind: str) -> str:
    """Return the 64-line seed table whose SHA-256 the manifest records."""
    lines = [
        f"{basin},{season},{fold},{stratum_seed(kind, basin, season, fold):032x}\n"
        for basin in REPORTING_BASIN_IDS
        for season, _ in SEASONS
        for fold, _, _ in OUTER_FOLDS
    ]
    return "".join(lines)


def verify_seed_tables() -> None:
    """Raise if either seed table no longer matches its manifest digest."""
    for kind, expected in SEED_TABLE_DIGESTS.items():
        actual = hashlib.sha256(seed_table(kind).encode("utf-8")).hexdigest()
        if actual != expected:
            raise RuntimeError(f"{kind} seed table digest drifted: {actual}")

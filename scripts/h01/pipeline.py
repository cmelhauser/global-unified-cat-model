"""H01 Stage A pipeline: the frozen analysis as a pure composition (no I/O).

Wires the merged Stage A modules in the design-lock operator order (adopted
unchanged, with transform placement `E-a`; the manifest's steps 1--7 are
numbered 1--10 here) of the accepted H01 execution manifest
(docs/GF4_DP_01_EXECUTION_MANIFEST.md, sections 3 and 4):

1. static support per path: the native water set (rule 2) and the sparse
   weights of every reporting basin under every crosswalk variant (rules 1,
   3--5), with the dropped inland components; the baseline crosswalk also
   under the declared WGS84 ellipsoidal-area sensitivity (conventions `B`);
2. basin-month series at native support: OISST daily-to-monthly
   (``H01-T-OISST-D2M-v1``, `D1`, `D-e1`) and wind shear (``H01-T-SHEAR-v1``),
   with the coverage denominator, valid area and count, and the
   excluded-support reasons (rule 6, the ledger coverage diagnostic); a month
   below ``COVERAGE_THRESHOLD`` is abstained (R4 rule 3); the `C3` cross-path
   valid-area spread per basin x month, reported with every stratum;
3. development-only series transforms per outer fold (R4 mapping), kept as
   fold-specific manifest objects;
4. strata (basin x season x outer fold) on eligible complete season-years
   (`P2-c`, `P3-a`);
5. every stratum x path x transform x measure x crosswalk x variable result:
   estimate, `P4` interval, and R1 p-value, each from a fresh generator built
   from the stratum's seed (common random numbers);
6. `P5-d` Benjamini--Yekutieli over the 128-test primary family;
7. the R2(b) regime check of every supported primary fold;
8. the `P7` class of every primary stratum;
9. the `P1-a` inner-split development diagnostic (never scored);
10. the WGS84 ellipsoidal-area sensitivity of the primary family (conventions
    `B`): an unadjusted sensitivity that never enters BY or a class.

Nothing here reads a file: inputs are in-memory records as the readers return
them. :func:`run_pipeline` composes the whole run from in-memory streams. The
Stage D runner (``scripts.h01.runner``) uses the same steps in three parts, so
that a run can resume month by month (section 4 resource bounds): step 1 path
by path (:func:`reanalysis_static`, which Stage B freezes in the ledger, and
:func:`oisst_static`, which :func:`static_support` combines),
:func:`month_support` (step 2, one study month on every path), and
:func:`analyze` (steps 3--10 on the basin-month records).
Completeness is a stop: a missing, repeated, or out-of-order day or month
raises ``ValueError``, and nothing is filled or skipped.
"""

from __future__ import annotations

import itertools
import math
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass, fields, is_dataclass, replace
from datetime import date, timedelta
from typing import Any

import numpy as np
from numpy.typing import ArrayLike, NDArray

from scripts.h01 import config
from scripts.h01.classify import (
    FLAG_CIRCULARITY,
    FLAG_CONTEXT_ONLY,
    FLAG_MERRA2_DEPENDENT_SPAN,
    MERRA2_DEPENDENT_FOLDS,
    SENSITIVITY_CROSSWALKS,
    ClassifiedResult,
    FoldEvidence,
    SensitivityEstimate,
    classify_stratum,
    support_reasons,
)
from scripts.h01.geometry import (
    BASELINE_AREA_MODEL,
    WGS84_ELLIPSOIDAL,
    BasinWeights,
    DroppedComponent,
    RegularGrid,
    basin_weights,
)
from scripts.h01.inference import (
    MONTHS_PER_BLOCK,
    BootstrapResult,
    PermutationResult,
    benjamini_yekutieli,
    bootstrap_interval,
    pearson,
    permutation_pvalue,
    spearman,
    stratum_generator,
)
from scripts.h01.readers import OisstDay, WindMonth
from scripts.h01.regime import RegimeOutcome, classify_episodes, regime_check, season_year_phase
from scripts.h01.support import OisstWaterAccumulator, era5_water_mask, merra2_water_mask
from scripts.h01.temporal import (
    Month,
    Window,
    add_months,
    calendar_season_years,
    days_in_month,
    development_window,
    eligible_season_years,
    in_window,
    inner_split,
    month_range,
    season_months,
    verify_calendar_counts,
)
from scripts.h01.transforms import (
    EXCLUDED_WIND_MISSING,
    OisstMonthAccumulator,
    SeriesTransform,
    abstain_below_coverage,
    apply_series_transform,
    basin_month_mean,
    coverage_supported,
    fit_series_transform,
    shear,
)

FloatArray = NDArray[np.float64]
BoolArray = NDArray[np.bool_]
Estimator = Callable[[FloatArray, FloatArray], float]
OisstFactory = Callable[[], Iterable[OisstDay]]
# (lats, lons, field, surface geopotential) as read_era5_invariants and
# read_merra2_constants return them.
StaticFields = tuple[ArrayLike, ArrayLike, ArrayLike, ArrayLike]
SeriesKey = tuple[str, str, str, str]  # path, basin, crosswalk variant, variable
WeightKey = tuple[str, str, str]  # basin, crosswalk variant, area model
StratumKey = tuple[str, str, str, str, str]  # basin, season, fold, crosswalk variant, area model
# basin, season, fold, wind path, crosswalk variant, variable, series transform, measure
ResultKey = tuple[str, str, str, str, str, str, str, str]

OISST_TRANSFORM_ID, SHEAR_TRANSFORM_ID, RONI_PHASE_TRANSFORM_ID = config.TRANSFORM_IDS
DATA_TRANSFORM_IDS: tuple[str, ...] = (OISST_TRANSFORM_ID, SHEAR_TRANSFORM_ID)
BOOTSTRAP_SEED_KIND, PERMUTATION_SEED_KIND = config.SEED_KINDS

# Output identifiers and measure names, bound by the configuration digest.
PRIMARY_FAMILY_ID = config.PRIMARY_FAMILY_ID
SENSITIVITY_FAMILY_ID = config.SENSITIVITY_FAMILY_ID
SST_VARIABLE = config.SST_VARIABLE
ERR_DIAGNOSTIC = config.ERR_DIAGNOSTIC
MAGNITUDE_VARIABLE = config.MAGNITUDE_VARIABLE  # the secondary |(dU, dV)| diagnostic
WIND_VARIABLES: tuple[str, ...] = config.WIND_VARIABLES
WIND_PATHS: tuple[str, ...] = (config.REFERENCE_WIND_PATH, config.SENSITIVITY_WIND_PATH)
PEARSON = config.PRIMARY_MEASURE
SPEARMAN = config.ROBUSTNESS_MEASURE
MEASURES: tuple[tuple[str, Estimator], ...] = ((PEARSON, pearson), (SPEARMAN, spearman))

PATHS: tuple[str, ...] = (config.PATH_OISST, *WIND_PATHS)
# Conventions `B`: the declared WGS84 ellipsoidal-area sensitivity. It varies the
# area model alone, one axis away from the primary family: the baseline crosswalk
# on the same water sets, with ellipsoidal weights.
AREA_SENSITIVITY_MODEL = WGS84_ELLIPSOIDAL
WEIGHT_SETS: tuple[tuple[str, str], ...] = (
    *((variant, BASELINE_AREA_MODEL) for variant in config.CROSSWALK_VARIANTS),
    (config.BASELINE_CROSSWALK, AREA_SENSITIVITY_MODEL),
)

SEASON_IDS: tuple[str, ...] = tuple(season_id for season_id, _ in config.SEASONS)
FOLD_IDS: tuple[str, ...] = tuple(fold_id for fold_id, _, _ in config.OUTER_FOLDS)
STUDY_MONTHS: tuple[Month, ...] = tuple(month_range(config.STUDY_START, config.STUDY_END))
_DETRENDED = config.SERIES_TRANSFORMS[2]
_MIN_TREND_POINTS = 2  # an OLS line needs two points (fit_series_transform)


def study_days() -> tuple[date, date]:
    """Return the first and last day of the frozen study period."""
    (first_year, first_month), (last_year, last_month) = config.STUDY_START, config.STUDY_END
    last_day = days_in_month(config.STUDY_END)
    return date(first_year, first_month, 1), date(last_year, last_month, last_day)


# --- Output records ------------------------------------------------------------


@dataclass(frozen=True)
class BasinSupport:
    """One path's static water set for one basin and crosswalk variant (rules 3--5).

    ``dropped_components`` lists the rule 3 inland and isolated water
    components; it is the same for every variant of a path and basin.
    """

    path: str
    basin_id: str
    crosswalk_variant: str
    area_model: str
    n_cells: int
    water_area_m2: float
    dropped_components: tuple[DroppedComponent, ...]


@dataclass(frozen=True)
class ExcludedSupport:
    """Static water weight a basin-month loses to one reason (rule 6).

    Reasons are not exclusive (a cell-month with ice and a missing ``sst`` day
    counts under both), so the excluded areas need not sum to the invalid area.
    """

    reason: str
    area_m2: float
    n_cells: int


@dataclass(frozen=True)
class SupportMonth:
    """One path x basin x variant x area model x month: the coverage diagnostic.

    ``coverage`` is the valid share of the static water weight (rule 6):
    ``valid_area_m2 / water_area_m2``, over ``n_valid_cells`` of the
    ``n_static_cells`` static water cells. The month is ``supported`` at or
    above ``COVERAGE_THRESHOLD`` and abstained below it (R4 rule 3).
    ``excluded`` lists every excluded-support reason of the path, with the
    weight and cell count it removes (zero when it removes none). ``means`` are
    the unabstained weighted means; ``diagnostics`` holds the OISST ``err``
    mean (`D-e1`), never used in a rule. The wind components and magnitude
    share one validity mask (``H01-T-SHEAR-v1``), so a wind month has one
    coverage.
    """

    path: str
    basin_id: str
    crosswalk_variant: str
    area_model: str
    month: Month
    coverage: float
    supported: bool
    water_area_m2: float
    n_static_cells: int
    valid_area_m2: float
    n_valid_cells: int
    excluded: tuple[ExcludedSupport, ...]
    means: tuple[tuple[str, float], ...]
    diagnostics: tuple[tuple[str, float], ...]


@dataclass(frozen=True)
class SpreadMonth:
    """The `C3` cross-path valid-area spread of one basin x variant x area model x month.

    ``valid_area_m2`` and ``coverage`` give each path's value (OISST, ERA5,
    MERRA-2, in that order); each spread is the largest minus the smallest of
    the three. Reported only: `C3` attaches no abstention to the spread.
    """

    basin_id: str
    crosswalk_variant: str
    area_model: str
    month: Month
    valid_area_m2: tuple[tuple[str, float], ...]
    coverage: tuple[tuple[str, float], ...]
    valid_area_spread_m2: float
    coverage_spread: float


@dataclass(frozen=True)
class FittedTransform:
    """A fold-specific series transform (R4 mapping; design-lock section 3).

    ``transform`` is ``None`` only for a ``detrended`` fit with fewer than two
    finite development values: it cannot be fitted, and its series is NaN.
    ``values`` is the transformed series over every study month, kept apart
    from the raw basin-month means (design-lock step 6). ``area_model`` names
    the weights the series was summarized with (conventions `B`).
    """

    path: str
    basin_id: str
    crosswalk_variant: str
    area_model: str
    variable: str
    fold_id: str
    kind: str
    transform: SeriesTransform | None
    values: tuple[float, ...]


@dataclass(frozen=True)
class Association:
    """One result's estimate, `P4` interval, and R1 p-value.

    The interval and p-value are computed only when the counts reach the
    ``P7`` floors and the estimate is finite; otherwise they are NaN. The
    fold is supported when ``unsupported_reasons`` (``support_reasons``) is
    empty: enough eligible season-years and effective blocks, and a finite
    estimate, interval, and p-value.
    """

    estimate: float
    lower: float
    upper: float
    pvalue: float
    bootstrap: BootstrapResult | None
    permutation: PermutationResult | None
    supported: bool
    unsupported_reasons: tuple[str, ...]


@dataclass(frozen=True)
class AssociationResult:
    """One stratum x path x transform x measure x crosswalk x variable result.

    Primary results (``PRIMARY_FAMILY_ID``) carry their BY decision and their
    stratum's ``P7`` class, reasons, and qualifiers; every other result,
    including the WGS84 ellipsoidal-area sensitivity (``area_model``), is an
    unadjusted predeclared sensitivity that never upgrades a class (`P5`).
    The lag-1 autocorrelations of the season-year block means, over the
    ``lag1_pairs`` pairs of consecutive eligible season-years, are the `P3`
    diagnostic, reported beside the effective-block count and never used. The
    largest `C3` cross-path valid-area and coverage spreads over the stratum's
    calendar months (its scoring season-years) are reported with every result.
    """

    ledger_version: str
    configuration_digest: str
    basin_id: str
    season: str
    fold_id: str
    sst_path: str
    path: str
    variable: str
    series_transform: str
    transform_ids: tuple[str, ...]
    measure: str
    null_id: str
    family_id: str
    crosswalk_variant: str
    area_model: str
    eligible_season_years: tuple[int, ...]
    effective_blocks: int
    estimate: float
    lower: float
    upper: float
    interval_level: float
    pvalue: float
    bootstrap_replicates: int | None
    permutation_replicates: int | None
    n_degenerate_bootstrap: int | None
    n_degenerate_permutation: int | None
    lag1_autocorrelation_sst: float
    lag1_autocorrelation_wind: float
    lag1_pairs: int
    valid_area_spread_max_m2: float
    coverage_spread_max: float
    supported: bool
    unsupported_reasons: tuple[str, ...]
    by_rejected: bool | None
    result_class: str | None
    class_reasons: tuple[str, ...]
    qualifiers: tuple[str, ...]
    flags: tuple[str, ...]


@dataclass(frozen=True)
class RegimeRecord:
    """The R2(b) check of one supported primary fold (``H01-T-RONI-PHASE-v1`` labels)."""

    basin_id: str
    season: str
    component: str
    fold_id: str
    transform_id: str
    season_years: tuple[int, ...]
    block_phases: tuple[str, ...]
    outcome: RegimeOutcome
    downgrade: bool
    qualifier: str | None
    flags: tuple[str, ...]


@dataclass(frozen=True)
class InnerSplitDiagnostic:
    """`P1-a` development-only check of one primary stratum; never scored.

    Season-adjusted transforms are fitted on the inner fit window and the
    Pearson estimate is taken on the inner tune season-years that are
    supported for both series. It cannot affect any class.
    """

    basin_id: str
    season: str
    component: str
    fit_window: Window
    tune_window: Window
    season_years: tuple[int, ...]
    estimate: float


@dataclass(frozen=True)
class PipelineResult:
    """Everything one H01 run produces, in a fixed order."""

    ledger_version: str
    configuration_digest: str
    bootstrap_replicates: int
    permutation_replicates: int
    support: tuple[BasinSupport, ...]
    support_months: tuple[SupportMonth, ...]
    support_spread: tuple[SpreadMonth, ...]
    transforms: tuple[FittedTransform, ...]
    results: tuple[AssociationResult, ...]
    regimes: tuple[RegimeRecord, ...]
    classifications: tuple[ClassifiedResult, ...]
    inner_split: tuple[InnerSplitDiagnostic, ...]

    @property
    def primary_results(self) -> tuple[AssociationResult, ...]:
        """The 128 results of the `P5` primary family."""
        return tuple(r for r in self.results if r.family_id == PRIMARY_FAMILY_ID)

    def to_records(self) -> dict[str, list[dict[str, object]]]:
        """Return plain JSON data: tuples become lists, undefined numbers ``None``."""
        run = {
            "config_version": config.CONFIG_VERSION,
            "ledger_version": self.ledger_version,
            "configuration_digest": self.configuration_digest,
            "bootstrap_replicates": self.bootstrap_replicates,
            "permutation_replicates": self.permutation_replicates,
        }
        groups: dict[str, tuple[Any, ...]] = {
            "support": self.support,
            "support_months": self.support_months,
            "support_spread": self.support_spread,
            "transforms": self.transforms,
            "results": self.results,
            "regimes": self.regimes,
            "classifications": self.classifications,
            "inner_split": self.inner_split,
        }
        records: dict[str, list[dict[str, object]]] = {"run": [run]}
        for name, items in groups.items():
            records[name] = [plain_record(item) for item in items]
        return records


def _plain(value: object) -> object:
    """Plain JSON data: NaN/inf become ``None``, tuples lists, dataclasses dicts."""
    if isinstance(value, float):
        return value if math.isfinite(value) else None
    if isinstance(value, tuple):
        return [_plain(item) for item in value]
    if is_dataclass(value) and not isinstance(value, type):
        return {f.name: _plain(getattr(value, f.name)) for f in fields(value)}
    return value


def plain_record(item: Any) -> dict[str, object]:
    """One output dataclass as a plain dict: NaN/inf become ``None``, tuples lists."""
    return {f.name: _plain(getattr(item, f.name)) for f in fields(item)}


# --- Input streams ---------------------------------------------------------------


def _require_grid(lats: ArrayLike, lons: ArrayLike, grid: RegularGrid, what: str) -> None:
    same = np.array_equal(np.asarray(lats, dtype=np.float64), grid.lats) and np.array_equal(
        np.asarray(lons, dtype=np.float64), grid.lons
    )
    if not same:
        raise ValueError(f"{what}: coordinates differ from the path's static grid")


def _oisst_days(factory: OisstFactory, which: str) -> Iterator[OisstDay]:
    """Yield every study day exactly once, in order, or raise (completeness is a stop)."""
    first, last = study_days()
    n_days = (last - first).days + 1
    count = 0
    for count, record in enumerate(factory(), start=1):
        expected = first + timedelta(days=count - 1)
        if count > n_days or record.day != expected:
            raise ValueError(
                f"OISST {which}: item {count} is {record.day!r}; expected {expected} "
                f"(every day {first} -- {last} exactly once, in order)"
            )
        yield record
    if count != n_days:
        raise ValueError(f"OISST {which}: {count} days for the {n_days}-day study period")


def wind_months(path: str, winds: Iterable[WindMonth]) -> Iterator[tuple[Month, WindMonth]]:
    """Yield every study month exactly once, in order, or raise (completeness is a stop)."""
    count = 0
    for count, record in enumerate(winds, start=1):
        if count > len(STUDY_MONTHS) or record.month != STUDY_MONTHS[count - 1]:
            raise ValueError(
                f"{path}: item {count} is month {record.month!r}; every month "
                f"{STUDY_MONTHS[0]} -- {STUDY_MONTHS[-1]} is required exactly once, in order"
            )
        yield STUDY_MONTHS[count - 1], record
    if count != len(STUDY_MONTHS):
        raise ValueError(f"{path}: {count} months for the {len(STUDY_MONTHS)}-month study period")


# --- Static support (rules 1--5) -----------------------------------------------------


def _path_weights(path: str, grid: RegularGrid, water: BoolArray) -> dict[WeightKey, BasinWeights]:
    """Sparse weights for every reporting basin x weight set (:data:`WEIGHT_SETS`) on one path.

    Every crosswalk variant under the spherical baseline area, and the
    baseline crosswalk under the WGS84 ellipsoidal sensitivity (same cells).
    """
    weights: dict[WeightKey, BasinWeights] = {}
    for basin_id in config.REPORTING_BASIN_IDS:
        for variant, area_model in WEIGHT_SETS:
            basin = basin_weights(grid, basin_id, water, variant, area_model)
            if not basin.weights_m2.size:
                raise ValueError(
                    f"{path}: basin {basin_id} has no static water cells under the "
                    f"{variant} crosswalk"
                )
            weights[(basin_id, variant, area_model)] = basin
    return weights


def _basin_support(path: str, weights: Mapping[WeightKey, BasinWeights]) -> list[BasinSupport]:
    return [
        BasinSupport(
            path=path,
            basin_id=basin_id,
            crosswalk_variant=variant,
            area_model=area_model,
            n_cells=int(basin.weights_m2.size),
            water_area_m2=float(basin.weights_m2.sum()),
            dropped_components=basin.dropped_components,
        )
        for (basin_id, variant, area_model), basin in weights.items()
    ]


def _sparse(basin: BasinWeights) -> tuple[ArrayLike, ArrayLike, ArrayLike]:
    return basin.rows, basin.cols, basin.weights_m2


@dataclass(frozen=True, eq=False)
class PathStatic:
    """Step 1 on one path: native grid, static water set, and sparse basin weights.

    ``weights`` holds the path's :data:`WEIGHT_SETS` weights per reporting
    basin (rules 1--5). Membership rule 7 freezes these with the ledger digest.
    """

    path: str
    grid: RegularGrid
    water: BoolArray
    weights: Mapping[WeightKey, BasinWeights]

    @property
    def records(self) -> tuple[BasinSupport, ...]:
        """The path's support records, basin by basin and weight set by weight set."""
        return tuple(_basin_support(self.path, self.weights))


@dataclass(frozen=True, eq=False)
class StaticSupport:
    """Step 1 on every path: native grid, static water set, and sparse basin weights.

    Each mapping is keyed by path (:data:`PATHS`); ``weights`` holds a path's
    :data:`WEIGHT_SETS` weights per reporting basin (rules 1--5).
    """

    grids: Mapping[str, RegularGrid]
    water: Mapping[str, BoolArray]
    weights: Mapping[str, Mapping[WeightKey, BasinWeights]]

    @classmethod
    def from_paths(cls, parts: Mapping[str, PathStatic]) -> StaticSupport:
        """The static support of every path in :data:`PATHS`, from one part per path."""
        return cls(
            {path: parts[path].grid for path in PATHS},
            {path: parts[path].water for path in PATHS},
            {path: parts[path].weights for path in PATHS},
        )

    def path(self, path: str) -> PathStatic:
        """One path's part of the static support."""
        return PathStatic(path, self.grids[path], self.water[path], self.weights[path])

    @property
    def records(self) -> tuple[BasinSupport, ...]:
        """The support records, ordered OISST, ERA5, MERRA-2."""
        return tuple(itertools.chain.from_iterable(self.path(p).records for p in PATHS))


_REANALYSIS_WATER_MASKS: dict[str, Callable[[ArrayLike, ArrayLike], BoolArray]] = {
    config.PATH_ERA5: era5_water_mask,
    config.PATH_MERRA2: merra2_water_mask,
}


def reanalysis_static(path: str, static_fields: StaticFields) -> PathStatic:
    """Step 1 on one reanalysis path, from its static fields alone (R5 Stage B).

    The water set applies the rule 2 elevation guard to the surface
    geopotential (ERA5) or ``PHIS`` (MERRA-2). Stage B freezes this part in the
    ledger; Stage D recomputes it and stops unless it equals the frozen one.
    """
    if path not in _REANALYSIS_WATER_MASKS:
        raise ValueError(f"{path!r} is not a reanalysis path")
    lats, lons, field, height = static_fields
    grid = RegularGrid.from_centers(lats, lons)
    water = _REANALYSIS_WATER_MASKS[path](field, height)
    return PathStatic(path, grid, water, _path_weights(path, grid, water))


def oisst_static(oisst_days: OisstFactory) -> PathStatic:
    """Step 1 on the OISST path: its water set needs every study day (pass 1)."""
    grid, water = _oisst_static(oisst_days)
    return PathStatic(config.PATH_OISST, grid, water, _path_weights(config.PATH_OISST, grid, water))


def static_support(
    oisst_days: OisstFactory, era5_invariants: StaticFields, merra2_constants: StaticFields
) -> StaticSupport:
    """Step 1: every path's static water set and basin weights (rules 1--5).

    The OISST water set needs every study day (pass 1 of ``oisst_days``); the
    reanalysis water sets come from their static fields (:func:`reanalysis_static`).
    """
    return StaticSupport.from_paths(
        {
            config.PATH_OISST: oisst_static(oisst_days),
            config.PATH_ERA5: reanalysis_static(config.PATH_ERA5, era5_invariants),
            config.PATH_MERRA2: reanalysis_static(config.PATH_MERRA2, merra2_constants),
        }
    )


# --- Basin-month series (rule 6, R4 rule 3) --------------------------------------------


def _summary(
    path: str,
    key: WeightKey,
    basin: BasinWeights,
    month: Month,
    fields: Sequence[tuple[str, FloatArray]],
    diagnostics: Sequence[tuple[str, FloatArray]],
    exclusions: Sequence[tuple[str, BoolArray]],
) -> SupportMonth:
    """One basin-month: weighted means, coverage, valid area and count, exclusions (rule 6).

    The fields share one validity mask, so the first field's coverage is the
    month's coverage and its finite cells are the valid cells.
    """
    weights = _sparse(basin)
    summaries = [basin_month_mean(field, weights) for _, field in fields]
    coverage = summaries[0][1]
    area = basin.weights_m2
    valid = np.isfinite(fields[0][1][basin.rows, basin.cols])
    excluded = []
    for reason, mask in exclusions:
        hit = mask[basin.rows, basin.cols]
        excluded.append(ExcludedSupport(reason, float(area[hit].sum()), int(hit.sum())))
    basin_id, variant, area_model = key
    return SupportMonth(
        path=path,
        basin_id=basin_id,
        crosswalk_variant=variant,
        area_model=area_model,
        month=month,
        coverage=coverage,
        supported=coverage_supported(coverage),
        water_area_m2=float(area.sum()),
        n_static_cells=int(area.size),
        valid_area_m2=float(area[valid].sum()),
        n_valid_cells=int(valid.sum()),
        excluded=tuple(excluded),
        means=tuple((name, mean) for (name, _), (mean, _) in zip(fields, summaries)),
        diagnostics=tuple(
            (name, basin_month_mean(field, weights)[0]) for name, field in diagnostics
        ),
    )


def _wind_rows(
    path: str, month: Month, record: WindMonth, static: StaticSupport
) -> list[SupportMonth]:
    """``H01-T-SHEAR-v1`` per native cell-month, then one month's basin summaries.

    A wind cell-month is excluded when any level of either component is
    missing or a fill value (the readers give both as NaN).
    """
    grid = static.grids[path]
    _require_grid(record.lats, record.lons, grid, f"{path} {month}")
    du, dv, magnitude = shear(record.u200, record.u850, record.v200, record.v850)
    if du.shape != grid.shape:
        raise ValueError(f"{path} {month}: wind fields {du.shape} on a {grid.shape} grid")
    fields = tuple(zip(WIND_VARIABLES, (du, dv, magnitude)))
    exclusions = ((EXCLUDED_WIND_MISSING, ~np.isfinite(du)),)
    return [
        _summary(path, key, basin, month, fields, (), exclusions)
        for key, basin in static.weights[path].items()
    ]


def _wind_support(
    path: str, winds: Iterable[WindMonth], static: StaticSupport
) -> list[SupportMonth]:
    """Every study month of one reanalysis path, in order (:func:`wind_months`)."""
    rows: list[SupportMonth] = []
    for month, record in wind_months(path, winds):
        rows += _wind_rows(path, month, record, static)
    return rows


def _oisst_static(factory: OisstFactory) -> tuple[RegularGrid, BoolArray]:
    """Pass 1: the OISST water set, ``sst`` defined on at least one study day."""
    days = _oisst_days(factory, "pass 1")
    first = next(days)
    grid = RegularGrid.from_centers(first.lats, first.lons)
    water = OisstWaterAccumulator(grid.shape)
    for record in itertools.chain((first,), days):
        _require_grid(record.lats, record.lons, grid, f"OISST {record.day}")
        water.add_day(record.sst)
    return grid, water.mask()


def _oisst_rows(
    month: Month, accumulator: OisstMonthAccumulator, static: StaticSupport
) -> list[SupportMonth]:
    """``H01-T-OISST-D2M-v1`` for one complete month, then its basin summaries.

    A cell-month is excluded for `D1` ice, a non-finite ``sst`` day, or an
    incomplete month (which the completeness stops rule out).
    """
    sst_mean, err_mean = accumulator.finalize()
    fields = ((SST_VARIABLE, sst_mean),)
    diagnostics = ((ERR_DIAGNOSTIC, err_mean),)
    exclusions = accumulator.exclusions()
    return [
        _summary(config.PATH_OISST, key, basin, month, fields, diagnostics, exclusions)
        for key, basin in static.weights[config.PATH_OISST].items()
    ]


def _oisst_support(factory: OisstFactory, static: StaticSupport) -> list[SupportMonth]:
    """Pass 2: every study month of OISST, in order.

    The water set is rebuilt alongside; a factory whose second pass defines
    ``sst`` on different cells is a stop.
    """
    grid = static.grids[config.PATH_OISST]
    rows: list[SupportMonth] = []
    check = OisstWaterAccumulator(grid.shape)
    month = config.STUDY_START
    accumulator = OisstMonthAccumulator(month, grid.shape)
    for record in _oisst_days(factory, "pass 2"):
        _require_grid(record.lats, record.lons, grid, f"OISST {record.day}")
        check.add_day(record.sst)
        accumulator.add_day(record.day, record.sst, record.err, record.ice)
        if accumulator.days_added == days_in_month(month):
            rows += _oisst_rows(month, accumulator, static)
            month = add_months(month, 1)
            accumulator = OisstMonthAccumulator(month, grid.shape)
    if not np.array_equal(check.mask(), static.water[config.PATH_OISST]):
        raise ValueError("OISST factory changed between passes: the defined-sst cells differ")
    return rows


def month_support(
    static: StaticSupport,
    month: Month,
    oisst_days: Iterable[OisstDay],
    era5: WindMonth,
    merra2: WindMonth,
) -> tuple[SupportMonth, ...]:
    """Step 2 for one study month on every path: the Stage D resume unit (section 4).

    ``oisst_days`` must yield every day of ``month`` once, in order, and each
    wind record must hold ``month``; anything else is a stop. The rows equal
    the rows :func:`run_pipeline` computes for that month, ordered OISST, ERA5,
    MERRA-2.
    """
    if month not in STUDY_MONTHS:
        raise ValueError(f"{month!r} is not a study month")
    grid = static.grids[config.PATH_OISST]
    accumulator = OisstMonthAccumulator(month, grid.shape)
    first, n_days = date(*month, 1), days_in_month(month)
    count = 0
    for count, record in enumerate(oisst_days, start=1):
        expected = first + timedelta(days=count - 1)
        if count > n_days or record.day != expected:
            raise ValueError(
                f"OISST {month}: item {count} is {record.day!r}; expected {expected} "
                "(every day of the month exactly once, in order)"
            )
        _require_grid(record.lats, record.lons, grid, f"OISST {record.day}")
        accumulator.add_day(record.day, record.sst, record.err, record.ice)
    if count != n_days:
        raise ValueError(f"OISST {month}: {count} days for a {n_days}-day month")
    rows = _oisst_rows(month, accumulator, static)
    for path, wind in ((config.PATH_ERA5, era5), (config.PATH_MERRA2, merra2)):
        if wind.month != month:
            raise ValueError(f"{path}: the record holds month {wind.month!r}, not {month!r}")
        rows += _wind_rows(path, month, wind, static)
    return tuple(rows)


def _index_support(
    rows: Iterable[SupportMonth], area_model: str
) -> tuple[dict[tuple[str, str, str], dict[Month, bool]], dict[SeriesKey, dict[Month, float]]]:
    """Month support per (path, basin, variant) and the abstained series per variable.

    Only the rows of ``area_model`` are indexed.
    """
    supported: dict[tuple[str, str, str], dict[Month, bool]] = {}
    series: dict[SeriesKey, dict[Month, float]] = {}
    for row in rows:
        if row.area_model != area_model:
            continue
        key = (row.path, row.basin_id, row.crosswalk_variant)
        supported.setdefault(key, {})[row.month] = row.supported
        for variable, mean in row.means:
            abstained = abstain_below_coverage(mean, row.coverage)
            series.setdefault((*key, variable), {})[row.month] = abstained
    return supported, series


def _spreads(rows: Iterable[SupportMonth]) -> list[SpreadMonth]:
    """`C3`: each path's valid area and coverage per basin x variant x area model x month."""
    by_key: dict[tuple[str, str, str, Month], dict[str, SupportMonth]] = {}
    for row in rows:
        key = (row.basin_id, row.crosswalk_variant, row.area_model, row.month)
        by_key.setdefault(key, {})[row.path] = row
    spreads: list[SpreadMonth] = []
    for (basin_id, variant, area_model, month), paths in by_key.items():
        areas = [paths[path].valid_area_m2 for path in PATHS]
        coverages = [paths[path].coverage for path in PATHS]
        spreads.append(
            SpreadMonth(
                basin_id=basin_id,
                crosswalk_variant=variant,
                area_model=area_model,
                month=month,
                valid_area_m2=tuple(zip(PATHS, areas)),
                coverage=tuple(zip(PATHS, coverages)),
                valid_area_spread_m2=max(areas) - min(areas),
                coverage_spread=max(coverages) - min(coverages),
            )
        )
    return spreads


def _stratum_spreads(spreads: Sequence[SpreadMonth]) -> dict[StratumKey, tuple[float, float]]:
    """The largest valid-area and coverage spreads over each stratum's calendar months (`C3`).

    A stratum's calendar months are the three months of each of its scoring
    season-years (`P2`), whether or not they are eligible on a path.
    """
    by_month = {(s.basin_id, s.crosswalk_variant, s.area_model, s.month): s for s in spreads}
    sets = sorted({(s.basin_id, s.crosswalk_variant, s.area_model) for s in spreads})
    largest: dict[StratumKey, tuple[float, float]] = {}
    for (basin_id, variant, area_model), season, fold_id in itertools.product(
        sets, SEASON_IDS, FOLD_IDS
    ):
        rows = [
            by_month[(basin_id, variant, area_model, month)]
            for year in calendar_season_years(fold_id, season)
            for month in season_months(season, year)
        ]
        largest[(basin_id, season, fold_id, variant, area_model)] = (
            max(row.valid_area_spread_m2 for row in rows),
            max(row.coverage_spread for row in rows),
        )
    return largest


# --- Series transforms (R4 mapping) ------------------------------------------------------


def _fit(
    series: Mapping[Month, float], window: Window, window_months: Sequence[Month], kind: str
) -> SeriesTransform | None:
    """Fit on the development window; ``None`` for an unfittable ``detrended`` series.

    Only the window's months (``window_months``) are handed to the fit: values
    outside it never enter a fit (R4), so the fitted object is unchanged.
    """
    development = {month: series[month] for month in window_months}
    finite = int(np.isfinite(list(development.values())).sum())
    if kind == _DETRENDED and finite < _MIN_TREND_POINTS:
        return None
    return fit_series_transform(development, window, kind)


def _apply(transform: SeriesTransform | None, series: Mapping[Month, float]) -> dict[Month, float]:
    if transform is None:
        return dict.fromkeys(series, math.nan)
    return apply_series_transform(transform, series)


# --- Strata and results (P2--P5, R1) ------------------------------------------------------


def _blocks(series: Mapping[Month, float], season: str, years: Sequence[int]) -> FloatArray:
    """The ``(n, 3)`` season-year blocks of a series, in season-year order (`P2-a`)."""
    values = [[series[m] for m in season_months(season, year)] for year in years]
    return np.array(values, dtype=np.float64).reshape(-1, MONTHS_PER_BLOCK)


def _consecutive(season_years: Sequence[int], n_blocks: int) -> BoolArray:
    """Which adjacent blocks are one season-year apart (a lag-1 pair)."""
    years = np.asarray(season_years, dtype=np.int64)
    if years.shape != (n_blocks,) or np.any(np.diff(years) <= 0):
        raise ValueError("need one strictly increasing season-year per block")
    return np.diff(years) == 1


def lag1_pairs(season_years: Sequence[int]) -> int:
    """The number of consecutive season-year pairs the `P3` lag-1 diagnostic uses."""
    return int(np.count_nonzero(_consecutive(season_years, len(season_years))))


def lag1_autocorrelation(blocks: ArrayLike, season_years: Sequence[int]) -> float:
    """`P3` diagnostic: lag-1 autocorrelation of the season-year block means.

    ``season_years`` labels the blocks, in increasing order. Lag 1 is one
    season-year: the cross-products run over pairs of consecutive season-years
    only, so an abstained season-year inside a fold breaks a pair instead of
    joining its neighbours; the mean and the variance use every block. Without
    a gap this is the ordinary sample autocorrelation. NaN without a lag-1
    pair, with zero variance, or with a non-finite value. Reported only; it
    never modifies the effective-block count.
    """
    means = np.asarray(blocks, dtype=np.float64).mean(axis=1)
    consecutive = _consecutive(season_years, means.size)
    if not consecutive.any():
        return math.nan
    with np.errstate(invalid="ignore", divide="ignore"):
        deviations = means - means.sum() / means.size
        lagged = deviations[:-1][consecutive] @ deviations[1:][consecutive]
        return float(lagged / (deviations @ deviations))


def estimate_association(
    x_blocks: ArrayLike,
    y_blocks: ArrayLike,
    basin_id: str,
    season: str,
    fold_id: str,
    estimator: Estimator = pearson,
    bootstrap_replicates: int = config.BOOTSTRAP_REPLICATES,
    permutation_replicates: int = config.PERMUTATION_REPLICATES,
) -> Association:
    """Estimate, `P4` interval, and R1 p-value of one result.

    Each resampling uses a fresh generator from the stratum's seed
    (``block-bootstrap`` or ``block-permutation``), so every result in a
    stratum shares its draws where the block lists agree. A result below the
    ``P7`` floors keeps its estimate and is unsupported, with no interval or
    p-value.
    """
    x = np.asarray(x_blocks, dtype=np.float64)
    y = np.asarray(y_blocks, dtype=np.float64)
    if x.ndim != 2 or x.shape[1] != MONTHS_PER_BLOCK or x.shape != y.shape:
        raise ValueError(f"blocks must share a (n, {MONTHS_PER_BLOCK}) shape: {x.shape}, {y.shape}")
    n_blocks = x.shape[0]
    counts_ok = not support_reasons(n_blocks, n_blocks, True)
    estimate = float(estimator(x.ravel(), y.ravel()))
    bootstrap: BootstrapResult | None = None
    permutation: PermutationResult | None = None
    lower = upper = pvalue = math.nan
    if counts_ok and math.isfinite(estimate):
        bootstrap = bootstrap_interval(
            x,
            y,
            stratum_generator(BOOTSTRAP_SEED_KIND, basin_id, season, fold_id),
            replicates=bootstrap_replicates,
            level=config.INTERVAL_LEVEL,
            estimator=estimator,
        )
        permutation = permutation_pvalue(
            x,
            y,
            stratum_generator(PERMUTATION_SEED_KIND, basin_id, season, fold_id),
            replicates=permutation_replicates,
            estimator=estimator,
        )
        lower, upper, pvalue = bootstrap.lower, bootstrap.upper, permutation.pvalue
    checked = (estimate, lower, upper, pvalue) if counts_ok else (estimate,)
    reasons = support_reasons(n_blocks, n_blocks, bool(np.isfinite(checked).all()))
    return Association(estimate, lower, upper, pvalue, bootstrap, permutation, not reasons, reasons)


@dataclass(frozen=True)
class _Computed:
    years: tuple[int, ...]
    x: FloatArray
    y: FloatArray
    association: Association


@dataclass(frozen=True)
class _Scope:
    """The result axes one :func:`_compute_results` call covers (`P5`)."""

    paths: tuple[str, ...]
    variants: tuple[str, ...]
    variables: tuple[str, ...]
    kinds: tuple[str, ...]
    measures: tuple[tuple[str, Estimator], ...]


# Every stratum x path x transform x measure x crosswalk x variable result (step 5).
FULL_SCOPE = _Scope(
    WIND_PATHS, config.CROSSWALK_VARIANTS, WIND_VARIABLES, config.SERIES_TRANSFORMS, MEASURES
)
# The WGS84 area sensitivity: the primary family's axes, under ellipsoidal weights.
AREA_SENSITIVITY_SCOPE = _Scope(
    (config.REFERENCE_WIND_PATH,),
    (config.BASELINE_CROSSWALK,),
    config.COMPONENTS,
    (config.PRIMARY_SERIES_TRANSFORM,),
    ((PEARSON, pearson),),
)


def _is_primary(key: ResultKey) -> bool:
    """`P5-a`: ERA5, season-adjusted, Pearson, baseline crosswalk, a component."""
    _, _, _, path, variant, variable, kind, measure = key
    return (
        path == config.REFERENCE_WIND_PATH
        and variant == config.BASELINE_CROSSWALK
        and variable in config.COMPONENTS
        and kind == config.PRIMARY_SERIES_TRANSFORM
        and measure == PEARSON
    )


def _primary_key(
    basin: str, season: str, fold: str, path: str, variant: str, component: str
) -> ResultKey:
    return (basin, season, fold, path, variant, component, config.PRIMARY_SERIES_TRANSFORM, PEARSON)


def _sensitivity(
    computed: Mapping[ResultKey, _Computed], stratum: tuple[str, str, str, str, str, str]
) -> SensitivityEstimate:
    """A `P7` sensitivity: the same stratum on another path or crosswalk variant."""
    association = computed[_primary_key(*stratum)].association
    return SensitivityEstimate(association.estimate, association.lower, association.upper)


def _result_flags(path: str, fold_id: str) -> tuple[str, ...]:
    dependent = path == config.SENSITIVITY_WIND_PATH and fold_id in MERRA2_DEPENDENT_FOLDS
    return (FLAG_CONTEXT_ONLY, FLAG_MERRA2_DEPENDENT_SPAN) if dependent else (FLAG_CONTEXT_ONLY,)


def _jointly_supported(
    first: Mapping[Month, bool], second: Mapping[Month, bool]
) -> Callable[[Month], bool]:
    """A month is usable only when both series are supported (`P2-c`, R4 rule 3)."""
    return lambda month: first[month] and second[month]


def _season_years_within(window: Window, season: str) -> list[int]:
    (first_year, _), (last_year, _) = window
    return [
        year
        for year in range(first_year, last_year + 2)
        if all(in_window(m, window) for m in season_months(season, year))
    ]


def _check_replicates(name: str, value: object) -> None:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{name} must be a positive integer: {value!r}")


def _check_roni(roni: Mapping[tuple[int, str], float]) -> dict[tuple[int, str], str]:
    """Classify RONI episodes once; every scored season-year needs a phase (R2(b))."""
    phases = classify_episodes(roni)
    for fold_id in FOLD_IDS:
        for season in SEASON_IDS:
            for season_year in calendar_season_years(fold_id, season):
                season_year_phase(phases, season, season_year)
    return phases


def _support_and_series(
    oisst_days: OisstFactory,
    era5_invariants: StaticFields,
    era5_winds: Iterable[WindMonth],
    merra2_constants: StaticFields,
    merra2_winds: Iterable[WindMonth],
) -> tuple[list[BasinSupport], list[SupportMonth]]:
    """Steps 1--2: static support per path, then its basin-month series.

    OISST pass 1 and the reanalyses run before OISST pass 2, so every
    completeness stop but a changed second pass is found early. Outputs are
    ordered OISST, ERA5, MERRA-2.
    """
    static = static_support(oisst_days, era5_invariants, merra2_constants)
    months: list[SupportMonth] = []
    for path, winds in ((config.PATH_ERA5, era5_winds), (config.PATH_MERRA2, merra2_winds)):
        months += _wind_support(path, winds, static)
    oisst_months = _oisst_support(oisst_days, static)
    return list(static.records), oisst_months + months


def _fit_transforms(
    series: Mapping[SeriesKey, Mapping[Month, float]],
    area_model: str,
    kinds: Sequence[str] = config.SERIES_TRANSFORMS,
) -> tuple[list[FittedTransform], dict[tuple[str, ...], dict[Month, float]]]:
    """Step 3: each series transform fitted on each fold's development window only.

    Abstained months are NaN in ``series``, so only supported months enter a
    fit; the frozen transform is then applied to every month.
    """
    transforms: list[FittedTransform] = []
    transformed: dict[tuple[str, ...], dict[Month, float]] = {}
    windows = {fold_id: development_window(fold_id) for fold_id in FOLD_IDS}
    window_months = {fold_id: month_range(*window) for fold_id, window in windows.items()}
    for (path, basin_id, variant, variable), values in series.items():
        for fold_id, kind in itertools.product(FOLD_IDS, kinds):
            fitted = _fit(values, windows[fold_id], window_months[fold_id], kind)
            applied = _apply(fitted, values)
            transformed[(path, basin_id, variant, variable, fold_id, kind)] = applied
            transforms.append(
                FittedTransform(
                    path=path,
                    basin_id=basin_id,
                    crosswalk_variant=variant,
                    area_model=area_model,
                    variable=variable,
                    fold_id=fold_id,
                    kind=kind,
                    transform=fitted,
                    values=tuple(applied[month] for month in STUDY_MONTHS),
                )
            )
    return transforms, transformed


def _compute_results(
    month_supported: Mapping[tuple[str, str, str], Mapping[Month, bool]],
    transformed: Mapping[tuple[str, ...], Mapping[Month, float]],
    bootstrap_replicates: int,
    permutation_replicates: int,
    scope: _Scope = FULL_SCOPE,
) -> dict[ResultKey, _Computed]:
    """Steps 4--5: eligible season-years per stratum, then every result in ``scope``.

    A season-year is eligible when its three months are supported for both the
    OISST series and the wind series of the same path and crosswalk variant
    (`P2-c`, R4 rule 3); effective blocks are the eligible count (`P3-a`).
    Each result uses the series of its own path, variant, fold, and transform.
    """
    computed: dict[ResultKey, _Computed] = {}
    for basin_id, season, fold_id, path, variant in itertools.product(
        config.REPORTING_BASIN_IDS, SEASON_IDS, FOLD_IDS, scope.paths, scope.variants
    ):
        both = _jointly_supported(
            month_supported[(config.PATH_OISST, basin_id, variant)],
            month_supported[(path, basin_id, variant)],
        )
        years = tuple(eligible_season_years(fold_id, season, both))
        for variable, kind in itertools.product(scope.variables, scope.kinds):
            sst = transformed[(config.PATH_OISST, basin_id, variant, SST_VARIABLE, fold_id, kind)]
            wind = transformed[(path, basin_id, variant, variable, fold_id, kind)]
            x = _blocks(sst, season, years)
            y = _blocks(wind, season, years)
            for measure, estimator in scope.measures:
                association = estimate_association(
                    x,
                    y,
                    basin_id,
                    season,
                    fold_id,
                    estimator,
                    bootstrap_replicates,
                    permutation_replicates,
                )
                key = (basin_id, season, fold_id, path, variant, variable, kind, measure)
                computed[key] = _Computed(years, x, y, association)
    return computed


def _multiplicity(computed: Mapping[ResultKey, _Computed]) -> dict[ResultKey, bool]:
    """Step 6 (`P5-d`): BY once over the primary family; a missing p-value counts as 1."""
    keys = [key for key in computed if _is_primary(key)]
    rejected = benjamini_yekutieli([computed[key].association.pvalue for key in keys])
    return {key: bool(flag) for key, flag in zip(keys, rejected)}


def _regime_checks(
    computed: Mapping[ResultKey, _Computed],
    primary_keys: Iterable[ResultKey],
    phases: Mapping[tuple[int, str], str],
) -> dict[ResultKey, RegimeRecord]:
    """Step 7 (R2(b)): label each eligible block, then check every supported primary fold.

    An unsupported fold needs no regime outcome, and ``classify`` ignores one.
    """
    regimes: dict[ResultKey, RegimeRecord] = {}
    for key in primary_keys:
        item = computed[key]
        if not item.association.supported:
            continue
        basin_id, season, fold_id, _, _, component, _, _ = key
        block_phases = tuple(season_year_phase(phases, season, year) for year in item.years)
        outcome = regime_check(item.x, item.y, block_phases, item.association.estimate, pearson)
        regimes[key] = RegimeRecord(
            basin_id=basin_id,
            season=season,
            component=component,
            fold_id=fold_id,
            transform_id=RONI_PHASE_TRANSFORM_ID,
            season_years=item.years,
            block_phases=block_phases,
            outcome=outcome,
            downgrade=outcome.downgrade,
            qualifier=outcome.qualifier,
            flags=(FLAG_CIRCULARITY,) if basin_id in config.CIRCULARITY_FLAG_BASINS else (),
        )
    return regimes


def _classify(
    computed: Mapping[ResultKey, _Computed],
    by_rejected: Mapping[ResultKey, bool],
    regimes: Mapping[ResultKey, RegimeRecord],
) -> dict[tuple[str, str, str], ClassifiedResult]:
    """Step 8 (`P7`, R2(b)): one class per basin x season x component from both folds.

    A fold's evidence is the ERA5 season-adjusted Pearson baseline result, its
    BY decision, the MERRA-2 and both crosswalk sensitivities of the same
    stratum, and its regime outcome.
    """
    reference, source = WIND_PATHS
    baseline = config.BASELINE_CROSSWALK
    centroid, containment = SENSITIVITY_CROSSWALKS
    classes: dict[tuple[str, str, str], ClassifiedResult] = {}
    for basin_id, season, component in itertools.product(
        config.REPORTING_BASIN_IDS, SEASON_IDS, config.COMPONENTS
    ):
        evidence: list[FoldEvidence] = []
        for fold_id in FOLD_IDS:
            stratum = (basin_id, season, fold_id)
            key = _primary_key(*stratum, reference, baseline, component)
            primary = computed[key].association
            regime = regimes.get(key)
            evidence.append(
                FoldEvidence(
                    fold_id=fold_id,
                    supported=primary.supported,
                    unsupported_reasons=primary.unsupported_reasons,
                    r=primary.estimate,
                    lower=primary.lower,
                    upper=primary.upper,
                    by_rejected=by_rejected[key],
                    source=_sensitivity(computed, (*stratum, source, baseline, component)),
                    crosswalks=(
                        _sensitivity(computed, (*stratum, reference, centroid, component)),
                        _sensitivity(computed, (*stratum, reference, containment, component)),
                    ),
                    regime=None if regime is None else regime.outcome,
                )
            )
        classes[(basin_id, season, component)] = classify_stratum(
            basin_id, season, component, evidence[0], evidence[1]
        )
    return classes


def _inner_split(
    month_supported: Mapping[tuple[str, str, str], Mapping[Month, bool]],
    series: Mapping[SeriesKey, Mapping[Month, float]],
) -> list[InnerSplitDiagnostic]:
    """Step 9 (`P1-a`): fit on the inner fit window, estimate on the tune season-years.

    Development-only, on the primary path, transform, measure, and crosswalk;
    never scored and never an input to a class.
    """
    fit_window, tune_window = inner_split()
    fit_months = month_range(*fit_window)
    baseline = config.BASELINE_CROSSWALK
    sst_key = (config.PATH_OISST, baseline, SST_VARIABLE)
    wind_keys = [(config.REFERENCE_WIND_PATH, baseline, c) for c in config.COMPONENTS]
    adjusted: dict[SeriesKey, dict[Month, float]] = {}
    for basin_id, (path, variant, variable) in itertools.product(
        config.REPORTING_BASIN_IDS, (sst_key, *wind_keys)
    ):
        values = series[(path, basin_id, variant, variable)]
        fitted = _fit(values, fit_window, fit_months, config.PRIMARY_SERIES_TRANSFORM)
        adjusted[(path, basin_id, variant, variable)] = _apply(fitted, values)
    diagnostics: list[InnerSplitDiagnostic] = []
    for basin_id, season, component in itertools.product(
        config.REPORTING_BASIN_IDS, SEASON_IDS, config.COMPONENTS
    ):
        both = _jointly_supported(
            month_supported[(config.PATH_OISST, basin_id, baseline)],
            month_supported[(config.REFERENCE_WIND_PATH, basin_id, baseline)],
        )
        years = tuple(
            year
            for year in _season_years_within(tune_window, season)
            if all(both(m) for m in season_months(season, year))
        )
        sst = adjusted[(config.PATH_OISST, basin_id, baseline, SST_VARIABLE)]
        wind = adjusted[(config.REFERENCE_WIND_PATH, basin_id, baseline, component)]
        x = _blocks(sst, season, years)
        y = _blocks(wind, season, years)
        diagnostics.append(
            InnerSplitDiagnostic(
                basin_id=basin_id,
                season=season,
                component=component,
                fit_window=fit_window,
                tune_window=tune_window,
                season_years=years,
                estimate=pearson(x.ravel(), y.ravel()),
            )
        )
    return diagnostics


def _area_sensitivity(
    months: Iterable[SupportMonth], bootstrap_replicates: int, permutation_replicates: int
) -> tuple[list[FittedTransform], dict[ResultKey, _Computed]]:
    """Step 10 (conventions `B`): the primary family under WGS84 ellipsoidal weights.

    Only the area model changes: the baseline OISST ``sst`` and ERA5 component
    series of the ellipsoidal weights, their own month support and
    season-adjusted fits, and the same stratum seeds. An unadjusted
    sensitivity: it never enters BY and never changes a class.
    """
    supported, series = _index_support(months, AREA_SENSITIVITY_MODEL)
    needed = {(config.PATH_OISST, SST_VARIABLE)} | {
        (config.REFERENCE_WIND_PATH, component) for component in config.COMPONENTS
    }
    primary_series = {
        key: values
        for key, values in series.items()
        if key[2] == config.BASELINE_CROSSWALK and (key[0], key[3]) in needed
    }
    transforms, transformed = _fit_transforms(
        primary_series, AREA_SENSITIVITY_MODEL, AREA_SENSITIVITY_SCOPE.kinds
    )
    computed = _compute_results(
        supported,
        transformed,
        bootstrap_replicates,
        permutation_replicates,
        AREA_SENSITIVITY_SCOPE,
    )
    return transforms, computed


def _result_record(
    key: ResultKey,
    item: _Computed,
    area_model: str,
    ledger_version: str,
    digest: str,
    by_rejected: Mapping[ResultKey, bool],
    classes: Mapping[tuple[str, str, str], ClassifiedResult],
    spreads: Mapping[StratumKey, tuple[float, float]],
) -> AssociationResult:
    """One result record (steps 5 and 10) with every identifier; a primary also carries its class.

    ``by_rejected`` lists the primary keys; it is empty for the area sensitivity.
    """
    basin_id, season, fold_id, path, variant, variable, kind, measure = key
    association = item.association
    area_spread, coverage_spread = spreads[(basin_id, season, fold_id, variant, area_model)]
    result = AssociationResult(
        ledger_version=ledger_version,
        configuration_digest=digest,
        basin_id=basin_id,
        season=season,
        fold_id=fold_id,
        sst_path=config.PATH_OISST,
        path=path,
        variable=variable,
        series_transform=kind,
        transform_ids=DATA_TRANSFORM_IDS,
        measure=measure,
        null_id=config.NULL_ID,
        family_id=SENSITIVITY_FAMILY_ID,
        crosswalk_variant=variant,
        area_model=area_model,
        eligible_season_years=item.years,
        effective_blocks=len(item.years),
        estimate=association.estimate,
        lower=association.lower,
        upper=association.upper,
        interval_level=config.INTERVAL_LEVEL,
        pvalue=association.pvalue,
        bootstrap_replicates=None,
        permutation_replicates=None,
        n_degenerate_bootstrap=None,
        n_degenerate_permutation=None,
        lag1_autocorrelation_sst=lag1_autocorrelation(item.x, item.years),
        lag1_autocorrelation_wind=lag1_autocorrelation(item.y, item.years),
        lag1_pairs=lag1_pairs(item.years),
        valid_area_spread_max_m2=area_spread,
        coverage_spread_max=coverage_spread,
        supported=association.supported,
        unsupported_reasons=association.unsupported_reasons,
        by_rejected=None,
        result_class=None,
        class_reasons=(),
        qualifiers=(),
        flags=_result_flags(path, fold_id),
    )
    if association.bootstrap is not None and association.permutation is not None:
        result = replace(
            result,
            bootstrap_replicates=association.bootstrap.replicates,
            permutation_replicates=association.permutation.replicates,
            n_degenerate_bootstrap=association.bootstrap.n_degenerate,
            n_degenerate_permutation=association.permutation.n_degenerate,
        )
    if key in by_rejected:
        classified = classes[(basin_id, season, variable)]
        result = replace(
            result,
            family_id=PRIMARY_FAMILY_ID,
            by_rejected=by_rejected[key],
            result_class=classified.result_class,
            class_reasons=classified.reasons,
            qualifiers=classified.qualifiers,
            flags=classified.flags,
        )
    return result


def preflight(
    ledger_version: str,
    roni: Mapping[tuple[int, str], float],
    bootstrap_replicates: int,
    permutation_replicates: int,
) -> dict[tuple[int, str], str]:
    """The checks a run makes before it reads any field; return the RONI phases.

    A non-empty ledger version; positive replicate counts; the frozen seed
    tables (section 4) and 13/13/14/14 calendar (`P2`); and a RONI phase for
    every scored season-year (R2(b)).
    """
    if not isinstance(ledger_version, str) or not ledger_version.strip():
        raise ValueError(f"ledger_version must be a non-empty string: {ledger_version!r}")
    _check_replicates("bootstrap_replicates", bootstrap_replicates)
    _check_replicates("permutation_replicates", permutation_replicates)
    config.verify_seed_tables()
    verify_calendar_counts()
    return _check_roni(roni)


def _canonical_months(
    support: Sequence[BasinSupport], rows: Iterable[SupportMonth]
) -> list[SupportMonth]:
    """The basin-month records in output order, or raise unless each appears once.

    Output order is path (OISST, ERA5, MERRA-2), month, basin, weight set, as
    :func:`run_pipeline` computes them. A row must match the static support
    record of its path, basin, and weight set.
    """
    static = {(s.path, s.basin_id, s.crosswalk_variant, s.area_model): s for s in support}
    indexed: dict[tuple[str, str, str, str, Month], SupportMonth] = {}
    for row in rows:
        key = (row.path, row.basin_id, row.crosswalk_variant, row.area_model)
        record = static.get(key)
        if record is None or (row.water_area_m2, row.n_static_cells) != (
            record.water_area_m2,
            record.n_cells,
        ):
            raise ValueError(f"support month {key} {row.month}: no matching static support record")
        if (*key, row.month) in indexed:
            raise ValueError(f"support month {key} {row.month} is repeated")
        indexed[(*key, row.month)] = row
    ordered = [
        indexed.pop((path, basin_id, variant, area_model, month), None)
        for path in PATHS
        for month in STUDY_MONTHS
        for basin_id in config.REPORTING_BASIN_IDS
        for variant, area_model in WEIGHT_SETS
    ]
    complete = [row for row in ordered if row is not None]
    if len(complete) != len(ordered) or indexed:
        raise ValueError(
            "support months must cover every path x basin x weight set x study month exactly once"
        )
    return complete


def analyze(
    *,
    ledger_version: str,
    support: Iterable[BasinSupport],
    support_months: Iterable[SupportMonth],
    roni: Mapping[tuple[int, str], float],
    bootstrap_replicates: int = config.BOOTSTRAP_REPLICATES,
    permutation_replicates: int = config.PERMUTATION_REPLICATES,
) -> PipelineResult:
    """Steps 3--10 on the static support and the basin-month records.

    ``support`` must list every path x basin x weight set once, in the order
    of :attr:`StaticSupport.records`; ``support_months`` must hold every path x
    basin x weight set x study month once, in any order (they are put in output
    order). :func:`run_pipeline` and the Stage D runner both end here, so the
    same records give the same outputs. Replicate counts as in
    :func:`run_pipeline`.
    """
    phases = preflight(ledger_version, roni, bootstrap_replicates, permutation_replicates)
    digest = config.configuration_digest()
    static = tuple(support)
    keys = [(s.path, s.basin_id, s.crosswalk_variant, s.area_model) for s in static]
    expected = [
        (path, basin_id, variant, area_model)
        for path in PATHS
        for basin_id in config.REPORTING_BASIN_IDS
        for variant, area_model in WEIGHT_SETS
    ]
    if keys != expected:
        raise ValueError("support records must list every path x basin x weight set once, in order")
    months = _canonical_months(static, support_months)
    spread_months = _spreads(months)
    spreads = _stratum_spreads(spread_months)
    month_supported, series = _index_support(months, BASELINE_AREA_MODEL)
    transforms, transformed = _fit_transforms(series, BASELINE_AREA_MODEL)
    computed = _compute_results(
        month_supported, transformed, bootstrap_replicates, permutation_replicates
    )
    by_rejected = _multiplicity(computed)
    regimes = _regime_checks(computed, by_rejected.keys(), phases)
    classes = _classify(computed, by_rejected, regimes)
    area_transforms, area_computed = _area_sensitivity(
        months, bootstrap_replicates, permutation_replicates
    )
    no_family: dict[ResultKey, bool] = {}  # the area sensitivity never enters BY
    runs = (
        (BASELINE_AREA_MODEL, computed, by_rejected),
        (AREA_SENSITIVITY_MODEL, area_computed, no_family),
    )
    results = tuple(
        _result_record(key, item, area_model, ledger_version, digest, primary, classes, spreads)
        for area_model, results_set, primary in runs
        for key, item in results_set.items()
    )
    return PipelineResult(
        ledger_version=ledger_version,
        configuration_digest=digest,
        bootstrap_replicates=bootstrap_replicates,
        permutation_replicates=permutation_replicates,
        support=static,
        support_months=tuple(months),
        support_spread=tuple(spread_months),
        transforms=tuple(transforms + area_transforms),
        results=results,
        regimes=tuple(regimes.values()),
        classifications=tuple(classes.values()),
        inner_split=tuple(_inner_split(month_supported, series)),
    )


def run_pipeline(
    *,
    ledger_version: str,
    oisst_days: OisstFactory,
    era5_invariants: StaticFields,
    era5_winds: Iterable[WindMonth],
    merra2_constants: StaticFields,
    merra2_winds: Iterable[WindMonth],
    roni: Mapping[tuple[int, str], float],
    bootstrap_replicates: int = config.BOOTSTRAP_REPLICATES,
    permutation_replicates: int = config.PERMUTATION_REPLICATES,
) -> PipelineResult:
    """Run the H01 analysis on in-memory inputs and return every frozen output.

    ``oisst_days`` is a factory iterated twice (pass 1: the water set; pass
    2: the monthly fields); each pass must yield every day 1982-01-01 --
    2024-12-31 once, in order, on one grid. Each wind iterable must yield every
    study month once, in order, on the grid of its static fields:
    ``(lats, lons, land_sea_mask, geopotential)`` for ERA5 and
    ``(lats, lons, FROCEAN, PHIS)`` for MERRA-2, as the readers return them.
    ``roni`` is the frozen RONI table (``read_roni``). The replicate
    counts default to the frozen 10 000; a smaller count is a test-only
    override. Identical inputs give identical outputs.
    """
    preflight(ledger_version, roni, bootstrap_replicates, permutation_replicates)
    support, months = _support_and_series(
        oisst_days, era5_invariants, era5_winds, merra2_constants, merra2_winds
    )
    return analyze(
        ledger_version=ledger_version,
        support=support,
        support_months=months,
        roni=roni,
        bootstrap_replicates=bootstrap_replicates,
        permutation_replicates=permutation_replicates,
    )

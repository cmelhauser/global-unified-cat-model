"""H01 Stage A pipeline: the frozen analysis as a pure composition (no I/O).

Wires the merged Stage A modules in the design-lock operator order (steps
1--7, adopted unchanged, with transform placement `E-a`) of the accepted H01
execution manifest (docs/GF4_DP_01_EXECUTION_MANIFEST.md, sections 3 and 4):

1. static support per path: the native water set (rule 2) and the sparse
   weights of every reporting basin under every crosswalk variant (rules 1,
   3--5), with the dropped inland components;
2. basin-month series at native support: OISST daily-to-monthly
   (``H01-T-OISST-D2M-v1``, `D1`, `D-e1`) and wind shear (``H01-T-SHEAR-v1``),
   with the coverage denominator (rule 6); a month below
   ``COVERAGE_THRESHOLD`` is abstained (R4 rule 3);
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
9. the `P1-a` inner-split development diagnostic (never scored).

Nothing here reads a file: inputs are in-memory records as the readers return
them; a later Stage D runner wires the readers to the frozen assets.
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
from scripts.h01.geometry import BasinWeights, DroppedComponent, RegularGrid, basin_weights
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
# basin, season, fold, wind path, crosswalk variant, variable, series transform, measure
ResultKey = tuple[str, str, str, str, str, str, str, str]

OISST_TRANSFORM_ID, SHEAR_TRANSFORM_ID, RONI_PHASE_TRANSFORM_ID = config.TRANSFORM_IDS
DATA_TRANSFORM_IDS: tuple[str, ...] = (OISST_TRANSFORM_ID, SHEAR_TRANSFORM_ID)
BOOTSTRAP_SEED_KIND, PERMUTATION_SEED_KIND = config.SEED_KINDS

# Pipeline identifiers. They name outputs and are not in the configuration digest.
PRIMARY_FAMILY_ID = "H01-FAMILY-PRIMARY-v1"
SENSITIVITY_FAMILY_ID = "unadjusted-sensitivity"
SST_VARIABLE = "sst"
ERR_DIAGNOSTIC = "err"
MAGNITUDE_VARIABLE = "shear-magnitude"  # the secondary |(U200-U850, V200-V850)| diagnostic
WIND_VARIABLES: tuple[str, ...] = (*config.COMPONENTS, MAGNITUDE_VARIABLE)
WIND_PATHS: tuple[str, ...] = (config.REFERENCE_WIND_PATH, config.SENSITIVITY_WIND_PATH)
PEARSON = "pearson"
SPEARMAN = "spearman"
MEASURES: tuple[tuple[str, Estimator], ...] = ((PEARSON, pearson), (SPEARMAN, spearman))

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
    n_cells: int
    water_area_m2: float
    dropped_components: tuple[DroppedComponent, ...]


@dataclass(frozen=True)
class SupportMonth:
    """One path x basin x variant x month: coverage and the raw basin-month means.

    ``coverage`` is the valid share of the static water weight (rule 6); the
    month is ``supported`` at or above ``COVERAGE_THRESHOLD`` and abstained
    below it (R4 rule 3). ``means`` are the unabstained weighted means;
    ``diagnostics`` holds the OISST ``err`` mean (`D-e1`), never used in a
    rule. The wind components and magnitude share one validity mask
    (``H01-T-SHEAR-v1``), so a wind month has one coverage.
    """

    path: str
    basin_id: str
    crosswalk_variant: str
    month: Month
    coverage: float
    supported: bool
    means: tuple[tuple[str, float], ...]
    diagnostics: tuple[tuple[str, float], ...]


@dataclass(frozen=True)
class FittedTransform:
    """A fold-specific series transform (R4 mapping; design-lock section 3).

    ``transform`` is ``None`` only for a ``detrended`` fit with fewer than two
    finite development values: it cannot be fitted, and its series is NaN.
    ``values`` is the transformed series over every study month, kept apart
    from the raw basin-month means (design-lock step 6).
    """

    path: str
    basin_id: str
    crosswalk_variant: str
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
    stratum's ``P7`` class, reasons, and qualifiers; every other result is an
    unadjusted predeclared sensitivity that never upgrades a class (`P5`).
    The lag-1 autocorrelations of the season-year block means are the `P3`
    diagnostic, reported beside the effective-block count and never used.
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
            "transforms": self.transforms,
            "results": self.results,
            "regimes": self.regimes,
            "classifications": self.classifications,
            "inner_split": self.inner_split,
        }
        records: dict[str, list[dict[str, object]]] = {"run": [run]}
        for name, items in groups.items():
            records[name] = [_record(item) for item in items]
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


def _record(item: Any) -> dict[str, object]:
    """One output dataclass as a plain dict (see :func:`_plain`)."""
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


def _wind_months(path: str, winds: Iterable[WindMonth]) -> Iterator[tuple[Month, WindMonth]]:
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


def _path_weights(
    path: str, grid: RegularGrid, water: BoolArray
) -> dict[tuple[str, str], BasinWeights]:
    """Sparse weights for every reporting basin x crosswalk variant on one path."""
    weights: dict[tuple[str, str], BasinWeights] = {}
    for basin_id in config.REPORTING_BASIN_IDS:
        for variant in config.CROSSWALK_VARIANTS:
            basin = basin_weights(grid, basin_id, water, variant)
            if not basin.weights_m2.size:
                raise ValueError(
                    f"{path}: basin {basin_id} has no static water cells under the "
                    f"{variant} crosswalk"
                )
            weights[(basin_id, variant)] = basin
    return weights


def _basin_support(
    path: str, weights: Mapping[tuple[str, str], BasinWeights]
) -> list[BasinSupport]:
    return [
        BasinSupport(
            path=path,
            basin_id=basin_id,
            crosswalk_variant=variant,
            n_cells=int(basin.weights_m2.size),
            water_area_m2=float(basin.weights_m2.sum()),
            dropped_components=basin.dropped_components,
        )
        for (basin_id, variant), basin in weights.items()
    ]


def _sparse(basin: BasinWeights) -> tuple[ArrayLike, ArrayLike, ArrayLike]:
    return basin.rows, basin.cols, basin.weights_m2


# --- Basin-month series (rule 6, R4 rule 3) --------------------------------------------


def _wind_support(
    path: str,
    winds: Iterable[WindMonth],
    grid: RegularGrid,
    weights: Mapping[tuple[str, str], BasinWeights],
) -> list[SupportMonth]:
    """``H01-T-SHEAR-v1`` per native cell-month, then the basin-month summaries."""
    rows: list[SupportMonth] = []
    for month, record in _wind_months(path, winds):
        _require_grid(record.lats, record.lons, grid, f"{path} {month}")
        du, dv, magnitude = shear(record.u200, record.u850, record.v200, record.v850)
        if du.shape != grid.shape:
            raise ValueError(f"{path} {month}: wind fields {du.shape} on a {grid.shape} grid")
        for (basin_id, variant), basin in weights.items():
            u_mean, coverage = basin_month_mean(du, _sparse(basin))
            v_mean, _ = basin_month_mean(dv, _sparse(basin))
            magnitude_mean, _ = basin_month_mean(magnitude, _sparse(basin))
            means = tuple(zip(WIND_VARIABLES, (u_mean, v_mean, magnitude_mean)))
            supported = coverage_supported(coverage)
            rows.append(
                SupportMonth(path, basin_id, variant, month, coverage, supported, means, ())
            )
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


def _oisst_support(
    factory: OisstFactory,
    grid: RegularGrid,
    water: BoolArray,
    weights: Mapping[tuple[str, str], BasinWeights],
) -> list[SupportMonth]:
    """Pass 2: ``H01-T-OISST-D2M-v1`` per month, then the basin-month summaries.

    The water set is rebuilt alongside; a factory whose second pass defines
    ``sst`` on different cells is a stop.
    """
    rows: list[SupportMonth] = []
    check = OisstWaterAccumulator(grid.shape)
    month = config.STUDY_START
    accumulator = OisstMonthAccumulator(month, grid.shape)
    for record in _oisst_days(factory, "pass 2"):
        _require_grid(record.lats, record.lons, grid, f"OISST {record.day}")
        check.add_day(record.sst)
        accumulator.add_day(record.day, record.sst, record.err, record.ice)
        if accumulator.days_added == days_in_month(month):
            sst_mean, err_mean = accumulator.finalize()
            for (basin_id, variant), basin in weights.items():
                mean, coverage = basin_month_mean(sst_mean, _sparse(basin))
                err, _ = basin_month_mean(err_mean, _sparse(basin))
                rows.append(
                    SupportMonth(
                        path=config.PATH_OISST,
                        basin_id=basin_id,
                        crosswalk_variant=variant,
                        month=month,
                        coverage=coverage,
                        supported=coverage_supported(coverage),
                        means=((SST_VARIABLE, mean),),
                        diagnostics=((ERR_DIAGNOSTIC, err),),
                    )
                )
            month = add_months(month, 1)
            accumulator = OisstMonthAccumulator(month, grid.shape)
    if not np.array_equal(check.mask(), water):
        raise ValueError("OISST factory changed between passes: the defined-sst cells differ")
    return rows


def _index_support(
    rows: Iterable[SupportMonth],
) -> tuple[dict[tuple[str, str, str], dict[Month, bool]], dict[SeriesKey, dict[Month, float]]]:
    """Month support per (path, basin, variant) and the abstained series per variable."""
    supported: dict[tuple[str, str, str], dict[Month, bool]] = {}
    series: dict[SeriesKey, dict[Month, float]] = {}
    for row in rows:
        key = (row.path, row.basin_id, row.crosswalk_variant)
        supported.setdefault(key, {})[row.month] = row.supported
        for variable, mean in row.means:
            abstained = abstain_below_coverage(mean, row.coverage)
            series.setdefault((*key, variable), {})[row.month] = abstained
    return supported, series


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


def lag1_autocorrelation(blocks: ArrayLike) -> float:
    """`P3` diagnostic: lag-1 autocorrelation of the season-year block means.

    The sample autocorrelation of the ordered block means; NaN with fewer than
    two blocks, zero variance, or a non-finite value. Reported only; it never
    modifies the effective-block count.
    """
    means = np.asarray(blocks, dtype=np.float64).mean(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        deviations = means - means.sum() / means.size
        return float(deviations[:-1] @ deviations[1:] / (deviations @ deviations))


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


def _check_replicates(name: str, value: object) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{name} must be a positive integer: {value!r}")
    return value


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
    oisst_grid, oisst_water = _oisst_static(oisst_days)
    oisst_weights = _path_weights(config.PATH_OISST, oisst_grid, oisst_water)
    support = _basin_support(config.PATH_OISST, oisst_weights)
    months: list[SupportMonth] = []
    reanalyses = (
        (config.PATH_ERA5, era5_invariants, era5_water_mask, era5_winds),
        (config.PATH_MERRA2, merra2_constants, merra2_water_mask, merra2_winds),
    )
    for path, (lats, lons, field, height), water_mask, winds in reanalyses:
        grid = RegularGrid.from_centers(lats, lons)
        weights = _path_weights(path, grid, water_mask(field, height))
        support += _basin_support(path, weights)
        months += _wind_support(path, winds, grid, weights)
    oisst_months = _oisst_support(oisst_days, oisst_grid, oisst_water, oisst_weights)
    return support, oisst_months + months


def _fit_transforms(
    series: Mapping[SeriesKey, Mapping[Month, float]],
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
        for fold_id, kind in itertools.product(FOLD_IDS, config.SERIES_TRANSFORMS):
            fitted = _fit(values, windows[fold_id], window_months[fold_id], kind)
            applied = _apply(fitted, values)
            transformed[(path, basin_id, variant, variable, fold_id, kind)] = applied
            ordered = tuple(applied[month] for month in STUDY_MONTHS)
            transforms.append(
                FittedTransform(path, basin_id, variant, variable, fold_id, kind, fitted, ordered)
            )
    return transforms, transformed


def _compute_results(
    month_supported: Mapping[tuple[str, str, str], Mapping[Month, bool]],
    transformed: Mapping[tuple[str, ...], Mapping[Month, float]],
    bootstrap_replicates: int,
    permutation_replicates: int,
) -> dict[ResultKey, _Computed]:
    """Steps 4--5: eligible season-years per stratum, then every result.

    A season-year is eligible when its three months are supported for both the
    OISST series and the wind series of the same path and crosswalk variant
    (`P2-c`, R4 rule 3); effective blocks are the eligible count (`P3-a`).
    """
    computed: dict[ResultKey, _Computed] = {}
    for basin_id, season, fold_id, path, variant in itertools.product(
        config.REPORTING_BASIN_IDS, SEASON_IDS, FOLD_IDS, WIND_PATHS, config.CROSSWALK_VARIANTS
    ):
        both = _jointly_supported(
            month_supported[(config.PATH_OISST, basin_id, variant)],
            month_supported[(path, basin_id, variant)],
        )
        years = tuple(eligible_season_years(fold_id, season, both))
        for variable, kind in itertools.product(WIND_VARIABLES, config.SERIES_TRANSFORMS):
            sst = transformed[(config.PATH_OISST, basin_id, variant, SST_VARIABLE, fold_id, kind)]
            wind = transformed[(path, basin_id, variant, variable, fold_id, kind)]
            x = _blocks(sst, season, years)
            y = _blocks(wind, season, years)
            for measure, estimator in MEASURES:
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


def _result_record(
    key: ResultKey,
    item: _Computed,
    ledger_version: str,
    digest: str,
    by_rejected: Mapping[ResultKey, bool],
    classes: Mapping[tuple[str, str, str], ClassifiedResult],
) -> AssociationResult:
    """Step 10: one result with every identifier; a primary also carries its class."""
    basin_id, season, fold_id, path, variant, variable, kind, measure = key
    association = item.association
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
        lag1_autocorrelation_sst=lag1_autocorrelation(item.x),
        lag1_autocorrelation_wind=lag1_autocorrelation(item.y),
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
    ``roni`` is the frozen RONI table (``read_roni_table``). The replicate
    counts default to the frozen 10 000; a smaller count is a test-only
    override. Identical inputs give identical outputs.
    """
    if not isinstance(ledger_version, str) or not ledger_version.strip():
        raise ValueError(f"ledger_version must be a non-empty string: {ledger_version!r}")
    bootstrap_replicates = _check_replicates("bootstrap_replicates", bootstrap_replicates)
    permutation_replicates = _check_replicates("permutation_replicates", permutation_replicates)
    config.verify_seed_tables()  # the frozen seed scope (section 4)
    verify_calendar_counts()  # the frozen 13/13/14/14 calendar (P2)
    phases = _check_roni(roni)
    digest = config.configuration_digest()

    support, months = _support_and_series(
        oisst_days, era5_invariants, era5_winds, merra2_constants, merra2_winds
    )
    month_supported, series = _index_support(months)
    transforms, transformed = _fit_transforms(series)
    computed = _compute_results(
        month_supported, transformed, bootstrap_replicates, permutation_replicates
    )
    by_rejected = _multiplicity(computed)
    regimes = _regime_checks(computed, by_rejected.keys(), phases)
    classes = _classify(computed, by_rejected, regimes)
    results = tuple(
        _result_record(key, item, ledger_version, digest, by_rejected, classes)
        for key, item in computed.items()
    )
    return PipelineResult(
        ledger_version=ledger_version,
        configuration_digest=digest,
        bootstrap_replicates=bootstrap_replicates,
        permutation_replicates=permutation_replicates,
        support=tuple(support),
        support_months=tuple(months),
        transforms=tuple(transforms),
        results=results,
        regimes=tuple(regimes.values()),
        classifications=tuple(classes.values()),
        inner_split=tuple(_inner_split(month_supported, series)),
    )

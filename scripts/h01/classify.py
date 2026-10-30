"""``P7`` result classes for one H01 primary stratum, with the R2(b) downgrade.

A primary stratum is one basin x season x component on the ERA5 reference
path, season-adjusted transform, Pearson, baseline crosswalk (``P5``); its
evidence comes from both outer folds. The rules can only hold a class or
lower it: every sensitivity (MERRA-2 source, crosswalk variants, RONI regime)
enters as a necessary condition or a downgrade and can never upgrade a class
(``P5``, ``P7``, R2(b)). Results are context-only, never validation.

The selected ``P7`` set requires sign agreement and interval overlap "across
folds and paths": between ``T1`` and ``T2``, and in each fold between the
reference estimate and each sensitivity. The sensitivities checked are the
MERRA-2 source path and, as the conservative reading, the two crosswalk
variants, which the design lock lists beside source paths for sign and
interval stability; this scope was accepted with Stage A and matches the
manifest's `P7` (source and crosswalk differences at most 0.15).
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from scripts.h01 import config
from scripts.h01.regime import NOT_EVALUABLE_QUALIFIER, RegimeOutcome, same_estimate

UNSUPPORTED, EXPLORATORY, REPLICATED_DESCRIPTIVE = config.RESULT_CLASSES
OUTER_FOLD_IDS: tuple[str, ...] = tuple(fold_id for fold_id, _, _ in config.OUTER_FOLDS)
H01_SEASON_IDS: tuple[str, ...] = tuple(season_id for season_id, _ in config.SEASONS)
SENSITIVITY_CROSSWALKS: tuple[str, ...] = tuple(
    variant for variant in config.CROSSWALK_VARIANTS if variant != config.BASELINE_CROSSWALK
)
SOURCE_LABEL = "MERRA-2 source"
SENSITIVITY_LABELS: tuple[str, ...] = (
    SOURCE_LABEL,
    *(f"{variant} crosswalk" for variant in SENSITIVITY_CROSSWALKS),
)
SENSITIVITY_TOLERANCES: tuple[float, ...] = (
    config.SOURCE_TOLERANCE,
    *(config.CROSSWALK_TOLERANCE for _ in SENSITIVITY_CROSSWALKS),
)

REASON_TOO_FEW_ELIGIBLE = f"fewer than {config.MIN_ELIGIBLE_SEASON_YEARS} eligible season-years"
REASON_TOO_FEW_BLOCKS = f"fewer than {config.MIN_EFFECTIVE_BLOCKS} effective blocks"
REASON_NOT_EVALUABLE = "fold not evaluable"
REASON_NO_BY = "no BY-surviving association"
REASON_BY_NOT_SURVIVED = "BY not survived"
REASON_SIGN = "sign does not match between folds"
REASON_OVERLAP = "intervals do not overlap between folds"
REASON_TEMPORAL = f"temporal difference exceeds {config.TEMPORAL_TOLERANCE:.2f}"
REASON_REGIME = "regime instability"


def _next_month(month: tuple[int, int]) -> tuple[int, int]:
    year, number = month
    return (year + number // 12, number % 12 + 1)


_DEPENDENT_FIRST, _DEPENDENT_LAST = config.MERRA2_DEPENDENT_SPAN
_BREAK = _next_month(_DEPENDENT_LAST)

FLAG_CIRCULARITY = "ENP/SP regime label circularity"
FLAG_CONTEXT_ONLY = "context-only; not validation"
FLAG_MERRA2_DEPENDENT_SPAN = (
    f"MERRA-2 dependent span: OISST-forced through {_DEPENDENT_LAST[0]}-{_DEPENDENT_LAST[1]:02d}; "
    f"boundary-lineage break at {_BREAK[0]}-{_BREAK[1]:02d}"
)
# Outer folds that overlap MERRA-2's OISST-forced span: every OISST--MERRA-2
# result in them carries the dependent-span flag (manifest section 2).
MERRA2_DEPENDENT_FOLDS: tuple[str, ...] = tuple(
    fold_id
    for fold_id, first, last in config.OUTER_FOLDS
    if first <= _DEPENDENT_LAST and last >= _DEPENDENT_FIRST
)


def support_reasons(
    n_eligible_season_years: int, n_effective_blocks: int, evaluable: bool
) -> tuple[str, ...]:
    """Return why a fold is unsupported under ``P7`` (empty when supported).

    Both counts are taken after abstention. Coverage enters through
    eligibility: a month below ``COVERAGE_THRESHOLD`` is abstained, and a
    season-year with any abstained month is ineligible (R4 rule 3, ``P2-c``).
    Effective blocks are the eligible complete season-years after abstention,
    with no autocorrelation discount (``P3-a``). The two counts are therefore
    the same number, and unequal counts are rejected. The ``P2`` calendar
    counts (13 or 14 per fold) are only their maxima, so the binding floor is
    ``MIN_ELIGIBLE_SEASON_YEARS``.
    """
    if n_eligible_season_years < 0 or n_effective_blocks < 0:
        raise ValueError("season-year and block counts must be non-negative")
    if n_effective_blocks != n_eligible_season_years:
        raise ValueError(
            f"{n_effective_blocks} effective blocks for {n_eligible_season_years} eligible "
            "season-years: both are the post-abstention count (R4 rule 3, P3-a)"
        )
    reasons = []
    if n_eligible_season_years < config.MIN_ELIGIBLE_SEASON_YEARS:
        reasons.append(REASON_TOO_FEW_ELIGIBLE)
    if n_effective_blocks < config.MIN_EFFECTIVE_BLOCKS:
        reasons.append(REASON_TOO_FEW_BLOCKS)
    if not evaluable:
        reasons.append(REASON_NOT_EVALUABLE)
    return tuple(reasons)


def _check_correlation(name: str, value: float, required: bool) -> None:
    if math.isnan(value):
        if required:
            raise ValueError(f"a supported fold needs a finite {name}")
    elif not -1.0 <= value <= 1.0:
        raise ValueError(f"{name} must lie in [-1, 1] or be NaN, got {value}")


def _check_interval(lower: float, upper: float) -> None:
    if lower > upper:
        raise ValueError(f"interval lower {lower} exceeds upper {upper}")


@dataclass(frozen=True)
class SensitivityEstimate:
    """One sensitivity's Pearson estimate and ``P4`` interval in one outer fold.

    The sensitivity is the same stratum and fold on the MERRA-2 source path or
    on one crosswalk variant. NaN marks a value that is not available; the
    sensitivity can be compared only when all three values are finite.
    """

    r: float
    lower: float
    upper: float

    def __post_init__(self) -> None:
        for name in ("r", "lower", "upper"):
            _check_correlation(f"sensitivity {name}", float(getattr(self, name)), False)
        _check_interval(self.lower, self.upper)

    @property
    def available(self) -> bool:
        """Whether the estimate and both interval bounds are finite."""
        return all(math.isfinite(value) for value in (self.r, self.lower, self.upper))


@dataclass(frozen=True)
class FoldEvidence:
    """Primary-stratum evidence from one outer fold.

    ``r``, ``lower``, and ``upper`` are the Pearson estimate and its ``P4``
    bootstrap interval; ``by_rejected`` is the Benjamini--Yekutieli decision
    in the 128-test primary family (``P5-d``). ``source`` is the same stratum
    and fold on the MERRA-2 path, and ``crosswalks`` the centroid and
    full-containment variants, each with its own ``P4`` interval (``P7``).
    ``regime`` is the R2(b) outcome, required for a supported fold.
    """

    fold_id: str
    supported: bool
    unsupported_reasons: tuple[str, ...]
    r: float
    lower: float
    upper: float
    by_rejected: bool
    source: SensitivityEstimate
    crosswalks: tuple[SensitivityEstimate, SensitivityEstimate]
    regime: RegimeOutcome | None

    def __post_init__(self) -> None:
        if self.fold_id not in OUTER_FOLD_IDS:
            raise ValueError(f"unknown outer fold: {self.fold_id}")
        if self.supported == bool(self.unsupported_reasons):
            raise ValueError("a fold is supported exactly when it has no unsupported reasons")
        for name in ("r", "lower", "upper"):
            _check_correlation(name, float(getattr(self, name)), self.supported)
        _check_interval(self.lower, self.upper)
        if len(self.crosswalks) != len(SENSITIVITY_CROSSWALKS):
            raise ValueError(f"need one crosswalk estimate for each of {SENSITIVITY_CROSSWALKS}")
        if self.regime is None:
            if self.supported:
                raise ValueError("a supported fold needs its R2(b) regime outcome")
        elif not same_estimate(self.regime.full_r, self.r):
            raise ValueError(
                f"regime full_r {self.regime.full_r} is not the fold estimate {self.r}"
            )

    @property
    def sensitivities(self) -> tuple[tuple[str, SensitivityEstimate, float], ...]:
        """``(label, estimate, tolerance)`` for the source path, then each crosswalk variant."""
        estimates = (self.source, *self.crosswalks)
        return tuple(zip(SENSITIVITY_LABELS, estimates, SENSITIVITY_TOLERANCES))

    @property
    def regime_downgrade(self) -> bool:
        """Whether this fold's R2(b) check calls for a downgrade."""
        return self.regime is not None and self.regime.downgrade

    @property
    def regime_not_evaluable(self) -> bool:
        """Whether this fold's R2(b) outcome carries the not-evaluable qualifier."""
        return self.regime is not None and self.regime.qualifier is not None


@dataclass(frozen=True)
class SensitivityComparison:
    """One fold's reference estimate against one sensitivity (``P7``).

    ``difference`` (``|r_reference - r_sensitivity|``) is the raw correlation
    difference the tolerance applies to; ``fisher_z_difference``
    (``atanh(r_reference) - atanh(r_sensitivity)``) is reported alongside and
    never used in a rule. NaN means the sensitivity is not available.
    """

    fold_id: str
    sensitivity: str
    r_reference: float
    r_sensitivity: float
    difference: float
    fisher_z_difference: float
    flags: tuple[str, ...]


@dataclass(frozen=True)
class ClassifiedResult:
    """The ``P7`` class of one primary stratum, with its reasons and labels.

    ``temporal_difference`` (``|r_T1 - r_T2|``) is the raw difference the
    tolerance applies to; ``fisher_z_difference`` (``atanh(r_T1) -
    atanh(r_T2)``) is reported alongside and never used in a rule.
    ``sensitivity_comparisons`` reports the same pair for every source and
    crosswalk comparison, ``T1`` first, in :data:`SENSITIVITY_LABELS` order.
    """

    basin_id: str
    season: str
    component: str
    result_class: str
    reasons: tuple[str, ...]
    qualifiers: tuple[str, ...]
    flags: tuple[str, ...]
    temporal_difference: float
    fisher_z_difference: float
    sensitivity_comparisons: tuple[SensitivityComparison, ...]


def _fisher_z_difference(r1: float, r2: float) -> float:
    with np.errstate(divide="ignore", invalid="ignore"):
        return float(np.arctanh(r1) - np.arctanh(r2))


def _sensitivity_failures(
    fold: FoldEvidence, label: str, estimate: SensitivityEstimate, tolerance: float
) -> list[str]:
    prefix = f"{fold.fold_id}: {label}"
    if not estimate.available:
        return [f"{prefix} estimate not available"]
    failed = []
    if not fold.r * estimate.r > 0.0:
        failed.append(f"{prefix} sign does not match")
    if max(fold.lower, estimate.lower) > min(fold.upper, estimate.upper):
        failed.append(f"{prefix} intervals do not overlap")
    if abs(fold.r - estimate.r) > tolerance:
        failed.append(f"{prefix} difference exceeds {tolerance:.2f}")
    return failed


def _stability_failures(t1: FoldEvidence, t2: FoldEvidence) -> list[str]:
    """Every failed ``P7`` condition for ``replicated descriptive``, in a fixed order."""
    folds = (t1, t2)
    failed = [f"{fold.fold_id}: {REASON_BY_NOT_SURVIVED}" for fold in folds if not fold.by_rejected]
    if not t1.r * t2.r > 0.0:
        failed.append(REASON_SIGN)
    if max(t1.lower, t2.lower) > min(t1.upper, t2.upper):
        failed.append(REASON_OVERLAP)
    if abs(t1.r - t2.r) > config.TEMPORAL_TOLERANCE:
        failed.append(REASON_TEMPORAL)
    for fold in folds:
        for label, estimate, tolerance in fold.sensitivities:
            failed += _sensitivity_failures(fold, label, estimate, tolerance)
    return failed


def _comparisons(folds: tuple[FoldEvidence, ...]) -> tuple[SensitivityComparison, ...]:
    comparisons = []
    for fold in folds:
        for label, estimate, _ in fold.sensitivities:
            dependent = label == SOURCE_LABEL and fold.fold_id in MERRA2_DEPENDENT_FOLDS
            comparisons.append(
                SensitivityComparison(
                    fold_id=fold.fold_id,
                    sensitivity=label,
                    r_reference=fold.r,
                    r_sensitivity=estimate.r,
                    difference=abs(fold.r - estimate.r),
                    fisher_z_difference=_fisher_z_difference(fold.r, estimate.r),
                    flags=(FLAG_MERRA2_DEPENDENT_SPAN,) if dependent else (),
                )
            )
    return tuple(comparisons)


def classify_stratum(
    basin_id: str, season: str, component: str, t1: FoldEvidence, t2: FoldEvidence
) -> ClassifiedResult:
    """Assign the ``P7`` result class of one primary stratum.

    1. ``unsupported`` if either fold is unsupported.
    2. ``unsupported`` (``"no BY-surviving association"``) if BY survived in
       neither fold. ``P7`` names no class for this case; it is the lowest
       class, left by elimination.
    3. ``replicated descriptive`` if BY survived in both folds, the signs
       match and the intervals overlap between folds,
       ``|r_T1 - r_T2| <= TEMPORAL_TOLERANCE``, and in each fold every
       sensitivity is available, matches the reference sign, overlaps its
       interval, and differs by at most its tolerance (``SOURCE_TOLERANCE``
       or ``CROSSWALK_TOLERANCE``); then a regime downgrade in either fold
       makes it ``exploratory`` (R2(b)).
    4. Otherwise ``exploratory``, listing every failed condition.

    The R2(b) qualifier comes only from supported folds, so an unsupported
    fold's regime outcome, given or not, never changes the result.
    """
    if basin_id not in config.REPORTING_BASIN_IDS:
        raise ValueError(f"not a reporting basin: {basin_id}")
    if season not in H01_SEASON_IDS:
        raise ValueError(f"unknown H01 season: {season}")
    if component not in config.COMPONENTS:
        raise ValueError(f"unknown component: {component}")
    if (t1.fold_id, t2.fold_id) != OUTER_FOLD_IDS:
        raise ValueError(f"fold evidence must be given in order {OUTER_FOLD_IDS}")

    folds = (t1, t2)
    not_evaluable = any(f.supported and f.regime_not_evaluable for f in folds)
    qualifiers = (NOT_EVALUABLE_QUALIFIER,) if not_evaluable else ()
    flags = (FLAG_CIRCULARITY,) if basin_id in config.CIRCULARITY_FLAG_BASINS else ()

    def result(result_class: str, reasons: tuple[str, ...]) -> ClassifiedResult:
        return ClassifiedResult(
            basin_id=basin_id,
            season=season,
            component=component,
            result_class=result_class,
            reasons=reasons,
            qualifiers=qualifiers,
            flags=(*flags, FLAG_CONTEXT_ONLY),
            temporal_difference=abs(t1.r - t2.r),
            fisher_z_difference=_fisher_z_difference(t1.r, t2.r),
            sensitivity_comparisons=_comparisons(folds),
        )

    unsupported = tuple(f"{f.fold_id}: {reason}" for f in folds for reason in f.unsupported_reasons)
    if unsupported:
        return result(UNSUPPORTED, unsupported)
    if not (t1.by_rejected or t2.by_rejected):
        return result(UNSUPPORTED, (REASON_NO_BY,))
    failed = _stability_failures(t1, t2)
    if failed:
        return result(EXPLORATORY, tuple(failed))
    if any(f.regime_downgrade for f in folds):
        return result(EXPLORATORY, (REASON_REGIME,))
    return result(REPLICATED_DESCRIPTIVE, ())

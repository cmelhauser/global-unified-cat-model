"""``P7`` result classes for one H01 primary stratum, with the R2(b) downgrade.

A primary stratum is one basin x season x component on the ERA5 reference
path, season-adjusted transform, Pearson, baseline crosswalk (``P5``); its
evidence comes from both outer folds. The rules can only hold a class or
lower it: every sensitivity (MERRA-2 source, crosswalk variants, RONI regime)
enters as a necessary condition or a downgrade and can never upgrade a class
(``P5``, ``P7``, R2(b)). Results are context-only, never validation.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from scripts.h01 import config
from scripts.h01.regime import NOT_EVALUABLE_QUALIFIER, RegimeOutcome

UNSUPPORTED, EXPLORATORY, REPLICATED_DESCRIPTIVE = config.RESULT_CLASSES
OUTER_FOLD_IDS: tuple[str, ...] = tuple(fold_id for fold_id, _, _ in config.OUTER_FOLDS)
H01_SEASON_IDS: tuple[str, ...] = tuple(season_id for season_id, _ in config.SEASONS)
SENSITIVITY_CROSSWALKS: tuple[str, ...] = tuple(
    variant for variant in config.CROSSWALK_VARIANTS if variant != config.BASELINE_CROSSWALK
)

REASON_TOO_FEW_ELIGIBLE = f"fewer than {config.MIN_ELIGIBLE_SEASON_YEARS} eligible season-years"
REASON_TOO_FEW_BLOCKS = f"fewer than {config.MIN_EFFECTIVE_BLOCKS} effective blocks"
REASON_NOT_EVALUABLE = "fold not evaluable"
REASON_NO_BY = "no BY-surviving association"
REASON_BY_NOT_SURVIVED = "BY not survived"
REASON_SIGN = "sign does not match between folds"
REASON_OVERLAP = "intervals do not overlap"
REASON_TEMPORAL = f"temporal difference exceeds {config.TEMPORAL_TOLERANCE:.2f}"
REASON_REGIME = "regime instability"

FLAG_CIRCULARITY = "ENP/SP regime label circularity"
FLAG_CONTEXT_ONLY = "context-only; not validation"

# Fold estimates and their regime outcome's full-stratum estimate are the same
# Pearson statistic; this only absorbs floating-point round-off between paths.
_SAME_ESTIMATE_ABS_TOL = 1e-12


def support_reasons(
    n_eligible_season_years: int, n_effective_blocks: int, evaluable: bool
) -> tuple[str, ...]:
    """Return why a fold is unsupported under ``P7`` (empty when supported).

    Coverage enters through eligibility: a month below ``COVERAGE_THRESHOLD``
    is abstained, and a season-year with any abstained month is ineligible
    (R4 rule 3, ``P2-c``). Effective blocks are the eligible complete
    season-years after abstention, with no autocorrelation discount (``P3-a``).
    """
    if n_eligible_season_years < 0 or n_effective_blocks < 0:
        raise ValueError("season-year and block counts must be non-negative")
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


def _check_difference(name: str, value: float) -> None:
    if not (math.isnan(value) or 0.0 <= value < math.inf):
        raise ValueError(f"{name} must be a non-negative absolute difference or NaN, got {value}")


@dataclass(frozen=True)
class FoldEvidence:
    """Primary-stratum evidence from one outer fold.

    ``r``, ``lower``, and ``upper`` are the Pearson estimate and its ``P4``
    bootstrap interval; ``by_rejected`` is the Benjamini--Yekutieli decision
    in the 128-test primary family (``P5-d``). ``source_difference`` is
    ``|r_ERA5 - r_MERRA-2|`` and ``crosswalk_differences`` are ``|r_baseline -
    r_variant|`` for the centroid and full-containment variants, all raw
    correlation differences (``P7``); NaN means the sensitivity is not
    available. ``regime`` is the R2(b) outcome, required for a supported fold.
    """

    fold_id: str
    supported: bool
    unsupported_reasons: tuple[str, ...]
    r: float
    lower: float
    upper: float
    by_rejected: bool
    source_difference: float
    crosswalk_differences: tuple[float, float]
    regime: RegimeOutcome | None

    def __post_init__(self) -> None:
        if self.fold_id not in OUTER_FOLD_IDS:
            raise ValueError(f"unknown outer fold: {self.fold_id}")
        if self.supported == bool(self.unsupported_reasons):
            raise ValueError("a fold is supported exactly when it has no unsupported reasons")
        for name in ("r", "lower", "upper"):
            _check_correlation(name, float(getattr(self, name)), self.supported)
        if self.lower > self.upper:
            raise ValueError(f"interval lower {self.lower} exceeds upper {self.upper}")
        _check_difference("source_difference", self.source_difference)
        if len(self.crosswalk_differences) != len(SENSITIVITY_CROSSWALKS):
            raise ValueError(f"need one crosswalk difference for each of {SENSITIVITY_CROSSWALKS}")
        for variant, difference in zip(SENSITIVITY_CROSSWALKS, self.crosswalk_differences):
            _check_difference(f"{variant} crosswalk difference", difference)
        if self.regime is None:
            if self.supported:
                raise ValueError("a supported fold needs its R2(b) regime outcome")
        elif not _same_estimate(self.regime.full_r, self.r):
            raise ValueError(
                f"regime full_r {self.regime.full_r} is not the fold estimate {self.r}"
            )

    @property
    def regime_downgrade(self) -> bool:
        """Whether this fold's R2(b) check calls for a downgrade."""
        return self.regime is not None and self.regime.downgrade

    @property
    def regime_not_evaluable(self) -> bool:
        """Whether this fold's R2(b) outcome carries the not-evaluable qualifier."""
        return self.regime is not None and self.regime.qualifier is not None


@dataclass(frozen=True)
class ClassifiedResult:
    """The ``P7`` class of one primary stratum, with its reasons and labels.

    ``temporal_difference`` (``|r_T1 - r_T2|``) is the raw difference the
    tolerance applies to; ``fisher_z_difference`` (``atanh(r_T1) -
    atanh(r_T2)``) is reported alongside and never used in a rule.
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


def _same_estimate(a: float, b: float) -> bool:
    both_missing = math.isnan(a) and math.isnan(b)
    return both_missing or math.isclose(a, b, rel_tol=0.0, abs_tol=_SAME_ESTIMATE_ABS_TOL)


def _tolerance_failures(label: str, difference: float, tolerance: float) -> list[str]:
    if math.isnan(difference):
        return [f"{label} difference not available"]
    if difference > tolerance:
        return [f"{label} difference exceeds {tolerance:.2f}"]
    return []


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
        failed += _tolerance_failures(
            f"{fold.fold_id}: source", fold.source_difference, config.SOURCE_TOLERANCE
        )
        for variant, difference in zip(SENSITIVITY_CROSSWALKS, fold.crosswalk_differences):
            failed += _tolerance_failures(
                f"{fold.fold_id}: {variant} crosswalk", difference, config.CROSSWALK_TOLERANCE
            )
    return failed


def _fisher_z_difference(r1: float, r2: float) -> float:
    with np.errstate(divide="ignore", invalid="ignore"):
        return float(np.arctanh(r1) - np.arctanh(r2))


def classify_stratum(
    basin_id: str, season: str, component: str, t1: FoldEvidence, t2: FoldEvidence
) -> ClassifiedResult:
    """Assign the ``P7`` result class of one primary stratum.

    1. ``unsupported`` if either fold is unsupported.
    2. ``unsupported`` (``"no BY-surviving association"``) if BY survived in
       neither fold.
    3. ``replicated descriptive`` if BY survived in both folds, the signs
       match, the intervals overlap, ``|r_T1 - r_T2| <= TEMPORAL_TOLERANCE``,
       and in both folds the source difference is at most
       ``SOURCE_TOLERANCE`` and both crosswalk differences at most
       ``CROSSWALK_TOLERANCE``; then a regime downgrade in either fold makes
       it ``exploratory`` (R2(b)).
    4. Otherwise ``exploratory``, listing every failed condition.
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
    qualifiers = (NOT_EVALUABLE_QUALIFIER,) if any(f.regime_not_evaluable for f in folds) else ()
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

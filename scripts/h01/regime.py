"""RONI phase labels and the R2(b) leave-one-phase-out regime check.

Implements label rule ``H01-T-RONI-PHASE-v1`` (lineage arrow ``L-RONI-03``)
and the downgrade-only regime sensitivity that R2 option (b) adds as ``P6``.
RONI is a stratifying label only, never an association variable. The phase
rule is CPC's five-consecutive-overlapping-season classification at
``REGIME_THRESHOLD_C``. Two details are *to verify* against CPC's published
colouring and the frozen RONI asset at Stage B: whether the threshold is
``>=`` (as here) or ``>``, and whether it applies to values at the 0.1 °C
precision CPC classifies at. The values are compared here exactly as given;
if the frozen asset carries more decimals, the rounding decision is recorded
as a manifest revision before Stage D.

Episodes are classified on the whole frozen table, before any season-year is
selected, so a run that starts before 1982 is still counted in full.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass

import numpy as np
from numpy.typing import ArrayLike, NDArray

from scripts.h01 import config

TRANSFORM_ID = "H01-T-RONI-PHASE-v1"

# CPC overlapping three-month seasons, by centre month (January first). The
# chronological order is (y, DJF), (y, JFM), ..., (y, NDJ), (y + 1, DJF).
CPC_SEASONS: tuple[str, ...] = (
    "DJF",
    "JFM",
    "FMA",
    "MAM",
    "AMJ",
    "MJJ",
    "JJA",
    "JAS",
    "ASO",
    "SON",
    "OND",
    "NDJ",
)
H01_SEASON_IDS: tuple[str, ...] = tuple(season_id for season_id, _ in config.SEASONS)

EL_NINO = "el_nino"
LA_NINA = "la_nina"
NEUTRAL = "neutral"
PHASES: tuple[str, ...] = (EL_NINO, LA_NINA, NEUTRAL)
EXCLUDED_PHASES: tuple[str, ...] = (EL_NINO, LA_NINA)

NOT_EVALUABLE_QUALIFIER = "regime stability not evaluable"
REASON_TOO_FEW_REMAINING = (
    f"fewer than {config.REGIME_MIN_REMAINING_SEASON_YEARS} season-years remain"
)
REASON_FULL_R_NOT_FINITE = "full-stratum estimate is not finite"
REASON_EXCLUDED_R_NOT_FINITE = "re-estimate is not finite"

# Two values of the same Pearson statistic on the same months; this only absorbs
# floating-point round-off between code paths.
SAME_ESTIMATE_ABS_TOL = 1e-12

Estimator = Callable[[NDArray[np.float64], NDArray[np.float64]], float]
CpcKey = tuple[int, str]


def same_estimate(a: float, b: float) -> bool:
    """Whether ``a`` and ``b`` are the same estimate (both NaN, or equal to round-off)."""
    if math.isnan(a) or math.isnan(b):
        return math.isnan(a) and math.isnan(b)
    return math.isclose(a, b, rel_tol=0.0, abs_tol=SAME_ESTIMATE_ABS_TOL)


def _check_correlation(name: str, value: float) -> None:
    if not (math.isnan(value) or -1.0 <= value <= 1.0):
        raise ValueError(f"{name} must lie in [-1, 1] or be NaN, got {value}")


def _chronological_index(key: CpcKey) -> int:
    year, season = key
    if isinstance(year, bool) or not isinstance(year, int) or season not in CPC_SEASONS:
        raise ValueError(f"invalid RONI key {key!r}: need (int year, CPC season code)")
    return 12 * year + CPC_SEASONS.index(season)


def classify_episodes(values: Mapping[CpcKey, float]) -> dict[CpcKey, str]:
    """Label every RONI season ``el_nino``, ``la_nina``, or ``neutral`` (``L-RONI-03``).

    A season is warm if its value is at least ``+REGIME_THRESHOLD_C`` and cold
    if at most ``-REGIME_THRESHOLD_C``. It is in an episode only inside a run
    of at least ``REGIME_MIN_CONSECUTIVE_SEASONS`` consecutive warm (or cold)
    seasons, so a neutral season ends a run. A missing season, absent or NaN,
    breaks a run and gets no label; an infinite value is invalid.
    """
    ordered = sorted(values, key=_chronological_index)
    labels: dict[CpcKey, str] = {}
    run: list[CpcKey] = []
    run_sign = 0
    previous_index: int | None = None

    def close_run() -> None:
        if len(run) >= config.REGIME_MIN_CONSECUTIVE_SEASONS:
            phase = EL_NINO if run_sign > 0 else LA_NINA
            labels.update(dict.fromkeys(run, phase))
        run.clear()

    for key in ordered:
        value = float(values[key])
        if math.isnan(value):
            continue
        if math.isinf(value):
            raise ValueError(f"RONI value for {key!r} is not finite: {value}")
        index = _chronological_index(key)
        sign = 0
        if value >= config.REGIME_THRESHOLD_C:
            sign = 1
        elif value <= -config.REGIME_THRESHOLD_C:
            sign = -1
        labels[key] = NEUTRAL
        contiguous = previous_index is not None and index == previous_index + 1
        if sign != run_sign or not contiguous:
            close_run()
            run_sign = sign
        if sign:
            run.append(key)
        previous_index = index
    close_run()
    return labels


def season_year_phase(phases: Mapping[CpcKey, str], season_id: str, season_year: int) -> str:
    """Return the phase of one H01 season-year (R2(b)).

    The H01 season maps to the CPC column of the same name in row
    ``season_year``: H01 ``DJF`` season-year ``y`` is CPC row ``y`` ``DJF``,
    December ``y - 1`` to February ``y`` (``P2``).
    """
    if season_id not in H01_SEASON_IDS:
        raise ValueError(f"unknown H01 season: {season_id}")
    key = (season_year, season_id)
    if key not in phases:
        raise ValueError(f"no RONI phase for season-year {season_year} {season_id}")
    phase = phases[key]
    if phase not in PHASES:
        raise ValueError(f"unknown RONI phase {phase!r} for {season_year} {season_id}")
    return phase


@dataclass(frozen=True)
class PhaseCheck:
    """One leave-one-phase-out re-estimate (R2(b)).

    Every outcome is derived from the stored values, so a check can never
    report a result its numbers do not support. The check is not evaluable
    when fewer than ``REGIME_MIN_REMAINING_SEASON_YEARS`` season-years remain,
    ``full_r`` is NaN, or the re-estimate is NaN. Otherwise it is unstable on a
    sign flip (``r_excluded * full_r < 0``) or a difference from ``full_r``
    beyond ``TEMPORAL_TOLERANCE``. ``r_excluded`` is NaN whenever the
    re-estimate is not computed.
    """

    excluded_phase: str
    n_remaining: int
    full_r: float
    r_excluded: float

    def __post_init__(self) -> None:
        if self.excluded_phase not in EXCLUDED_PHASES:
            raise ValueError(f"unknown excluded phase: {self.excluded_phase}")
        count = self.n_remaining
        if isinstance(count, bool) or not isinstance(count, int) or count < 0:
            raise ValueError(f"n_remaining must be a non-negative int, got {count!r}")
        _check_correlation("full_r", self.full_r)
        _check_correlation("r_excluded", self.r_excluded)
        computed = count >= config.REGIME_MIN_REMAINING_SEASON_YEARS and not math.isnan(self.full_r)
        if not computed and not math.isnan(self.r_excluded):
            raise ValueError(
                "a re-estimate exists only with at least "
                f"{config.REGIME_MIN_REMAINING_SEASON_YEARS} remaining season-years "
                "and a finite full-stratum estimate"
            )

    @property
    def not_evaluable_reason(self) -> str | None:
        """Why the check could not be compared with the full estimate (``None`` if it could)."""
        if self.n_remaining < config.REGIME_MIN_REMAINING_SEASON_YEARS:
            return REASON_TOO_FEW_REMAINING
        if math.isnan(self.full_r):
            return REASON_FULL_R_NOT_FINITE
        if math.isnan(self.r_excluded):
            return REASON_EXCLUDED_R_NOT_FINITE
        return None

    @property
    def evaluable(self) -> bool:
        """Whether the re-estimate could be compared with the full estimate."""
        return self.not_evaluable_reason is None

    @property
    def sign_flip(self) -> bool:
        """Whether an evaluable re-estimate has the opposite sign (``r_excl * full_r < 0``)."""
        return self.evaluable and self.r_excluded * self.full_r < 0.0

    @property
    def beyond_tolerance(self) -> bool:
        """Whether an evaluable re-estimate differs by more than ``TEMPORAL_TOLERANCE``."""
        return self.evaluable and abs(self.r_excluded - self.full_r) > config.TEMPORAL_TOLERANCE

    @property
    def unstable(self) -> bool:
        """A sign flip or a difference beyond ``TEMPORAL_TOLERANCE``."""
        return self.sign_flip or self.beyond_tolerance


@dataclass(frozen=True)
class RegimeOutcome:
    """Both R2(b) checks of one primary stratum in one outer fold."""

    full_r: float
    checks: tuple[PhaseCheck, ...]

    def __post_init__(self) -> None:
        if tuple(check.excluded_phase for check in self.checks) != EXCLUDED_PHASES:
            raise ValueError(f"checks must cover {EXCLUDED_PHASES} in that order")
        for check in self.checks:
            both_missing = math.isnan(check.full_r) and math.isnan(self.full_r)
            if not (both_missing or check.full_r == self.full_r):
                raise ValueError(
                    f"{check.excluded_phase} check full_r {check.full_r} "
                    f"is not the outcome full_r {self.full_r}"
                )

    @property
    def downgrade(self) -> bool:
        """Whether any evaluable check is unstable (downgrade-only)."""
        return any(check.unstable for check in self.checks)

    @property
    def qualifier(self) -> str | None:
        """``"regime stability not evaluable"`` if any check is not evaluable."""
        if all(check.evaluable for check in self.checks):
            return None
        return NOT_EVALUABLE_QUALIFIER

    def check(self, excluded_phase: str) -> PhaseCheck:
        """Return the check that excluded ``excluded_phase``."""
        for candidate in self.checks:
            if candidate.excluded_phase == excluded_phase:
                return candidate
        raise ValueError(f"unknown excluded phase: {excluded_phase}")


def _blocks(name: str, blocks: ArrayLike) -> NDArray[np.float64]:
    array = np.asarray(blocks, dtype=np.float64)
    if array.ndim != 2 or array.shape[1] != 3:
        raise ValueError(f"{name} must have shape (n_blocks, 3), got {array.shape}")
    if not np.isfinite(array).all():
        raise ValueError(f"{name} must be finite: an eligible season-year is complete (P2-c)")
    return array


def _estimate(estimator: Estimator, x: NDArray[np.float64], y: NDArray[np.float64]) -> float:
    value = float(estimator(x.ravel(), y.ravel()))
    _check_correlation("estimator result", value)
    return value


def regime_check(
    x_blocks: ArrayLike,
    y_blocks: ArrayLike,
    block_phases: Sequence[str],
    full_r: float,
    estimator: Estimator,
) -> RegimeOutcome:
    """Re-estimate one primary stratum without each ENSO phase (R2(b), ``P6``).

    ``x_blocks`` and ``y_blocks`` hold the three finite months of each eligible
    season-year in season-year order; ``block_phases`` labels each block.
    ``full_r`` is the full-stratum estimate the re-estimates are compared with:
    it must equal ``estimator`` on all blocks, which is checked. For El Nino,
    then La Nina, the blocks of that phase are dropped and the rest
    re-estimated; see :class:`PhaseCheck` for when a check is not evaluable
    (a qualifier, never a downgrade) or unstable.
    """
    x = _blocks("x_blocks", x_blocks)
    y = _blocks("y_blocks", y_blocks)
    if x.shape != y.shape:
        raise ValueError(f"x_blocks {x.shape} and y_blocks {y.shape} differ in shape")
    if len(block_phases) != x.shape[0]:
        raise ValueError(f"{len(block_phases)} block phases for {x.shape[0]} blocks")
    unknown = sorted(set(block_phases) - set(PHASES))
    if unknown:
        raise ValueError(f"unknown RONI phases: {unknown}")
    full_r = float(full_r)
    _check_correlation("full_r", full_r)
    recomputed = _estimate(estimator, x, y)
    if not same_estimate(recomputed, full_r):
        raise ValueError(f"full_r {full_r} is not the estimator on all blocks ({recomputed})")

    checks: list[PhaseCheck] = []
    for excluded in EXCLUDED_PHASES:
        keep = np.array([phase != excluded for phase in block_phases], dtype=bool)
        n_remaining = int(keep.sum())
        r_excluded = math.nan
        if n_remaining >= config.REGIME_MIN_REMAINING_SEASON_YEARS and not math.isnan(full_r):
            r_excluded = _estimate(estimator, x[keep], y[keep])
        checks.append(PhaseCheck(excluded, n_remaining, full_r, r_excluded))
    return RegimeOutcome(full_r, tuple(checks))

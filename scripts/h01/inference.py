"""H01 inference: correlations, block bootstrap, block-permutation null, BY (Stage A).

Implements the owner-accepted statistical lock of the H01 execution manifest
(docs/GF4_DP_01_EXECUTION_MANIFEST.md): same-month Pearson primary and Spearman
robustness estimators, the `P4` season-year block bootstrap with a Fisher-``z``
percentile interval, the R1 block-permutation null ``H01-NULL-BLOCKPERM-v1``,
the `P5-d` Benjamini--Yekutieli procedure, and the section 4 per-stratum PCG64
generators. Frozen values come from :mod:`scripts.h01.config`.

A stratum's inputs are ``x_blocks`` (SST) and ``y_blocks`` (wind): float64
arrays of shape ``(n_blocks, 3)`` holding the three months of each eligible
season-year (`P2-a`, `P2-c`), in season-year order. Every estimate uses all
``3 * n_blocks`` months. Non-finite values are never dropped or filled: any
non-finite month makes that estimate undefined (NaN).
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

import numpy as np
from numpy.typing import ArrayLike, NDArray
from scipy.stats import rankdata

from scripts.h01 import config

FloatArray = NDArray[np.float64]
Estimator = Callable[[FloatArray, FloatArray], float]

# Numerical guards stated by the Stage A specification (not manifest-frozen and not
# in the configuration digest; recorded for review).
MIN_POINTS = 3  # fewer paired months than this leaves a correlation undefined
FISHER_Z_CLIP = 1e-12  # r* is clipped to [-1 + clip, 1 - clip] before arctanh
# R1 counts |r*| >= |r_obs| in exact arithmetic. A replicate that ties r_obs
# mathematically can land a few ulps below it in floating point (Spearman rho on
# block-permuted ranks is discrete, so such ties are common), so the comparison
# is |r*| >= |r_obs| - tolerance. Distinct Spearman values on at most 42 months
# differ by about 1e-5 or more, so the guard counts exactly the ties.
PERMUTATION_TIE_TOLERANCE = 1e-12

MONTHS_PER_BLOCK = len(config.SEASONS[0][1])
SEASON_IDS: tuple[str, ...] = tuple(season for season, _ in config.SEASONS)
OUTER_FOLD_IDS: tuple[str, ...] = tuple(fold for fold, _, _ in config.OUTER_FOLDS)


@dataclass(frozen=True)
class BootstrapResult:
    """`P4` block-bootstrap outcome for one stratum result."""

    estimate: float
    lower: float
    upper: float
    n_degenerate: int
    replicates: int
    level: float


@dataclass(frozen=True)
class PermutationResult:
    """R1 block-permutation outcome (``H01-NULL-BLOCKPERM-v1``) for one stratum result."""

    observed: float
    pvalue: float
    n_degenerate: int
    replicates: int
    null_id: str = config.NULL_ID


def _pearson_rows(x: FloatArray, y: FloatArray) -> FloatArray:
    """Row-wise Pearson r of two ``(k, m)`` arrays; NaN where undefined.

    Undefined: fewer than :data:`MIN_POINTS` columns, any non-finite value in
    the row, or zero variance (all values identical) in either row. Deviations
    are scaled by their maximum magnitude before squaring so that tiny or large
    values neither underflow nor overflow.
    """
    rows, points = x.shape
    if points < MIN_POINTS:
        return np.full(rows, np.nan)
    finite = np.isfinite(x).all(axis=1) & np.isfinite(y).all(axis=1)
    varying = (x != x[:, :1]).any(axis=1) & (y != y[:, :1]).any(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        xc = x - x.mean(axis=1, keepdims=True)
        yc = y - y.mean(axis=1, keepdims=True)
        xc /= np.abs(xc).max(axis=1, keepdims=True)
        yc /= np.abs(yc).max(axis=1, keepdims=True)
        sxy = (xc * yc).sum(axis=1)
        r = sxy / np.sqrt((xc * xc).sum(axis=1) * (yc * yc).sum(axis=1))
    r = np.clip(r, -1.0, 1.0)
    r[~(finite & varying)] = np.nan
    return r


def _spearman_rows(x: FloatArray, y: FloatArray) -> FloatArray:
    """Row-wise Spearman rho (Pearson r of average ranks); NaN where undefined."""
    finite = np.isfinite(x).all(axis=1) & np.isfinite(y).all(axis=1)
    rho = _pearson_rows(
        np.asarray(rankdata(x, method="average", axis=1), dtype=np.float64),
        np.asarray(rankdata(y, method="average", axis=1), dtype=np.float64),
    )
    rho[~finite] = np.nan
    return rho


def _as_series_pair(x: ArrayLike, y: ArrayLike) -> tuple[FloatArray, FloatArray]:
    """Return ``x`` and ``y`` as contiguous float64 1-D arrays of equal length."""
    xa = np.asarray(x, dtype=np.float64)
    ya = np.asarray(y, dtype=np.float64)
    if xa.ndim != 1 or ya.ndim != 1:
        raise ValueError(f"x and y must be 1-D arrays, got shapes {xa.shape} and {ya.shape}")
    if xa.shape != ya.shape:
        raise ValueError(f"shape mismatch: x {xa.shape} versus y {ya.shape}")
    return np.ascontiguousarray(xa), np.ascontiguousarray(ya)


def pearson(x: ArrayLike, y: ArrayLike) -> float:
    """Same-month Pearson r (primary measure, `P5-a`); NaN if undefined."""
    xa, ya = _as_series_pair(x, y)
    return float(_pearson_rows(xa[None, :], ya[None, :])[0])


def spearman(x: ArrayLike, y: ArrayLike) -> float:
    """Same-month Spearman rho with average ranks for ties (robustness); NaN if undefined."""
    xa, ya = _as_series_pair(x, y)
    return float(_spearman_rows(xa[None, :], ya[None, :])[0])


def _estimate_rows(estimator: Estimator, x_rows: FloatArray, y_rows: FloatArray) -> FloatArray:
    """Apply ``estimator`` to each row pair, vectorized for the built-in measures."""
    if estimator is pearson:
        return _pearson_rows(x_rows, y_rows)
    if estimator is spearman:
        return _spearman_rows(x_rows, y_rows)
    return np.array([estimator(xr, yr) for xr, yr in zip(x_rows, y_rows)], dtype=np.float64)


def _as_blocks(x_blocks: ArrayLike, y_blocks: ArrayLike) -> tuple[FloatArray, FloatArray]:
    """Validate and return the stratum's season-year blocks (`P2-a`) as float64."""
    xb = np.asarray(x_blocks, dtype=np.float64)
    yb = np.asarray(y_blocks, dtype=np.float64)
    if xb.ndim != 2 or xb.shape[1] != MONTHS_PER_BLOCK:
        raise ValueError(f"x_blocks must have shape (n_blocks, {MONTHS_PER_BLOCK}), got {xb.shape}")
    if yb.shape != xb.shape:
        raise ValueError(f"block shape mismatch: x {xb.shape} versus y {yb.shape}")
    if xb.shape[0] == 0:
        raise ValueError("at least one season-year block is required")
    return np.ascontiguousarray(xb), np.ascontiguousarray(yb)


def _check_replicates(replicates: object) -> int:
    """Return ``replicates`` as a Python ``int`` (``int`` or NumPy integer, at least 1)."""
    if isinstance(replicates, bool) or not isinstance(replicates, (int, np.integer)):
        raise ValueError(f"replicates must be an integer, got {replicates!r}")
    if replicates < 1:
        raise ValueError(f"replicates must be at least 1, got {replicates}")
    return int(replicates)


def stratum_generator(kind: str, basin: str, season: str, fold: str) -> np.random.Generator:
    """Return a FRESH PCG64 generator seeded from the stratum label (section 4).

    ``Generator(PCG64(SeedSequence(seed)))`` with ``seed`` from
    :func:`scripts.h01.config.stratum_seed`; one fresh generator per stratum x
    path x transform x measure x crosswalk result, always from the stratum's
    seed. ``kind`` is ``block-bootstrap`` (`P4`) or ``block-permutation`` (R1).
    Only the 64 seed strata (reporting basin x season x outer fold) are valid.
    """
    if basin not in config.REPORTING_BASIN_IDS:
        raise ValueError(f"unknown reporting basin: {basin!r}")
    if season not in SEASON_IDS:
        raise ValueError(f"unknown season: {season!r}")
    if fold not in OUTER_FOLD_IDS:
        raise ValueError(f"unknown outer fold: {fold!r}")
    seed = config.stratum_seed(kind, basin, season, fold)
    bit_generator = getattr(np.random, config.BIT_GENERATOR)
    return np.random.Generator(bit_generator(np.random.SeedSequence(seed)))


def bootstrap_interval(
    x_blocks: ArrayLike,
    y_blocks: ArrayLike,
    generator: np.random.Generator,
    replicates: int | np.integer[Any] = config.BOOTSTRAP_REPLICATES,
    level: float = config.INTERVAL_LEVEL,
    estimator: Estimator = pearson,
) -> BootstrapResult:
    """`P4` non-overlapping season-year block bootstrap with a Fisher-``z`` interval.

    Draws once ``idx = generator.integers(0, n, size=(replicates, n))``;
    replicate ``k`` resamples whole blocks ``idx[k]`` with replacement and
    re-estimates on all of their months. ``z* = arctanh(clip(r*))``; the
    interval is ``tanh`` of the lower and upper ``(1 - level) / 2`` percentiles
    of the finite ``z*`` (``numpy.percentile``, linear method; the percentile
    ranks are rounded to 10 decimals so 0.95 gives exactly 2.5 and 97.5).
    Replicates with ``|r*| = 1`` are clipped, never dropped. Non-finite
    replicates are excluded and counted in ``n_degenerate``. The interval is
    NaN when the estimate on the original data is undefined or no replicate is
    finite. These two NaN rules are interpretations: `P4` is silent on them.
    """
    xb, yb = _as_blocks(x_blocks, y_blocks)
    replicates = _check_replicates(replicates)
    if not 0.0 < level < 1.0:
        raise ValueError(f"level must lie strictly between 0 and 1, got {level}")
    n_blocks = xb.shape[0]
    months = n_blocks * MONTHS_PER_BLOCK
    estimate = float(estimator(xb.ravel(), yb.ravel()))
    idx = generator.integers(0, n_blocks, size=(replicates, n_blocks))
    r_star = _estimate_rows(
        estimator, xb[idx].reshape(replicates, months), yb[idx].reshape(replicates, months)
    )
    finite = np.isfinite(r_star)
    z_star = np.arctanh(np.clip(r_star[finite], -1.0 + FISHER_Z_CLIP, 1.0 - FISHER_Z_CLIP))
    lower = upper = float("nan")
    if np.isfinite(estimate) and z_star.size > 0:
        tail = round(50.0 * (1.0 - level), 10)
        z_lower, z_upper = np.percentile(z_star, [tail, 100.0 - tail])
        lower, upper = float(np.tanh(z_lower)), float(np.tanh(z_upper))
    return BootstrapResult(
        estimate=estimate,
        lower=lower,
        upper=upper,
        n_degenerate=int(r_star.size - np.count_nonzero(finite)),
        replicates=replicates,
        level=level,
    )


def permutation_pvalue(
    x_blocks: ArrayLike,
    y_blocks: ArrayLike,
    generator: np.random.Generator,
    replicates: int | np.integer[Any] = config.PERMUTATION_REPLICATES,
    estimator: Estimator = pearson,
) -> PermutationResult:
    """R1 two-sided block-permutation p-value (``H01-NULL-BLOCKPERM-v1``).

    For each replicate in order, ``perm = generator.permutation(n)`` (one call
    per replicate) reorders the wind series' season-year blocks relative to SST
    and ``r* = estimator(x_blocks.ravel(), y_blocks[perm].ravel())``. Then
    ``p = (1 + #{|r*| >= |r_obs| - 1e-12}) / (1 + replicates)``: the manifest's
    inclusive count, with the specification's guard
    (:data:`PERMUTATION_TIE_TOLERANCE`) so that a replicate tied with ``r_obs``
    in exact arithmetic still counts when its floating-point value lands a few
    ulps below. Non-finite ``r*`` never count as extreme and are reported in
    ``n_degenerate``. An undefined observed estimate gives a NaN p-value.
    """
    xb, yb = _as_blocks(x_blocks, y_blocks)
    replicates = _check_replicates(replicates)
    n_blocks = xb.shape[0]
    months = n_blocks * MONTHS_PER_BLOCK
    x_flat = xb.ravel()
    observed = float(estimator(x_flat, yb.ravel()))
    perms = np.stack([generator.permutation(n_blocks) for _ in range(replicates)])
    r_star = _estimate_rows(
        estimator,
        np.broadcast_to(x_flat, (replicates, months)),
        yb[perms].reshape(replicates, months),
    )
    n_degenerate = int(r_star.size - np.count_nonzero(np.isfinite(r_star)))
    pvalue = float("nan")
    if np.isfinite(observed):
        extreme = np.count_nonzero(np.abs(r_star) >= abs(observed) - PERMUTATION_TIE_TOLERANCE)
        pvalue = (1.0 + float(extreme)) / (1.0 + float(replicates))
    return PermutationResult(
        observed=observed, pvalue=pvalue, n_degenerate=n_degenerate, replicates=replicates
    )


def benjamini_yekutieli(pvalues: ArrayLike, q: float = config.FDR_Q) -> NDArray[np.bool_]:
    """`P5-d` Benjamini--Yekutieli step-up rejections at level ``q``.

    ``m = len(pvalues)`` and ``c(m) = sum(1/i, i = 1..m)``; with the p-values
    sorted ascending (stable), find the largest ``k`` with
    ``p_(k) <= k * q / (m * c(m))`` and reject the ``k`` smallest. A missing
    (NaN) p-value counts toward ``m`` as ``p = 1`` and is never rejected, so the
    family keeps its predeclared size (an interpretation: `P5-d` is silent on
    missing p-values). Returns a boolean mask in input order.
    """
    p = np.asarray(pvalues, dtype=np.float64)
    if p.ndim != 1:
        raise ValueError(f"pvalues must be a 1-D array, got shape {p.shape}")
    if not 0.0 < q <= 1.0:
        raise ValueError(f"q must lie in (0, 1], got {q}")
    missing = np.isnan(p)
    present = p[~missing]
    if np.any((present < 0.0) | (present > 1.0)):
        raise ValueError("p-values must lie in [0, 1] or be NaN")
    m = p.size
    harmonic = float(np.sum(1.0 / np.arange(1, m + 1)))
    filled = np.where(missing, 1.0, p)
    order = np.argsort(filled, kind="stable")
    ranks = np.arange(1, m + 1)
    passing = filled[order] <= ranks * q / (m * harmonic)
    k = int(np.max(np.flatnonzero(passing) + 1, initial=0))
    reject = np.zeros(m, dtype=bool)
    reject[order[:k]] = True
    reject[missing] = False
    return reject

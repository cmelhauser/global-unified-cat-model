"""Tests for H01 inference (synthetic; no data access)."""

from __future__ import annotations

import time
from collections.abc import Callable

import numpy as np
import pytest
from numpy.typing import ArrayLike
from scipy import stats

from scripts.h01 import config, inference
from scripts.h01.inference import (
    benjamini_yekutieli,
    bootstrap_interval,
    pearson,
    permutation_pvalue,
    spearman,
    stratum_generator,
)

PublicEstimator = Callable[[ArrayLike, ArrayLike], float]
FISHER_Z_BOUND = 1.0 - 1e-12  # spec Module D: r* is clipped to [-1 + 1e-12, 1 - 1e-12]


def _blocks(seed: int, n_blocks: int = 14, slope: float = 0.4) -> tuple[np.ndarray, np.ndarray]:
    """Synthetic SST and wind season-year blocks with a linear association."""
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(n_blocks, 3))
    y = slope * x + rng.normal(size=(n_blocks, 3))
    return x, y


def _fisher_interval(
    r_star: np.ndarray, low: float = 2.5, high: float = 97.5
) -> tuple[float, float]:
    finite = r_star[np.isfinite(r_star)]
    z = np.arctanh(np.clip(finite, -1.0 + 1e-12, 1.0 - 1e-12))
    z_low, z_high = np.percentile(z, [low, high])
    return float(np.tanh(z_low)), float(np.tanh(z_high))


# Correlation estimators ------------------------------------------------------


@pytest.mark.parametrize("size", [3, 7, 42, 200])
@pytest.mark.parametrize("seed", [0, 1, 2])
def test_pearson_and_spearman_match_scipy(size: int, seed: int) -> None:
    rng = np.random.default_rng(seed)
    x = rng.normal(size=size)
    y = 0.3 * x + rng.normal(size=size)
    assert pearson(x, y) == pytest.approx(stats.pearsonr(x, y).statistic, abs=1e-12)
    assert spearman(x, y) == pytest.approx(stats.spearmanr(x, y).statistic, abs=1e-12)


@pytest.mark.parametrize("seed", [3, 4, 5])
def test_spearman_uses_average_ranks_for_ties(seed: int) -> None:
    rng = np.random.default_rng(seed)
    x = rng.integers(0, 4, size=40).astype(float)
    y = x + rng.integers(0, 3, size=40)
    assert len(np.unique(x)) < x.size
    assert spearman(x, y) == pytest.approx(stats.spearmanr(x, y).statistic, abs=1e-12)
    ranks_x = stats.rankdata(x, method="average")
    ranks_y = stats.rankdata(y, method="average")
    assert spearman(x, y) == pytest.approx(pearson(ranks_x, ranks_y), abs=1e-15)


def test_perfect_associations_are_clipped_to_unit() -> None:
    x = np.array([0.1, 0.7, -0.3, 2.2, 1.9])
    assert pearson(x, 2.0 * x + 1.0) == 1.0
    assert pearson(x, -3.0 * x) == -1.0
    assert spearman(x, np.exp(x)) == 1.0
    assert spearman(x, -(x**3)) == -1.0


def test_correlations_are_stable_at_extreme_magnitudes() -> None:
    rng = np.random.default_rng(6)
    x = rng.normal(size=30)
    y = 0.5 * x + rng.normal(size=30)
    reference = pearson(x, y)
    assert pearson(x * 1e-200, y * 1e-200) == pytest.approx(reference, abs=1e-12)
    assert pearson(x * 1e150, y * 1e-150) == pytest.approx(reference, abs=1e-12)
    assert spearman(x * 1e-200, y) == pytest.approx(spearman(x, y), abs=1e-15)


@pytest.mark.parametrize("estimator", [pearson, spearman])
@pytest.mark.parametrize(
    ("x", "y"),
    [
        ([], []),
        ([1.0], [2.0]),
        ([1.0, 2.0], [2.0, 1.0]),
        ([0.1, 0.1, 0.1, 0.1], [1.0, 2.0, 3.0, 4.0]),
        ([1.0, 2.0, 3.0, 4.0], [5.0, 5.0, 5.0, 5.0]),
        ([1.0, np.nan, 3.0, 4.0], [1.0, 2.0, 3.0, 4.0]),
        ([1.0, 2.0, 3.0, 4.0], [1.0, 2.0, np.inf, 4.0]),
        ([-np.inf, 2.0, 3.0, 4.0], [1.0, 2.0, 3.0, 4.0]),
    ],
)
def test_degenerate_correlations_are_nan(
    estimator: PublicEstimator, x: list[float], y: list[float]
) -> None:
    assert np.isnan(estimator(np.asarray(x), np.asarray(y)))


@pytest.mark.parametrize("estimator", [pearson, spearman])
@pytest.mark.parametrize(
    ("constant", "varying"),
    [
        ([0.1, 0.1, 0.1], [1.0, 2.0, 3.0]),
        ([0.1] * 6, [0.3, -1.2, 0.8, 1.5, 0.2, 2.1]),
        ([0.1] * 7, [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0]),
    ],
)
def test_constant_series_with_an_inexact_mean_is_nan(
    estimator: PublicEstimator, constant: list[float], varying: list[float]
) -> None:
    # The float mean of these constants differs from the constant, so the centred
    # values are tiny but non-zero and 0/0 never happens: only the zero-variance
    # rule makes the correlation undefined, on either side.
    assert float(np.mean(constant)) != constant[0]
    assert np.isnan(estimator(np.asarray(constant), np.asarray(varying)))
    assert np.isnan(estimator(np.asarray(varying), np.asarray(constant)))


@pytest.mark.parametrize("estimator", [pearson, spearman])
def test_correlation_shape_errors(estimator: PublicEstimator) -> None:
    with pytest.raises(ValueError, match="shape mismatch"):
        estimator(np.arange(4.0), np.arange(5.0))
    with pytest.raises(ValueError, match="must be 1-D"):
        estimator(np.ones((2, 3)), np.ones((2, 3)))
    with pytest.raises(ValueError, match="must be 1-D"):
        estimator(np.arange(3.0), np.float64(1.0))


def test_correlations_accept_non_contiguous_and_integer_input() -> None:
    rng = np.random.default_rng(7)
    base = rng.normal(size=(40, 2))
    assert pearson(base[:, 0], base[:, 1]) == pytest.approx(
        stats.pearsonr(base[:, 0], base[:, 1]).statistic, abs=1e-12
    )
    assert pearson([1, 2, 3, 5], [2, 4, 5, 9]) == pytest.approx(
        stats.pearsonr([1, 2, 3, 5], [2, 4, 5, 9]).statistic, abs=1e-12
    )


# Seed scope (manifest section 4) ---------------------------------------------


def test_manifest_seed_test_vectors() -> None:
    bootstrap = stratum_generator("block-bootstrap", "NA", "DJF", "T1")
    permutation = stratum_generator("block-permutation", "NA", "DJF", "T1")
    assert bootstrap.integers(0, 2**63) == 1487729080904687205
    assert permutation.integers(0, 2**63) == 3678095313675885141


def test_generator_construction_matches_manifest_for_every_stratum() -> None:
    first_draws: dict[str, set[int]] = {kind: set() for kind in config.SEED_KINDS}
    for kind in config.SEED_KINDS:
        for basin in config.REPORTING_BASIN_IDS:
            for season, _ in config.SEASONS:
                for fold, _, _ in config.OUTER_FOLDS:
                    seed = config.stratum_seed(kind, basin, season, fold)
                    expected = np.random.Generator(np.random.PCG64(np.random.SeedSequence(seed)))
                    generator = stratum_generator(kind, basin, season, fold)
                    assert isinstance(generator.bit_generator, np.random.PCG64)
                    assert generator.bit_generator.state == expected.bit_generator.state
                    first_draws[kind].add(int(generator.integers(0, 2**63)))
    assert all(len(draws) == 64 for draws in first_draws.values())
    assert not first_draws["block-bootstrap"] & first_draws["block-permutation"]


def test_stratum_generator_is_fresh_on_every_call() -> None:
    first = stratum_generator("block-bootstrap", "WNP", "JJA", "T2")
    first_draws = first.integers(0, 100, size=50)
    second = stratum_generator("block-bootstrap", "WNP", "JJA", "T2")
    assert second is not first
    assert np.array_equal(second.integers(0, 100, size=50), first_draws)


@pytest.mark.parametrize(
    ("kind", "basin", "season", "fold", "message"),
    [
        ("block-bootstrap", "SEP", "DJF", "T1", "unknown reporting basin"),
        ("block-bootstrap", "na", "DJF", "T1", "unknown reporting basin"),
        ("block-bootstrap", "NA", "DJ", "T1", "unknown season"),
        ("block-bootstrap", "NA", "DJF", "E1", "unknown outer fold"),
        ("bootstrap", "NA", "DJF", "T1", "unknown seed kind"),
    ],
)
def test_stratum_generator_rejects_non_strata(
    kind: str, basin: str, season: str, fold: str, message: str
) -> None:
    with pytest.raises(ValueError, match=message):
        stratum_generator(kind, basin, season, fold)


def test_derived_constants_follow_config() -> None:
    assert inference.MONTHS_PER_BLOCK == 3
    assert inference.SEASON_IDS == ("DJF", "MAM", "JJA", "SON")
    assert inference.OUTER_FOLD_IDS == ("T1", "T2")


# Block bootstrap (P4) ----------------------------------------------------------


def test_bootstrap_rederived_independently_at_manifest_defaults() -> None:
    x, y = _blocks(10)
    result = bootstrap_interval(x, y, stratum_generator("block-bootstrap", "NA", "DJF", "T1"))

    generator = stratum_generator("block-bootstrap", "NA", "DJF", "T1")
    idx = generator.integers(0, 14, size=(10_000, 14))
    r_star = np.array([pearson(x[row].ravel(), y[row].ravel()) for row in idx])
    lower, upper = _fisher_interval(r_star)

    assert result.replicates == config.BOOTSTRAP_REPLICATES == 10_000
    assert result.level == config.INTERVAL_LEVEL
    assert result.estimate == pearson(x.ravel(), y.ravel())
    assert result.lower == lower
    assert result.upper == upper
    assert result.n_degenerate == 0
    assert result.lower <= result.estimate <= result.upper


def test_bootstrap_draws_exactly_once_with_the_documented_shape() -> None:
    x, y = _blocks(11, n_blocks=13)
    used = stratum_generator("block-bootstrap", "SI", "MAM", "T2")
    bootstrap_interval(x, y, used, replicates=500)
    reference = stratum_generator("block-bootstrap", "SI", "MAM", "T2")
    reference.integers(0, 13, size=(500, 13))
    assert used.bit_generator.state == reference.bit_generator.state


def test_bootstrap_is_reproducible_and_stratum_specific() -> None:
    x, y = _blocks(12)
    first = bootstrap_interval(
        x, y, stratum_generator("block-bootstrap", "NA", "SON", "T1"), replicates=2_000
    )
    again = bootstrap_interval(
        x, y, stratum_generator("block-bootstrap", "NA", "SON", "T1"), replicates=2_000
    )
    other = bootstrap_interval(
        x, y, stratum_generator("block-bootstrap", "NA", "SON", "T2"), replicates=2_000
    )
    assert first == again
    assert other.estimate == first.estimate
    assert (other.lower, other.upper) != (first.lower, first.upper)
    draws_t1 = stratum_generator("block-bootstrap", "NA", "SON", "T1").integers(0, 14, (2_000, 14))
    draws_t2 = stratum_generator("block-bootstrap", "NA", "SON", "T2").integers(0, 14, (2_000, 14))
    assert not np.array_equal(draws_t1, draws_t2)


@pytest.mark.parametrize("estimator", [spearman, lambda x, y: pearson(x, y)])
def test_bootstrap_other_estimators_match_a_loop(estimator: inference.Estimator) -> None:
    x, y = _blocks(13, n_blocks=12)
    result = bootstrap_interval(
        x, y, stratum_generator("block-bootstrap", "SP", "JJA", "T1"), 2_000, estimator=estimator
    )
    idx = stratum_generator("block-bootstrap", "SP", "JJA", "T1").integers(0, 12, (2_000, 12))
    r_star = np.array([estimator(x[row].ravel(), y[row].ravel()) for row in idx])
    lower, upper = _fisher_interval(r_star)
    assert result.estimate == estimator(x.ravel(), y.ravel())
    assert (result.lower, result.upper) == (lower, upper)


def test_bootstrap_vectorized_pearson_equals_wrapped_pearson() -> None:
    x, y = _blocks(14)
    fast = bootstrap_interval(x, y, stratum_generator("block-bootstrap", "MED", "DJF", "T2"))
    slow = bootstrap_interval(
        x,
        y,
        stratum_generator("block-bootstrap", "MED", "DJF", "T2"),
        estimator=lambda a, b: pearson(a, b),
    )
    assert fast == slow


def test_bootstrap_counts_and_excludes_degenerate_replicates() -> None:
    x = np.array([[0.0, 0.0, 0.0], [1.0, 1.0, 1.0]])
    y = np.array([[0.3, -1.2, 0.8], [1.5, 0.2, 2.1]])
    result = bootstrap_interval(
        x, y, stratum_generator("block-bootstrap", "ENP", "SON", "T1"), replicates=400
    )
    idx = stratum_generator("block-bootstrap", "ENP", "SON", "T1").integers(0, 2, (400, 2))
    r_star = np.array([pearson(x[row].ravel(), y[row].ravel()) for row in idx])
    degenerate = int(np.count_nonzero(np.isnan(r_star)))
    assert degenerate == int(np.count_nonzero(idx[:, 0] == idx[:, 1]))
    assert 0 < degenerate < 400
    assert result.n_degenerate == degenerate
    assert (result.lower, result.upper) == _fisher_interval(r_star)


@pytest.mark.parametrize("constant_side", ["sst", "wind"])
def test_bootstrap_counts_resampled_constants_with_an_inexact_mean(constant_side: str) -> None:
    # Resampling block 0 twice gives a 0.1-constant series whose float mean is not 0.1.
    constant = np.array([[0.1, 0.1, 0.1], [0.7, 0.2, 0.4]])
    varying = np.array([[0.3, -1.2, 0.8], [1.5, 0.2, 2.1]])
    x, y = (constant, varying) if constant_side == "sst" else (varying, constant)
    assert float(np.mean(np.repeat(0.1, 6))) != 0.1
    result = bootstrap_interval(
        x, y, stratum_generator("block-bootstrap", "WNP", "MAM", "T1"), replicates=400
    )
    idx = stratum_generator("block-bootstrap", "WNP", "MAM", "T1").integers(0, 2, (400, 2))
    constant_rows = (idx == 0).all(axis=1)
    r_star = np.array([pearson(x[row].ravel(), y[row].ravel()) for row in idx])
    assert np.array_equal(np.isnan(r_star), constant_rows)
    assert result.n_degenerate == int(np.count_nonzero(constant_rows)) > 0
    assert (result.lower, result.upper) == _fisher_interval(r_star)


def test_bootstrap_clips_perfect_replicates_instead_of_dropping_them() -> None:
    # Every resample of perfectly collinear blocks has r* = 1: z* is finite only
    # because of the clip, so the interval collapses to tanh(arctanh(1 - 1e-12)).
    x = np.arange(12.0).reshape(4, 3)
    result = bootstrap_interval(
        x, 2.0 * x + 1.0, stratum_generator("block-bootstrap", "NI", "SON", "T2"), replicates=300
    )
    bound = float(np.tanh(np.arctanh(FISHER_Z_BOUND)))
    assert inference.FISHER_Z_CLIP == 1e-12
    assert result.estimate == 1.0
    assert result.lower == result.upper == bound < 1.0
    assert result.n_degenerate == 0


def test_bootstrap_clips_both_signs_of_perfect_replicates() -> None:
    # Block 0 alone gives r* = +1, block 1 alone r* = -1, a mix gives r* = 0.
    x = np.array([[0.0, 1.0, 2.0], [0.0, 1.0, 2.0]])
    y = np.array([[0.0, 1.0, 2.0], [2.0, 1.0, 0.0]])
    result = bootstrap_interval(
        x, y, stratum_generator("block-bootstrap", "SP", "DJF", "T2"), replicates=400
    )
    idx = stratum_generator("block-bootstrap", "SP", "DJF", "T2").integers(0, 2, (400, 2))
    r_star = np.array([pearson(x[row].ravel(), y[row].ravel()) for row in idx])
    assert set(r_star.tolist()) == {-1.0, 0.0, 1.0}
    # Both tails of the 2.5/97.5 percentiles lie inside the runs of tied +/-1 replicates.
    assert np.count_nonzero(r_star == -1.0) > 11 and np.count_nonzero(r_star == 1.0) > 11
    assert result.estimate == 0.0
    assert result.lower == float(np.tanh(np.arctanh(-FISHER_Z_BOUND)))
    assert result.upper == float(np.tanh(np.arctanh(FISHER_Z_BOUND)))
    assert -1.0 < result.lower < result.estimate < result.upper < 1.0
    assert result.n_degenerate == 0


def test_bootstrap_interval_is_nan_without_a_finite_replicate() -> None:
    x = np.array([[0.0, 0.0, 0.0], [1.0, 1.0, 1.0]])
    y = np.array([[0.3, -1.2, 0.8], [1.5, 0.2, 2.1]])
    probe = np.random.Generator(np.random.PCG64(0))
    assert probe.integers(0, 2, size=(1, 2)).tolist() == [[1, 1]]
    result = bootstrap_interval(x, y, np.random.Generator(np.random.PCG64(0)), replicates=1)
    assert np.isfinite(result.estimate)
    assert result.n_degenerate == 1
    assert np.isnan(result.lower) and np.isnan(result.upper)


def test_bootstrap_interval_is_nan_when_the_estimate_is_undefined() -> None:
    x, y = _blocks(15, n_blocks=6)
    x[2, 1] = np.nan
    result = bootstrap_interval(
        x, y, stratum_generator("block-bootstrap", "NI", "MAM", "T1"), replicates=300
    )
    assert np.isnan(result.estimate)
    assert 0 < result.n_degenerate < 300
    assert np.isnan(result.lower) and np.isnan(result.upper)


def test_bootstrap_level_sets_the_percentile_ranks() -> None:
    x, y = _blocks(16)
    result = bootstrap_interval(
        x, y, stratum_generator("block-bootstrap", "SA", "JJA", "T2"), replicates=3_000, level=0.9
    )
    idx = stratum_generator("block-bootstrap", "SA", "JJA", "T2").integers(0, 14, (3_000, 14))
    r_star = np.array([pearson(x[row].ravel(), y[row].ravel()) for row in idx])
    assert (result.lower, result.upper) == _fisher_interval(r_star, 5.0, 95.0)
    assert result.level == 0.9


def test_bootstrap_single_block_is_degenerate_free() -> None:
    x = np.array([[0.1, 0.5, 0.2]])
    y = np.array([[1.0, 2.0, 1.5]])
    result = bootstrap_interval(
        x, y, stratum_generator("block-bootstrap", "NA", "DJF", "T1"), replicates=10
    )
    assert result.lower == pytest.approx(result.estimate, abs=1e-12)
    assert result.upper == pytest.approx(result.estimate, abs=1e-12)
    assert result.n_degenerate == 0


# Block-permutation null (R1) -------------------------------------------------


def _brute_force_pvalue(
    x: np.ndarray,
    y: np.ndarray,
    generator: np.random.Generator,
    replicates: int,
    estimator: inference.Estimator = pearson,
) -> tuple[float, float, int]:
    observed = estimator(x.ravel(), y.ravel())
    extreme = degenerate = 0
    for _ in range(replicates):
        perm = generator.permutation(x.shape[0])
        r_star = estimator(x.ravel(), y[perm].ravel())
        if np.isnan(r_star):
            degenerate += 1
        elif abs(r_star) >= abs(observed):
            extreme += 1
    return observed, (1 + extreme) / (1 + replicates), degenerate


def test_permutation_pvalue_matches_brute_force_at_manifest_defaults() -> None:
    x, y = _blocks(20, slope=0.15)
    result = permutation_pvalue(x, y, stratum_generator("block-permutation", "NA", "DJF", "T1"))
    observed, pvalue, degenerate = _brute_force_pvalue(
        x, y, stratum_generator("block-permutation", "NA", "DJF", "T1"), 10_000
    )
    assert result.replicates == config.PERMUTATION_REPLICATES == 10_000
    assert result.null_id == config.NULL_ID == "H01-NULL-BLOCKPERM-v1"
    assert result.observed == observed
    assert result.pvalue == pvalue
    assert result.n_degenerate == degenerate == 0
    assert 1 / 10_001 <= result.pvalue <= 1.0


@pytest.mark.parametrize("estimator", [spearman, lambda x, y: pearson(x, y)])
def test_permutation_other_estimators_match_brute_force(estimator: inference.Estimator) -> None:
    x, y = _blocks(21, n_blocks=13, slope=0.2)
    result = permutation_pvalue(
        x, y, stratum_generator("block-permutation", "WNP", "DJF", "T2"), 2_000, estimator
    )
    observed, pvalue, _ = _brute_force_pvalue(
        x, y, stratum_generator("block-permutation", "WNP", "DJF", "T2"), 2_000, estimator
    )
    assert (result.observed, result.pvalue) == (observed, pvalue)


def test_permutation_calls_permutation_once_per_replicate() -> None:
    x, y = _blocks(22, n_blocks=12)
    used = stratum_generator("block-permutation", "SI", "SON", "T1")
    permutation_pvalue(x, y, used, replicates=250)
    reference = stratum_generator("block-permutation", "SI", "SON", "T1")
    for _ in range(250):
        reference.permutation(12)
    assert used.bit_generator.state == reference.bit_generator.state


def test_permutation_permutes_wind_blocks_relative_to_sst() -> None:
    x, y = _blocks(23, n_blocks=5)
    seen: list[tuple[np.ndarray, np.ndarray]] = []

    def recorder(a: np.ndarray, b: np.ndarray) -> float:
        seen.append((np.array(a), np.array(b)))
        return pearson(a, b)

    permutation_pvalue(x, y, np.random.Generator(np.random.PCG64(9)), 20, recorder)
    reference = np.random.Generator(np.random.PCG64(9))
    perms = [reference.permutation(5) for _ in range(20)]
    assert np.array_equal(seen[0][0], x.ravel()) and np.array_equal(seen[0][1], y.ravel())
    for (sst, wind), perm in zip(seen[1:], perms, strict=True):
        assert np.array_equal(sst, x.ravel())
        assert np.array_equal(wind, y[perm].ravel())


def test_permutation_two_sided_guarded_inclusive_comparison_and_degenerate_count() -> None:
    # R1: p = (1 + #{|r*| >= |r| - 1e-12}) / (1 + B) (spec Module D): inclusive, with a
    # guard that counts a replicate tied with r in exact arithmetic.
    x = np.arange(18.0).reshape(6, 3)
    y = np.zeros((6, 3))
    y[:, 0] = [10.0, 20.0, 30.0, 40.0, 50.0, 60.0]
    keyed = {
        10.0: 0.5,  # the observed pairing: |r*| == |r| counts
        20.0: -0.5,  # two-sided: equal magnitude, opposite sign counts
        30.0: 0.75,  # larger magnitude counts
        40.0: 0.5 - 1e-12,  # the edge of the guard counts (inclusive)
        50.0: 0.5 - 2e-12,  # beyond the guard does not count
        60.0: np.nan,  # degenerate: never extreme, counted separately
    }

    def by_first_wind_block(_: np.ndarray, wind: np.ndarray) -> float:
        return keyed[float(wind[0])]

    result = permutation_pvalue(
        x, y, np.random.Generator(np.random.PCG64(3)), 600, by_first_wind_block
    )
    reference = np.random.Generator(np.random.PCG64(3))
    leaders = np.array([reference.permutation(6)[0] for _ in range(600)])
    extreme = int(np.count_nonzero(leaders <= 3))
    assert all(np.count_nonzero(leaders == block) > 0 for block in range(6))
    assert inference.PERMUTATION_TIE_TOLERANCE == 1e-12
    assert result.observed == 0.5
    assert result.n_degenerate == int(np.count_nonzero(leaders == 5))
    assert result.pvalue == (1 + extreme) / 601


def _exact_spearman_count(
    x: np.ndarray, y: np.ndarray, generator: np.random.Generator, replicates: int
) -> tuple[int, int]:
    """R1 extreme count of Spearman rho in exact integer rank arithmetic, and its ties.

    Without ties in the data, rho = 1 - 6 S / (N (N^2 - 1)) with S the integer sum of
    squared rank differences, so |rho*| >= |rho| iff |T - 2 S*| >= |T - 2 S| with
    T = N (N^2 - 1) / 3, an integer. Permuting wind blocks permutes their rank blocks.
    """
    rank_x = stats.rankdata(x.ravel()).astype(np.int64)
    rank_y = stats.rankdata(y.ravel()).astype(np.int64).reshape(y.shape)
    n = rank_x.size
    total = n * (n * n - 1) // 3

    def statistic(ranks: np.ndarray) -> int:
        d = rank_x - ranks.ravel()
        return abs(total - 2 * int(d @ d))

    observed = statistic(rank_y)
    values = [statistic(rank_y[generator.permutation(y.shape[0])]) for _ in range(replicates)]
    extreme = sum(value >= observed for value in values)
    ties = sum(value == observed for value in values)
    return extreme, ties


@pytest.mark.parametrize(("seed", "replicates"), [(1, 10_000), *((s, 2_000) for s in range(2, 8))])
def test_spearman_permutation_counts_exact_rank_ties(seed: int, replicates: int) -> None:
    # Regression: distinct permutations often tie the observed rho exactly, and the
    # floating-point value of a tie can land an ulp below |rho|. Each must count.
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(13, 3))
    y = 0.3 * x + rng.normal(size=(13, 3))
    result = permutation_pvalue(
        x, y, stratum_generator("block-permutation", "NA", "DJF", "T1"), replicates, spearman
    )
    extreme, ties = _exact_spearman_count(
        x, y, stratum_generator("block-permutation", "NA", "DJF", "T1"), replicates
    )
    assert result.pvalue == (1 + extreme) / (1 + replicates)
    if seed == 1:
        # Four replicates tie rho exactly; a bare floating-point comparison counted 1712.
        assert (extreme, ties) == (1713, 4)


@pytest.mark.parametrize("seed", [31, 32, 33])
def test_permutation_counts_every_replicate_that_restores_the_observed_pairing(seed: int) -> None:
    # With 3 blocks there are 6 orders; the observed pairing is the unique largest |r|,
    # so exactly the identity permutations are extreme, and only if r* reproduces r.
    x, y = _blocks(seed, n_blocks=3, slope=4.0)
    orders = [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]
    magnitudes = [abs(pearson(x.ravel(), y[list(order)].ravel())) for order in orders]
    assert magnitudes[0] > max(magnitudes[1:])
    result = permutation_pvalue(
        x, y, stratum_generator("block-permutation", "MED", "JJA", "T1"), 500
    )
    reference = stratum_generator("block-permutation", "MED", "JJA", "T1")
    identity = sum(int(np.array_equal(reference.permutation(3), np.arange(3))) for _ in range(500))
    assert identity > 0
    assert result.pvalue == (1 + identity) / 501


def test_permutation_pvalue_is_nan_when_observed_is_undefined() -> None:
    x, y = _blocks(24, n_blocks=8)
    x[:] = 1.5
    result = permutation_pvalue(
        x, y, stratum_generator("block-permutation", "SP", "MAM", "T2"), 100
    )
    assert np.isnan(result.observed)
    assert np.isnan(result.pvalue)
    assert result.n_degenerate == 100


def test_permutation_detects_a_strong_association() -> None:
    x, y = _blocks(25, slope=3.0)
    strong = permutation_pvalue(x, y, stratum_generator("block-permutation", "SA", "SON", "T2"))
    assert strong.pvalue == 1 / 10_001
    assert -1.0 <= strong.observed <= 1.0


def test_resampling_meets_the_runtime_budget() -> None:
    x, y = _blocks(26)
    start = time.perf_counter()
    bootstrap_interval(x, y, stratum_generator("block-bootstrap", "NA", "JJA", "T1"))
    assert time.perf_counter() - start < 1.0
    start = time.perf_counter()
    permutation_pvalue(x, y, stratum_generator("block-permutation", "NA", "JJA", "T1"))
    assert time.perf_counter() - start < 1.0


@pytest.mark.parametrize("function", [bootstrap_interval, permutation_pvalue])
@pytest.mark.parametrize(
    ("x", "y", "message"),
    [
        (np.ones(6), np.ones(6), r"x_blocks must have shape \(n_blocks, 3\)"),
        (np.ones((4, 2)), np.ones((4, 2)), r"x_blocks must have shape \(n_blocks, 3\)"),
        (np.ones((2, 2, 3)), np.ones((2, 2, 3)), r"x_blocks must have shape"),
        (np.ones((4, 3)), np.ones((5, 3)), "block shape mismatch"),
        (np.ones((4, 3)), np.ones(12), "block shape mismatch"),
        (np.ones((4, 3)), np.float64(1.0), r"block shape mismatch: x \(4, 3\) versus y \(\)"),
        (np.float64(1.0), np.ones((4, 3)), r"x_blocks must have shape \(n_blocks, 3\), got \(\)"),
        (np.ones((0, 3)), np.ones((0, 3)), "at least one season-year block"),
    ],
)
def test_resampling_rejects_bad_blocks(
    function: Callable[..., object], x: np.ndarray, y: np.ndarray, message: str
) -> None:
    generator = np.random.Generator(np.random.PCG64(1))
    with pytest.raises(ValueError, match=message):
        function(x, y, generator)


@pytest.mark.parametrize("function", [bootstrap_interval, permutation_pvalue])
@pytest.mark.parametrize(
    ("replicates", "message"),
    [
        (0, "at least 1"),
        (-5, "at least 1"),
        (True, "must be an integer"),
        (2.5, "must be an integer"),
        ("10", "must be an integer"),
    ],
)
def test_resampling_rejects_bad_replicates(
    function: Callable[..., object], replicates: object, message: str
) -> None:
    x, y = _blocks(27, n_blocks=4)
    generator = np.random.Generator(np.random.PCG64(1))
    state = generator.bit_generator.state
    with pytest.raises(ValueError, match=message):
        function(x, y, generator, replicates)
    assert generator.bit_generator.state == state


def test_resampling_accepts_numpy_integer_replicates() -> None:
    x, y = _blocks(28, n_blocks=4)
    interval = bootstrap_interval(x, y, np.random.Generator(np.random.PCG64(2)), np.int64(5))
    null = permutation_pvalue(x, y, np.random.Generator(np.random.PCG64(2)), np.int32(5))
    for result in (interval, null):
        assert result.replicates == 5
        assert type(result.replicates) is int
    assert interval == bootstrap_interval(x, y, np.random.Generator(np.random.PCG64(2)), 5)
    assert null == permutation_pvalue(x, y, np.random.Generator(np.random.PCG64(2)), 5)


@pytest.mark.parametrize("level", [0.0, 1.0, -0.5, 1.5, float("nan")])
def test_bootstrap_rejects_bad_level(level: float) -> None:
    x, y = _blocks(29, n_blocks=4)
    with pytest.raises(ValueError, match="level must lie strictly between 0 and 1"):
        bootstrap_interval(x, y, np.random.Generator(np.random.PCG64(1)), 10, level)


# Benjamini--Yekutieli (P5-d) -------------------------------------------------


def test_by_hand_computed_example() -> None:
    # m = 4, c(4) = 25/12, q = 0.05: thresholds k * 0.006 = 0.006, 0.012, 0.018, 0.024.
    pvalues = [0.5, 0.011, 0.001, 0.02]
    assert benjamini_yekutieli(pvalues).tolist() == [False, True, True, False]


def test_by_is_step_up() -> None:
    # 0.007 misses its own threshold (0.006), but p_(3) = 0.017 <= 0.018 rejects all three.
    pvalues = [0.9, 0.017, 0.007, 0.0115]
    assert benjamini_yekutieli(pvalues).tolist() == [False, True, True, True]


def test_by_missing_pvalues_keep_the_family_size() -> None:
    # m = 3 (c = 11/6): thresholds 0.00909, 0.01818, 0.02727, so nothing is rejected;
    # dropping the NaN (m = 2) would have rejected both.
    assert benjamini_yekutieli([np.nan, 0.015, 0.02]).tolist() == [False, False, False]
    assert benjamini_yekutieli([0.015, 0.02]).tolist() == [True, True]


def test_by_never_rejects_a_missing_pvalue() -> None:
    assert benjamini_yekutieli([np.nan], q=1.0).tolist() == [False]
    assert benjamini_yekutieli([1.0], q=1.0).tolist() == [True]
    assert benjamini_yekutieli([np.nan, 0.0, np.nan], q=1.0).tolist() == [False, True, False]


def test_by_ties_are_not_split() -> None:
    # m = 3: 0.01 > 0.00909 but 0.01 <= 0.02727 at k = 3, so all tied values are rejected.
    assert benjamini_yekutieli([0.01, 0.01, 0.01]).tolist() == [True, True, True]
    assert benjamini_yekutieli([0.03, 0.03, 0.03]).tolist() == [False, False, False]


def test_by_empty_family() -> None:
    result = benjamini_yekutieli([])
    assert result.dtype == np.bool_
    assert result.shape == (0,)


@pytest.mark.parametrize("seed", range(12))
@pytest.mark.parametrize("size", [1, 5, 40, config.PRIMARY_FAMILY_SIZE])
def test_by_matches_scipy_without_missing_values(seed: int, size: int) -> None:
    rng = np.random.default_rng(seed)
    pvalues = np.concatenate([rng.uniform(0.0, 0.002, size // 4), rng.uniform(size=size)])[:size]
    rng.shuffle(pvalues)
    expected = stats.false_discovery_control(pvalues, method="by") <= config.FDR_Q
    assert np.array_equal(benjamini_yekutieli(pvalues), expected)
    for q in (0.01, 0.2):
        expected_q = stats.false_discovery_control(pvalues, method="by") <= q
        assert np.array_equal(benjamini_yekutieli(pvalues, q=q), expected_q)


def test_by_full_primary_family_with_missing_values() -> None:
    rng = np.random.default_rng(30)
    pvalues = rng.uniform(size=config.PRIMARY_FAMILY_SIZE)
    pvalues[:10] = 1e-6
    pvalues[10:14] = np.nan
    result = benjamini_yekutieli(pvalues)
    filled = np.where(np.isnan(pvalues), 1.0, pvalues)
    expected = stats.false_discovery_control(filled, method="by") <= config.FDR_Q
    assert np.array_equal(result, expected & ~np.isnan(pvalues))
    assert result[:10].all()
    assert not result[10:14].any()


@pytest.mark.parametrize(
    ("pvalues", "q", "message"),
    [
        (np.full((2, 2), 0.01), 0.05, "must be a 1-D array"),
        (0.01, 0.05, "must be a 1-D array"),
        ([0.01], 0.0, r"q must lie in \(0, 1\]"),
        ([0.01], 1.5, r"q must lie in \(0, 1\]"),
        ([0.01], float("nan"), r"q must lie in \(0, 1\]"),
        ([0.01, -0.1], 0.05, r"p-values must lie in \[0, 1\]"),
        ([0.01, 1.1], 0.05, r"p-values must lie in \[0, 1\]"),
        ([0.01, np.inf], 0.05, r"p-values must lie in \[0, 1\]"),
    ],
)
def test_by_rejects_invalid_input(pvalues: ArrayLike, q: float, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        benjamini_yekutieli(pvalues, q=q)

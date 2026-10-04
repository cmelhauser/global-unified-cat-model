"""Tests for the RONI phase labels and the R2(b) regime check (synthetic; no data access)."""

from __future__ import annotations

import calendar
import math
from collections.abc import Sequence
from typing import Any

import numpy as np
import pytest
from numpy.typing import NDArray

from scripts.h01 import config, regime
from scripts.h01.regime import (
    EL_NINO,
    LA_NINA,
    NEUTRAL,
    NOT_EVALUABLE_QUALIFIER,
    PhaseCheck,
    RegimeOutcome,
)

THRESHOLD = config.REGIME_THRESHOLD_C
MIN_RUN = config.REGIME_MIN_CONSECUTIVE_SEASONS
MIN_REMAINING = config.REGIME_MIN_REMAINING_SEASON_YEARS
TOL = config.TEMPORAL_TOLERANCE


def _series(start: tuple[int, str], values: Sequence[float]) -> dict[tuple[int, str], float]:
    """Consecutive CPC seasons from ``start``, in chronological order."""
    year, season = start
    position = regime.CPC_SEASONS.index(season)
    out = {}
    for value in values:
        out[(year, regime.CPC_SEASONS[position])] = value
        position += 1
        if position == 12:
            year, position = year + 1, 0
    return out


def _pearson(x: NDArray[np.float64], y: NDArray[np.float64]) -> float:
    if x.size < 3 or np.std(x) == 0.0 or np.std(y) == 0.0:
        return math.nan
    return float(np.corrcoef(x, y)[0, 1])


class _Recorder:
    """Fake estimator returning scripted values and recording its inputs."""

    def __init__(self, *results: float) -> None:
        self.results = list(results)
        self.calls: list[tuple[NDArray[np.float64], NDArray[np.float64]]] = []

    def __call__(self, x: NDArray[np.float64], y: NDArray[np.float64]) -> float:
        self.calls.append((x.copy(), y.copy()))
        return self.results.pop(0)


def _blocks(n: int) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    x = np.arange(3 * n, dtype=np.float64).reshape(n, 3)
    return x, 100.0 + x


# --- constants -----------------------------------------------------------------------------


def test_cpc_seasons_are_three_consecutive_month_initials() -> None:
    assert len(regime.CPC_SEASONS) == 12
    for position, code in enumerate(regime.CPC_SEASONS):
        months = [(position + k - 1) % 12 + 1 for k in range(3)]
        assert code == "".join(calendar.month_abbr[m][0] for m in months)


def test_h01_seasons_are_cpc_columns_and_transform_is_frozen() -> None:
    assert set(regime.H01_SEASON_IDS) <= set(regime.CPC_SEASONS)
    assert regime.H01_SEASON_IDS == ("DJF", "MAM", "JJA", "SON")
    assert regime.TRANSFORM_ID in config.TRANSFORM_IDS
    assert regime.EXCLUDED_PHASES == (EL_NINO, LA_NINA)
    assert set(regime.PHASES) == {EL_NINO, LA_NINA, NEUTRAL}


# --- classify_episodes -----------------------------------------------------------------------


def test_empty_table_has_no_labels() -> None:
    assert regime.classify_episodes({}) == {}


def test_five_warm_seasons_make_an_el_nino_episode() -> None:
    values = _series((1997, "MAM"), [0.2, 0.6, 0.9, 1.4, 2.0, 2.3, 0.3])
    labels = regime.classify_episodes(values)
    assert [labels[k] for k in values] == [NEUTRAL, *[EL_NINO] * 5, NEUTRAL]


def test_four_warm_seasons_are_neutral() -> None:
    values = _series((2000, "JFM"), [0.0, 0.7, 0.8, 0.9, 0.6, 0.1])
    assert set(regime.classify_episodes(values).values()) == {NEUTRAL}


def test_five_cold_seasons_make_a_la_nina_episode_across_the_year_boundary() -> None:
    values = _series((1998, "SON"), [-0.6, -1.0, -1.4, -1.5, -0.9, 0.0])
    labels = regime.classify_episodes(values)
    assert list(values)[:5] == [
        (1998, "SON"),
        (1998, "OND"),
        (1998, "NDJ"),
        (1999, "DJF"),
        (1999, "JFM"),
    ]
    assert [labels[k] for k in values] == [*[LA_NINA] * 5, NEUTRAL]


def test_threshold_is_inclusive_on_both_sides() -> None:
    warm = _series((2009, "MJJ"), [THRESHOLD] * MIN_RUN)
    cold = _series((2010, "JAS"), [-THRESHOLD] * MIN_RUN)
    assert set(regime.classify_episodes(warm).values()) == {EL_NINO}
    assert set(regime.classify_episodes(cold).values()) == {LA_NINA}
    just_below = _series((2009, "MJJ"), [*[THRESHOLD] * 4, math.nextafter(THRESHOLD, 0.0)])
    assert regime.classify_episodes(just_below)[(2009, "SON")] == NEUTRAL
    assert set(regime.classify_episodes(just_below).values()) == {NEUTRAL}
    just_above = _series((2010, "JAS"), [*[-THRESHOLD] * 4, math.nextafter(-THRESHOLD, 0.0)])
    assert regime.classify_episodes(just_above)[(2010, "NDJ")] == NEUTRAL
    assert set(regime.classify_episodes(just_above).values()) == {NEUTRAL}


def test_sign_change_breaks_a_run() -> None:
    values = _series((2015, "DJF"), [0.8, 0.9, 1.0, -0.7, -0.8, 0.6])
    assert set(regime.classify_episodes(values).values()) == {NEUTRAL}


def test_neutral_season_breaks_a_warm_run() -> None:
    # JFM-MAM 2000 warm, AMJ neutral, MJJ-JAS warm: neither part reaches five.
    values = _series((2000, "JFM"), [0.6, 0.6, 0.6, 0.3, 0.6, 0.6, 0.6])
    assert set(regime.classify_episodes(values).values()) == {NEUTRAL}


def test_neutral_season_breaks_a_cold_run() -> None:
    values = _series((2005, "OND"), [-0.8, -0.9, -THRESHOLD + 0.01, -0.7, -0.6, -0.9, -1.0])
    assert set(regime.classify_episodes(values).values()) == {NEUTRAL}


def test_run_after_a_neutral_season_is_counted_on_its_own() -> None:
    values = _series((2000, "JFM"), [0.6, 0.6, 0.6, 0.3, *[0.6] * MIN_RUN])
    labels = regime.classify_episodes(values)
    assert [labels[k] for k in values] == [NEUTRAL] * 4 + [EL_NINO] * MIN_RUN


def test_long_run_and_record_end() -> None:
    values = _series((1982, "AMJ"), [0.0, *[1.0] * 13])
    labels = regime.classify_episodes(values)
    assert labels[(1982, "AMJ")] == NEUTRAL
    assert [labels[k] for k in list(values)[1:]] == [EL_NINO] * 13


def test_absent_season_breaks_a_run() -> None:
    values = _series((2023, "JFM"), [0.6] * 9)
    del values[(2023, "AMJ")]
    labels = regime.classify_episodes(values)
    assert (2023, "AMJ") not in labels
    # Three warm seasons before the gap (JFM-MAM) and five after it (MJJ-SON).
    assert [labels[k] for k in values] == [NEUTRAL] * 3 + [EL_NINO] * 5


def test_nan_season_breaks_a_run_and_gets_no_label() -> None:
    values = _series((2023, "JFM"), [0.6, 0.6, 0.6, math.nan, 0.6, 0.6, 0.6])
    labels = regime.classify_episodes(values)
    assert (2023, "AMJ") not in labels
    assert set(labels.values()) == {NEUTRAL}
    assert len(labels) == 6


def test_input_order_does_not_matter() -> None:
    values = _series((1987, "DJF"), [0.1, -0.5, -0.6, -0.7, -0.8, -0.9, 0.4, 0.9])
    shuffled = dict(reversed(list(values.items())))
    assert regime.classify_episodes(shuffled) == regime.classify_episodes(values)


def test_neutral_seasons_between_episodes() -> None:
    values = _series((1987, "DJF"), [*[1.2] * 5, 0.0, 0.4, -0.4, *[-1.1] * 5])
    labels = list(regime.classify_episodes(values).values())
    assert labels == [EL_NINO] * 5 + [NEUTRAL] * 3 + [LA_NINA] * 5


@pytest.mark.parametrize(
    "key", [(1990, "XYZ"), ("1990", "DJF"), (1990.0, "DJF"), (True, "DJF"), (False, "JFM")]
)
def test_invalid_keys_are_rejected(key: Any) -> None:
    with pytest.raises(ValueError, match="invalid RONI key"):
        regime.classify_episodes({key: 0.0})


@pytest.mark.parametrize("value", [math.inf, -math.inf, "inf"])
def test_infinite_values_are_rejected(value: Any) -> None:
    values: dict[tuple[int, str], Any] = _series((2000, "DJF"), [1.0] * MIN_RUN)
    values[(2000, "FMA")] = value
    with pytest.raises(ValueError, match=r"RONI value for \(2000, 'FMA'\) is not finite"):
        regime.classify_episodes(values)


# --- season_year_phase ------------------------------------------------------------------------


def test_season_year_phase_maps_to_the_same_cpc_row_and_column() -> None:
    phases = {(1998, "DJF"): EL_NINO, (1997, "NDJ"): NEUTRAL, (1998, "JJA"): LA_NINA}
    assert regime.season_year_phase(phases, "DJF", 1998) == EL_NINO
    assert regime.season_year_phase(phases, "JJA", 1998) == LA_NINA


def test_season_year_phase_rejects_non_h01_season() -> None:
    with pytest.raises(ValueError, match="unknown H01 season"):
        regime.season_year_phase({(1998, "JFM"): EL_NINO}, "JFM", 1998)


def test_season_year_phase_missing_label() -> None:
    with pytest.raises(ValueError, match="no RONI phase for season-year 1999 DJF"):
        regime.season_year_phase({(1998, "DJF"): EL_NINO}, "DJF", 1999)


def test_season_year_phase_unknown_label() -> None:
    with pytest.raises(ValueError, match="unknown RONI phase"):
        regime.season_year_phase({(1998, "DJF"): "warm"}, "DJF", 1998)


def test_classified_table_feeds_season_year_phase() -> None:
    # AMJ 1997 to MAM 1998 is one warm run; MJJ to OND 1998 is a cold run.
    values = _series((1997, "AMJ"), [*[1.5] * 12, 0.2, *[-1.0] * 6])
    phases = regime.classify_episodes(values)
    assert regime.season_year_phase(phases, "DJF", 1998) == EL_NINO
    assert regime.season_year_phase(phases, "SON", 1998) == LA_NINA
    assert regime.season_year_phase(phases, "MAM", 1998) == EL_NINO


# --- regime_check -----------------------------------------------------------------------------


def test_kept_blocks_reach_the_estimator_in_season_year_order() -> None:
    x, y = _blocks(12)
    phases = [NEUTRAL] * 12
    phases[1] = phases[5] = EL_NINO
    phases[2] = LA_NINA
    estimator = _Recorder(0.5, 0.5, 0.45)
    outcome = regime.regime_check(x, y, phases, 0.5, estimator)

    all_blocks = list(range(12))
    keep_no_el_nino = [i for i in range(12) if i not in (1, 5)]
    keep_no_la_nina = [i for i in range(12) if i != 2]
    expected = (all_blocks, keep_no_el_nino, keep_no_la_nina)
    assert len(estimator.calls) == len(expected)
    for (seen_x, seen_y), keep in zip(estimator.calls, expected):
        np.testing.assert_array_equal(seen_x, x[keep].ravel())
        np.testing.assert_array_equal(seen_y, y[keep].ravel())
    assert outcome.check(EL_NINO).n_remaining == 10
    assert outcome.check(LA_NINA).n_remaining == 11
    assert outcome.check(LA_NINA).r_excluded == 0.45
    assert outcome.check(LA_NINA).full_r == 0.5
    assert not outcome.downgrade
    assert outcome.qualifier is None
    assert all(check.evaluable and not check.unstable for check in outcome.checks)


def test_stable_with_a_real_pearson_estimator() -> None:
    rng = np.random.default_rng(20261004)
    x = rng.normal(size=(14, 3))
    y = 0.9 * x + 0.1 * rng.normal(size=(14, 3))
    phases = [EL_NINO, LA_NINA, NEUTRAL, NEUTRAL] * 3 + [NEUTRAL, NEUTRAL]
    full_r = _pearson(x.ravel(), y.ravel())
    outcome = regime.regime_check(x, y, phases, full_r, _pearson)
    assert outcome.full_r == full_r
    assert not outcome.downgrade
    assert outcome.qualifier is None
    keep = np.array([p != EL_NINO for p in phases])
    assert outcome.check(EL_NINO).r_excluded == _pearson(x[keep].ravel(), y[keep].ravel())


def test_fewer_than_eight_remaining_is_not_evaluable() -> None:
    x, y = _blocks(13)
    phases = [EL_NINO] * 6 + [NEUTRAL] * (MIN_REMAINING - 1)
    estimator = _Recorder(0.6, 0.6)
    outcome = regime.regime_check(x, y, phases, 0.6, estimator)
    el_nino = outcome.check(EL_NINO)
    assert el_nino.n_remaining == MIN_REMAINING - 1
    assert not el_nino.evaluable
    assert not el_nino.unstable
    assert math.isnan(el_nino.r_excluded)
    assert el_nino.not_evaluable_reason == regime.REASON_TOO_FEW_REMAINING
    assert outcome.check(LA_NINA).evaluable
    assert len(estimator.calls) == 2  # the full estimate and the La Nina re-estimate
    assert outcome.qualifier == NOT_EVALUABLE_QUALIFIER
    assert not outcome.downgrade


def test_exactly_eight_remaining_is_evaluable() -> None:
    x, y = _blocks(MIN_REMAINING + 5)
    phases = [LA_NINA] * 5 + [NEUTRAL] * MIN_REMAINING
    outcome = regime.regime_check(x, y, phases, 0.4, _Recorder(0.4, 0.4, 0.4))
    assert outcome.check(LA_NINA).n_remaining == MIN_REMAINING
    assert outcome.check(LA_NINA).evaluable
    assert outcome.qualifier is None


def test_sign_flip_downgrades() -> None:
    x, y = _blocks(12)
    phases = [EL_NINO, *[NEUTRAL] * 11]
    outcome = regime.regime_check(x, y, phases, 0.1, _Recorder(0.1, -0.05, 0.1))
    check = outcome.check(EL_NINO)
    assert check.sign_flip
    assert not check.beyond_tolerance
    assert check.unstable
    assert outcome.downgrade


def test_difference_beyond_tolerance_downgrades() -> None:
    x, y = _blocks(12)
    phases = [LA_NINA, *[NEUTRAL] * 11]
    outcome = regime.regime_check(x, y, phases, 0.5, _Recorder(0.5, 0.5, 0.5 + TOL + 0.01))
    check = outcome.check(LA_NINA)
    assert check.beyond_tolerance
    assert not check.sign_flip
    assert outcome.downgrade


def test_difference_exactly_at_tolerance_is_stable() -> None:
    x, y = _blocks(12)
    full_r = 0.5
    r_excl = full_r - TOL
    assert abs(r_excl - full_r) == TOL
    outcome = regime.regime_check(x, y, [NEUTRAL] * 12, full_r, _Recorder(full_r, r_excl, r_excl))
    assert not outcome.downgrade


def test_zero_full_r_cannot_flip_sign() -> None:
    x, y = _blocks(12)
    outcome = regime.regime_check(x, y, [NEUTRAL] * 12, 0.0, _Recorder(0.0, -0.1, 0.1))
    assert not any(check.sign_flip for check in outcome.checks)
    assert not outcome.downgrade


def test_nan_full_r_is_not_evaluable_and_skips_the_re_estimates() -> None:
    x, y = _blocks(12)
    estimator = _Recorder(math.nan)
    outcome = regime.regime_check(x, y, [NEUTRAL] * 12, math.nan, estimator)
    assert len(estimator.calls) == 1
    assert all(
        check.not_evaluable_reason == regime.REASON_FULL_R_NOT_FINITE for check in outcome.checks
    )
    assert all(math.isnan(check.r_excluded) for check in outcome.checks)
    assert outcome.qualifier == NOT_EVALUABLE_QUALIFIER
    assert not outcome.downgrade


def test_nan_re_estimate_is_not_evaluable() -> None:
    x, y = _blocks(12)
    outcome = regime.regime_check(x, y, [NEUTRAL] * 12, 0.3, _Recorder(0.3, math.nan, 0.3))
    check = outcome.check(EL_NINO)
    assert not check.evaluable
    assert check.not_evaluable_reason == regime.REASON_EXCLUDED_R_NOT_FINITE
    assert outcome.qualifier == NOT_EVALUABLE_QUALIFIER
    assert not outcome.downgrade


def test_downgrade_and_qualifier_can_coexist() -> None:
    x, y = _blocks(12)
    phases = [LA_NINA] * 5 + [NEUTRAL] * 7
    outcome = regime.regime_check(x, y, phases, 0.6, _Recorder(0.6, -0.2))
    assert outcome.check(EL_NINO).unstable
    assert not outcome.check(LA_NINA).evaluable
    assert outcome.downgrade
    assert outcome.qualifier == NOT_EVALUABLE_QUALIFIER


def test_no_blocks_is_not_evaluable() -> None:
    empty = np.empty((0, 3))
    outcome = regime.regime_check(empty, empty, [], math.nan, _pearson)
    assert all(check.n_remaining == 0 and not check.evaluable for check in outcome.checks)


def test_full_r_must_be_the_estimate_on_all_blocks() -> None:
    # The data are perfectly correlated, so a stale full_r of -0.9 must not
    # drive two spurious sign flips.
    x, y = _blocks(12)
    with pytest.raises(ValueError, match=r"full_r -0\.9 is not the estimator on all blocks"):
        regime.regime_check(x, y, [NEUTRAL] * 12, -0.9, _pearson)


@pytest.mark.parametrize(
    ("full_r", "recomputed"),
    [(0.5, 0.5 + 1e-9), (0.5, math.nan), (math.nan, 0.5)],
)
def test_full_r_mismatch_is_rejected(full_r: float, recomputed: float) -> None:
    x, y = _blocks(12)
    with pytest.raises(ValueError, match="is not the estimator on all blocks"):
        regime.regime_check(x, y, [NEUTRAL] * 12, full_r, _Recorder(recomputed, 0.5, 0.5))


def test_full_r_round_off_is_tolerated() -> None:
    x, y = _blocks(12)
    full_r = math.nextafter(0.5, 1.0)
    outcome = regime.regime_check(x, y, [NEUTRAL] * 12, full_r, _Recorder(0.5, 0.5, 0.5))
    assert outcome.full_r == full_r
    assert not outcome.downgrade


def test_same_estimate() -> None:
    assert regime.same_estimate(0.5, math.nextafter(0.5, 1.0))
    assert regime.same_estimate(math.nan, math.nan)
    assert not regime.same_estimate(0.5, 0.5 + 1e-9)
    assert not regime.same_estimate(0.5, math.nan)
    assert not regime.same_estimate(math.nan, 0.5)


@pytest.mark.parametrize("bad", [math.nan, math.inf, -math.inf])
@pytest.mark.parametrize("name", ["x_blocks", "y_blocks"])
def test_non_finite_months_are_rejected(name: str, bad: float) -> None:
    x, y = _blocks(12)
    (x if name == "x_blocks" else y)[5, 1] = bad
    estimator = _Recorder(0.9, 0.9, 0.9)
    with pytest.raises(ValueError, match=f"{name} must be finite"):
        regime.regime_check(x, y, [NEUTRAL] * 12, 0.9, estimator)
    assert estimator.calls == []


@pytest.mark.parametrize(
    ("x", "y", "phases", "full_r", "match"),
    [
        (np.zeros((12,)), np.zeros((12,)), [NEUTRAL] * 12, 0.1, "x_blocks must have shape"),
        (np.zeros((12, 3)), np.zeros((12, 4)), [NEUTRAL] * 12, 0.1, "y_blocks must have shape"),
        (np.zeros((12, 3)), np.zeros((11, 3)), [NEUTRAL] * 12, 0.1, "differ in shape"),
        (np.zeros((12, 3)), np.zeros((12, 3)), [NEUTRAL] * 11, 0.1, "11 block phases"),
        (np.zeros((12, 3)), np.zeros((12, 3)), ["warm"] * 12, 0.1, "unknown RONI phases"),
        (np.zeros((12, 3)), np.zeros((12, 3)), [NEUTRAL] * 12, 1.5, "full_r must lie"),
        (np.zeros((12, 3)), np.zeros((12, 3)), [NEUTRAL] * 12, math.inf, "full_r must lie"),
    ],
)
def test_invalid_regime_inputs(
    x: NDArray[np.float64],
    y: NDArray[np.float64],
    phases: list[str],
    full_r: float,
    match: str,
) -> None:
    with pytest.raises(ValueError, match=match):
        regime.regime_check(x, y, phases, full_r, _Recorder(0.0, 0.0, 0.0))


@pytest.mark.parametrize("results", [(1.2,), (0.5, 1.2, 0.5), (0.5, 0.5, -math.inf)])
def test_out_of_range_estimator_result_is_rejected(results: tuple[float, ...]) -> None:
    x, y = _blocks(12)
    with pytest.raises(ValueError, match="estimator result must lie"):
        regime.regime_check(x, y, [NEUTRAL] * 12, 0.5, _Recorder(*results))


# --- result containers ------------------------------------------------------------------------


def test_phase_check_derives_its_outcome_from_its_values() -> None:
    flipped = PhaseCheck(EL_NINO, 10, 0.5, -0.9)
    assert flipped.evaluable
    assert flipped.sign_flip
    assert flipped.beyond_tolerance
    assert flipped.unstable
    too_few = PhaseCheck(LA_NINA, MIN_REMAINING - 1, 0.5, math.nan)
    assert too_few.not_evaluable_reason == regime.REASON_TOO_FEW_REMAINING
    assert not too_few.sign_flip
    assert not too_few.beyond_tolerance
    full_missing = PhaseCheck(LA_NINA, MIN_REMAINING, math.nan, math.nan)
    assert full_missing.not_evaluable_reason == regime.REASON_FULL_R_NOT_FINITE
    stable = PhaseCheck(EL_NINO, MIN_REMAINING, -0.4, -0.4 + TOL)
    assert stable.evaluable
    assert not stable.unstable


def test_inconsistent_regime_outcome_cannot_hide_a_downgrade() -> None:
    # A sign flip and a too-few-remaining check, which earlier stored flags
    # could have reported as stable and evaluable.
    outcome = RegimeOutcome(
        0.5, (PhaseCheck(EL_NINO, 10, 0.5, -0.9), PhaseCheck(LA_NINA, 3, 0.5, math.nan))
    )
    assert outcome.downgrade
    assert outcome.qualifier == NOT_EVALUABLE_QUALIFIER
    with pytest.raises(ValueError, match="a re-estimate exists only with at least 8"):
        PhaseCheck(LA_NINA, 3, 0.5, 0.5)


@pytest.mark.parametrize(
    ("args", "match"),
    [
        ((NEUTRAL, 10, 0.1, 0.1), "unknown excluded phase"),
        ((EL_NINO, -1, 0.1, math.nan), "n_remaining must be a non-negative int"),
        ((EL_NINO, True, 0.1, math.nan), "n_remaining must be a non-negative int"),
        ((EL_NINO, 10.0, 0.1, 0.1), "n_remaining must be a non-negative int"),
        ((EL_NINO, 10, 1.1, 0.1), "full_r must lie in"),
        ((EL_NINO, 10, 0.1, -1.1), "r_excluded must lie in"),
        ((EL_NINO, 10, 0.1, math.inf), "r_excluded must lie in"),
        ((EL_NINO, MIN_REMAINING - 1, 0.1, 0.1), "a re-estimate exists only"),
        ((EL_NINO, 10, math.nan, 0.1), "a re-estimate exists only"),
    ],
)
def test_phase_check_invariants(args: tuple[Any, ...], match: str) -> None:
    with pytest.raises(ValueError, match=match):
        PhaseCheck(*args)


def test_regime_outcome_invariants_and_lookup() -> None:
    el_nino = PhaseCheck(EL_NINO, 10, 0.3, 0.3)
    la_nina = PhaseCheck(LA_NINA, 9, 0.3, 0.2)
    with pytest.raises(ValueError, match="checks must cover"):
        RegimeOutcome(0.3, (la_nina, el_nino))
    with pytest.raises(ValueError, match="checks must cover"):
        RegimeOutcome(0.3, (el_nino,))
    with pytest.raises(
        ValueError, match=r"la_nina check full_r 0\.4 is not the outcome full_r 0\.3"
    ):
        RegimeOutcome(0.3, (el_nino, PhaseCheck(LA_NINA, 9, 0.4, 0.2)))
    with pytest.raises(
        ValueError, match=r"el_nino check full_r 0\.3 is not the outcome full_r nan"
    ):
        RegimeOutcome(math.nan, (el_nino, la_nina))
    outcome = RegimeOutcome(0.3, (el_nino, la_nina))
    assert outcome.check(LA_NINA) is la_nina
    with pytest.raises(ValueError, match="unknown excluded phase"):
        outcome.check(NEUTRAL)
    missing = tuple(PhaseCheck(phase, 9, math.nan, math.nan) for phase in regime.EXCLUDED_PHASES)
    assert RegimeOutcome(math.nan, missing).qualifier == NOT_EVALUABLE_QUALIFIER

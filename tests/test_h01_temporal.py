"""Tests for the H01 calendar, folds, and season-year eligibility (synthetic; no data)."""

from __future__ import annotations

import calendar
from typing import Any

import numpy as np
import pytest

from scripts.h01 import config, temporal
from scripts.h01.temporal import Month

STUDY = temporal.month_range(config.STUDY_START, config.STUDY_END)


# --- months -------------------------------------------------------------------


def test_check_month_normalizes_integral_types() -> None:
    pair: Any = (np.int64(1990), np.int32(3))  # NumPy integers, as read from arrays
    month = temporal.check_month(pair)
    assert month == (1990, 3)
    assert all(type(part) is int for part in month)


@pytest.mark.parametrize(
    "bad",
    [
        (1990, 0),
        (1990, 13),
        (1990.0, 1),
        (1990, 1.0),
        (True, 1),
        (1990, True),
        ("1990", "01"),
        (1990,),
        (1990, 1, 1),
        "1990-01",
        1990,
        None,
    ],
)
def test_check_month_rejects_invalid(bad: object) -> None:
    with pytest.raises(ValueError, match="month"):
        temporal.check_month(bad)  # type: ignore[arg-type]


def test_month_index_and_months_between() -> None:
    assert temporal.month_index((0, 1)) == 0
    assert temporal.month_index((1982, 1)) == 12 * 1982
    assert temporal.months_between((1982, 1), (1996, 9)) == 176
    assert temporal.months_between((1996, 9), (1982, 1)) == -176


@pytest.mark.parametrize(
    ("month", "k", "expected"),
    [
        ((1996, 12), 1, (1997, 1)),
        ((1997, 1), -4, (1996, 9)),
        ((2000, 5), 0, (2000, 5)),
        ((2000, 1), -13, (1998, 12)),
        ((1982, 1), 515, (2024, 12)),
        ((1997, 1), np.int64(3), (1997, 4)),
    ],
)
def test_add_months(month: Month, k: int, expected: Month) -> None:
    assert temporal.add_months(month, k) == expected


@pytest.mark.parametrize("k", [1.0, True, "1"])
def test_add_months_rejects_non_integer_offsets(k: object) -> None:
    with pytest.raises(ValueError, match="month offset"):
        temporal.add_months((2000, 1), k)  # type: ignore[arg-type]


def test_month_range_is_inclusive_and_crosses_years() -> None:
    assert temporal.month_range((1996, 11), (1997, 2)) == [
        (1996, 11),
        (1996, 12),
        (1997, 1),
        (1997, 2),
    ]
    assert temporal.month_range((2000, 7), (2000, 7)) == [(2000, 7)]
    assert len(STUDY) == 12 * (config.STUDY_END[0] - config.STUDY_START[0] + 1)
    assert STUDY[0] == config.STUDY_START
    assert STUDY[-1] == config.STUDY_END


def test_month_range_rejects_reversed_bounds() -> None:
    with pytest.raises(ValueError, match="ends before it starts"):
        temporal.month_range((1997, 2), (1997, 1))


@pytest.mark.parametrize("bad", [None, ((1990, 1),), ((1990, 1), (1990, 2), (1990, 3)), 5])
def test_check_window_rejects_non_pairs(bad: object) -> None:
    with pytest.raises(ValueError, match="window must be"):
        temporal.check_window(bad)  # type: ignore[arg-type]


def test_check_window_validates_its_months() -> None:
    window: Any = ((np.int64(1990), 1), (1990, 12))
    assert temporal.check_window(window) == ((1990, 1), (1990, 12))
    with pytest.raises(ValueError, match="invalid month"):
        temporal.check_window(((1990, 13), (1991, 1)))


def test_in_window_is_inclusive() -> None:
    window = ((1997, 4), (2010, 12))
    assert temporal.in_window((1997, 4), window)
    assert temporal.in_window((2010, 12), window)
    assert not temporal.in_window((1997, 3), window)
    assert not temporal.in_window((2011, 1), window)


def test_days_in_month_is_gregorian() -> None:
    assert temporal.days_in_month((2000, 2)) == 29
    assert temporal.days_in_month((1900, 2)) == 28
    assert temporal.days_in_month((2024, 2)) == 29
    assert temporal.days_in_month((2023, 2)) == 28
    assert temporal.days_in_month((1997, 4)) == 30
    assert temporal.days_in_month((1997, 12)) == 31
    for year, number in STUDY:
        assert temporal.days_in_month((year, number)) == calendar.monthrange(year, number)[1]


# --- seasons ------------------------------------------------------------------


@pytest.mark.parametrize(
    ("month", "expected"),
    [
        ((1996, 12), ("DJF", 1997)),
        ((1997, 1), ("DJF", 1997)),
        ((1997, 2), ("DJF", 1997)),
        ((1997, 3), ("MAM", 1997)),
        ((1997, 5), ("MAM", 1997)),
        ((1997, 6), ("JJA", 1997)),
        ((1997, 8), ("JJA", 1997)),
        ((1997, 9), ("SON", 1997)),
        ((1997, 11), ("SON", 1997)),
        ((2024, 12), ("DJF", 2025)),
    ],
)
def test_season_of_labels_djf_by_its_january_year(month: Month, expected: tuple[str, int]) -> None:
    assert temporal.season_of(month) == expected


def test_season_of_round_trips_through_season_months() -> None:
    for month in STUDY:
        season_id, season_year = temporal.season_of(month)
        assert month in temporal.season_months(season_id, season_year)


def test_season_months() -> None:
    assert temporal.season_months("DJF", 1998) == ((1997, 12), (1998, 1), (1998, 2))
    assert temporal.season_months("MAM", 2000) == ((2000, 3), (2000, 4), (2000, 5))
    assert temporal.season_months("JJA", 2000) == ((2000, 6), (2000, 7), (2000, 8))
    year: Any = np.int64(2000)
    assert temporal.season_months("SON", year) == ((2000, 9), (2000, 10), (2000, 11))
    seasons = {sid for sid, _ in config.SEASONS}
    assert seasons == {"DJF", "MAM", "JJA", "SON"}


def test_season_months_rejects_unknown_season_and_bad_year() -> None:
    with pytest.raises(ValueError, match="unknown season"):
        temporal.season_months("DJFM", 2000)
    with pytest.raises(ValueError, match="season-year must be an integer"):
        temporal.season_months("DJF", 2000.0)  # type: ignore[arg-type]


@pytest.mark.parametrize("season_id", [["DJF"], {"DJF"}, ("DJF",), None, 1, b"DJF"])
def test_non_string_season_ids_raise_value_error(season_id: object) -> None:
    # Unhashable IDs must not leak a TypeError from the lookup (hard rule 6).
    with pytest.raises(ValueError, match="unknown season"):
        temporal.season_months(season_id, 2000)  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="unknown season"):
        temporal.calendar_season_years("T1", season_id)  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="unknown season"):
        temporal.eligible_season_years("T1", season_id, lambda _m: True)  # type: ignore[arg-type]


# --- folds ------------------------------------------------------------------


def test_scoring_windows_embargo_three_months() -> None:
    assert temporal.scoring_window("T1") == ((1997, 4), (2010, 12))
    assert temporal.scoring_window("T2") == ((2011, 4), (2024, 12))


def test_development_windows_purge_three_months() -> None:
    assert temporal.development_window("T1") == ((1982, 1), (1996, 9))
    assert temporal.development_window("T2") == ((1982, 1), (2010, 9))


def test_t2_development_keeps_the_t1_purge_and_embargo_months() -> None:
    # Design lock E3 row: T2 develops on eligible E1+E2 records after the T2
    # boundary purge only; the T1 boundary removes nothing from T2 development.
    dev_t2 = temporal.development_window("T2")
    t1_boundary_months = temporal.month_range((1996, 10), (1997, 3))
    assert all(temporal.in_window(m, dev_t2) for m in t1_boundary_months)
    assert not any(
        temporal.in_window(m, temporal.development_window("T1")) for m in t1_boundary_months
    )
    assert not any(
        temporal.in_window(m, dev_t2) for m in temporal.month_range((2010, 10), (2010, 12))
    )


def test_fold_windows_follow_the_frozen_boundaries() -> None:
    for fold_id, first, last in config.OUTER_FOLDS:
        score_first, score_last = temporal.scoring_window(fold_id)
        dev_first, dev_last = temporal.development_window(fold_id)
        assert temporal.months_between(first, score_first) == config.PURGE_MONTHS
        assert score_last == last
        assert dev_first == config.STUDY_START == config.E1[1]
        # The P purged months lie strictly between development and the boundary.
        assert temporal.months_between(dev_last, first) == config.PURGE_MONTHS + 1
        assert temporal.months_between(dev_last, score_first) == 2 * config.PURGE_MONTHS + 1


def test_rolling_origin_development_never_touches_its_scoring_window() -> None:
    dev_t1 = temporal.development_window("T1")
    dev_t2 = temporal.development_window("T2")
    assert set(temporal.month_range(*dev_t1)) < set(temporal.month_range(*dev_t2))
    for fold_id, _, _ in config.OUTER_FOLDS:
        dev = set(temporal.month_range(*temporal.development_window(fold_id)))
        score = set(temporal.month_range(*temporal.scoring_window(fold_id)))
        assert not dev & score
        assert max(dev) < min(score)


@pytest.mark.parametrize("fold_id", ["E1", "T3", "t1", "", ["T1"], {"T1"}, ("T1",), None, 1])
def test_unknown_fold_is_rejected(fold_id: str) -> None:
    # Non-string and unhashable IDs raise ValueError too, never TypeError (hard rule 6).
    with pytest.raises(ValueError, match="unknown outer fold"):
        temporal.scoring_window(fold_id)
    with pytest.raises(ValueError, match="unknown outer fold"):
        temporal.development_window(fold_id)
    with pytest.raises(ValueError, match="unknown outer fold"):
        temporal.calendar_season_years(fold_id, "DJF")
    with pytest.raises(ValueError, match="unknown outer fold"):
        temporal.eligible_season_years(fold_id, "DJF", lambda _m: True)


def test_inner_split_matches_config_and_two_sided_purge() -> None:
    fit, tune = temporal.inner_split()
    assert fit == config.INNER_FIT == ((1982, 1), (1989, 9))
    assert tune == config.INNER_TUNE == ((1990, 4), (1996, 12))
    boundary = (1990, 1)
    assert temporal.add_months(boundary, -config.PURGE_MONTHS - 1) == fit[1]
    assert temporal.add_months(boundary, config.PURGE_MONTHS) == tune[0]
    assert fit[0] == config.E1[1]
    assert tune[1] == config.E1[2]
    # The manifest's exact P1-a tune window keeps the T1 purge months (1996-10..12),
    # which T1 development drops; the values are used verbatim, not clipped.
    t1_purge = temporal.month_range((1996, 10), (1996, 12))
    assert all(temporal.in_window(m, tune) for m in t1_purge)
    assert not any(temporal.in_window(m, temporal.development_window("T1")) for m in t1_purge)


# --- season-years -------------------------------------------------------------


@pytest.mark.parametrize(
    ("fold_id", "season_id", "first", "last"),
    [
        ("T1", "DJF", 1998, 2010),
        ("T1", "MAM", 1998, 2010),
        ("T1", "JJA", 1997, 2010),
        ("T1", "SON", 1997, 2010),
        ("T2", "DJF", 2012, 2024),
        ("T2", "MAM", 2012, 2024),
        ("T2", "JJA", 2011, 2024),
        ("T2", "SON", 2011, 2024),
    ],
)
def test_calendar_season_years(fold_id: str, season_id: str, first: int, last: int) -> None:
    years = temporal.calendar_season_years(fold_id, season_id)
    assert years == list(range(first, last + 1))
    assert len(years) == config.EXPECTED_ELIGIBLE_SEASON_YEARS[season_id]
    window = temporal.scoring_window(fold_id)
    for year in years:
        assert all(temporal.in_window(m, window) for m in temporal.season_months(season_id, year))


def test_calendar_season_years_rejects_unknown_season() -> None:
    with pytest.raises(ValueError, match="unknown season"):
        temporal.calendar_season_years("T1", "ANN")


def test_verify_calendar_counts_passes_for_frozen_calendar() -> None:
    temporal.verify_calendar_counts()


def test_verify_calendar_counts_detects_drift(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(config.EXPECTED_ELIGIBLE_SEASON_YEARS, "JJA", 13)
    with pytest.raises(RuntimeError, match="T1 JJA has 14 calendar season-years"):
        temporal.verify_calendar_counts()


def test_eligible_season_years_all_supported() -> None:
    for fold_id, _, _ in config.OUTER_FOLDS:
        for season_id, _ in config.SEASONS:
            assert temporal.eligible_season_years(
                fold_id, season_id, lambda _m: True
            ) == temporal.calendar_season_years(fold_id, season_id)


def test_any_abstained_month_makes_its_season_year_ineligible() -> None:
    abstained = {(1999, 12), (2004, 7)}
    consulted: list[Month] = []

    def supported(month: Month) -> bool:
        consulted.append(month)
        return month not in abstained

    djf = temporal.eligible_season_years("T1", "DJF", supported)
    assert 2000 not in djf
    assert djf == [y for y in range(1998, 2011) if y != 2000]
    assert set(consulted) <= set(temporal.month_range(*temporal.scoring_window("T1")))
    jja = temporal.eligible_season_years("T1", "JJA", supported)
    assert jja == [y for y in range(1997, 2011) if y != 2004]
    # The abstained months belong to no other season, so those stay complete.
    assert temporal.eligible_season_years("T1", "MAM", supported) == list(range(1998, 2011))
    assert temporal.eligible_season_years("T2", "DJF", supported) == list(range(2012, 2025))


def test_eligible_season_years_accepts_numpy_booleans() -> None:
    def supported(month: Month) -> Any:
        return np.bool_(month[0] != 2015)

    years = temporal.eligible_season_years("T2", "SON", supported)
    assert years == [y for y in range(2011, 2025) if y != 2015]


def test_no_supported_month_leaves_no_eligible_season_year() -> None:
    assert temporal.eligible_season_years("T2", "MAM", lambda _m: False) == []


@pytest.mark.parametrize("bad", [None, True, {(1997, 4): True}])
def test_eligible_season_years_requires_a_callable(bad: object) -> None:
    with pytest.raises(ValueError, match="month_supported must be callable"):
        temporal.eligible_season_years("T1", "JJA", bad)  # type: ignore[arg-type]

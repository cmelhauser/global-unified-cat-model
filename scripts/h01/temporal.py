"""H01 calendar: months, UTC seasons, fold windows, and season-year eligibility.

Implements the manifest calendar rules: the `P1` rolling-origin outer folds with
the two-sided three-month purge/embargo of the design lock, the `P1-a` inner
split, `P2-a` season-year labelling (a `DJF` season-year is labelled by its
January year and contains the preceding December), `P2-c` complete
season-years, and R4 rule 3 (a season-year with any abstained month is
ineligible). Every boundary comes from :mod:`scripts.h01.config`; no date is
re-typed here. Months are ``(year, month)`` tuples on the Gregorian calendar.
"""

from __future__ import annotations

import calendar
import numbers
from collections.abc import Callable

from scripts.h01 import config

Month = tuple[int, int]
Window = tuple[Month, Month]  # (first, last), both inclusive


def _is_int(value: object) -> bool:
    return isinstance(value, numbers.Integral) and not isinstance(value, bool)


def check_month(month: Month) -> Month:
    """Return ``month`` as a validated ``(year, month)`` tuple of Python ints."""
    try:
        year, number = month
    except (TypeError, ValueError):
        raise ValueError(f"month must be a (year, month) pair: {month!r}") from None
    if not (_is_int(year) and _is_int(number)) or not 1 <= number <= 12:
        raise ValueError(f"invalid month: {month!r}")
    return int(year), int(number)


def month_index(month: Month) -> int:
    """Return the absolute month count ``12 * year + (month - 1)``."""
    year, number = check_month(month)
    return 12 * year + number - 1


def months_between(start: Month, end: Month) -> int:
    """Return the signed number of months from ``start`` to ``end``."""
    return month_index(end) - month_index(start)


def add_months(month: Month, k: int) -> Month:
    """Return the month ``k`` calendar months after ``month`` (``k`` may be negative)."""
    if not _is_int(k):
        raise ValueError(f"month offset must be an integer: {k!r}")
    year, number0 = divmod(month_index(month) + int(k), 12)
    return year, number0 + 1


def check_window(window: Window) -> Window:
    """Return a validated inclusive ``(first, last)`` window with ``first <= last``."""
    try:
        first, last = window
    except (TypeError, ValueError):
        raise ValueError(f"window must be a (first, last) pair: {window!r}") from None
    first, last = check_month(first), check_month(last)
    if months_between(first, last) < 0:
        raise ValueError(f"window ends before it starts: {window!r}")
    return first, last


def month_range(start: Month, end: Month) -> list[Month]:
    """Return every month from ``start`` to ``end`` inclusive."""
    first, last = check_window((start, end))
    return [add_months(first, k) for k in range(months_between(first, last) + 1)]


def in_window(month: Month, window: Window) -> bool:
    """Return whether ``month`` lies inside the inclusive ``window``."""
    first, last = check_window(window)
    index = month_index(month)
    return month_index(first) <= index <= month_index(last)


def days_in_month(month: Month) -> int:
    """Return the number of days in ``month`` on the (proleptic) Gregorian calendar."""
    year, number = check_month(month)
    return calendar.monthrange(year, number)[1]


def _season(season_id: str) -> tuple[int, int, int]:
    # The str check comes first so an unhashable ID raises ValueError, not TypeError.
    months = dict(config.SEASONS).get(season_id) if isinstance(season_id, str) else None
    if months is None:
        raise ValueError(f"unknown season: {season_id!r}")
    return months


def _fold(fold_id: str) -> Window:
    folds = {fold: (first, last) for fold, first, last in config.OUTER_FOLDS}
    window = folds.get(fold_id) if isinstance(fold_id, str) else None
    if window is None:
        raise ValueError(f"unknown outer fold: {fold_id!r}")
    return window


def season_of(month: Month) -> tuple[str, int]:
    """Return ``(season_id, season_year)``; December of year y is `DJF` of y + 1 (`P2-a`)."""
    year, number = check_month(month)
    [(season_id, months)] = [(sid, ms) for sid, ms in config.SEASONS if number in ms]
    # A month later in the year than its season's last month wraps into the next year.
    return season_id, year + 1 if number > months[-1] else year


def season_months(season_id: str, season_year: int) -> tuple[Month, Month, Month]:
    """Return the three months of a season-year in chronological order (`P2-a`)."""
    months = _season(season_id)
    if not _is_int(season_year):
        raise ValueError(f"season-year must be an integer: {season_year!r}")
    year = int(season_year)
    first, second, third = (
        (year - 1 if number > months[-1] else year, number) for number in months
    )
    return first, second, third


def scoring_window(fold_id: str) -> Window:
    """Return a fold's scored months: the fold minus its leading `PURGE_MONTHS` embargo (P1)."""
    first, last = _fold(fold_id)
    return add_months(first, config.PURGE_MONTHS), last


def development_window(fold_id: str) -> Window:
    """Return a fold's rolling-origin development months (P1).

    Development runs from the start of E1 to the month before the purge, i.e.
    it excludes the `PURGE_MONTHS` months immediately before the fold boundary.
    T2 therefore develops on E1+E2 minus 2010-10 -- 2010-12; the T1 purge and
    embargo months (1996-10 -- 1997-03) are T2 development, as in the design
    lock's E3 row ("eligible E1+E2 records after the T2 boundary purge").
    """
    first, _ = _fold(fold_id)
    return config.E1[1], add_months(first, -config.PURGE_MONTHS - 1)


def inner_split() -> tuple[Window, Window]:
    """Return the `P1-a` inner ``(fit_window, tune_window)`` (development-only; never scored).

    The windows are the manifest's exact `P1-a` values. The tune window ends at
    1996-12, so it includes the three T1 purge months that `development_window`
    removes from T1 development.
    """
    return config.INNER_FIT, config.INNER_TUNE


def calendar_season_years(fold_id: str, season_id: str) -> list[int]:
    """Return the season-years whose three months all lie in the fold's scoring window (`P2-c`)."""
    window = scoring_window(fold_id)
    _season(season_id)
    return [
        season_year
        for season_year in range(window[0][0], window[1][0] + 2)
        if all(in_window(m, window) for m in season_months(season_id, season_year))
    ]


def verify_calendar_counts() -> None:
    """Raise unless the calendar season-year counts equal the manifest's 13/13/14/14 (`P2`)."""
    for fold_id, _, _ in config.OUTER_FOLDS:
        for season_id, _ in config.SEASONS:
            count = len(calendar_season_years(fold_id, season_id))
            expected = config.EXPECTED_ELIGIBLE_SEASON_YEARS[season_id]
            if count != expected:
                raise RuntimeError(
                    f"{fold_id} {season_id} has {count} calendar season-years; "
                    f"the manifest expects {expected}"
                )


def eligible_season_years(
    fold_id: str, season_id: str, month_supported: Callable[[Month], bool]
) -> list[int]:
    """Return calendar season-years whose three months are all supported.

    A month below the coverage threshold is abstained (R4 rule 3), and under
    `P2-c` a season-year with any abstained month is ineligible.
    """
    if not callable(month_supported):
        raise ValueError(f"month_supported must be callable: {month_supported!r}")
    return [
        season_year
        for season_year in calendar_season_years(fold_id, season_id)
        if all(bool(month_supported(m)) for m in season_months(season_id, season_year))
    ]

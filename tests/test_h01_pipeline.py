"""Tests for the H01 Stage A pipeline (synthetic in-memory fixtures; no data access).

Every input is built here: coarse global grids standing in for the three
paths (OISST-like 5 degree cells with 2.5 degree offsets; ERA5-like with
descending latitudes; MERRA-2-like from -180 degrees), daily and monthly
fields whose basin values follow a seeded generator, and a synthetic RONI
table. Each cell takes the values of the basin that owns its centre (R3), so a
basin's monthly series is planted at basin level on every grid.
"""

from __future__ import annotations

import dataclasses
import inspect
import json
import math
from collections import Counter
from collections.abc import Callable, Iterator, Sequence
from datetime import date, timedelta
from pathlib import Path
from typing import Any

import numpy as np
import pytest
from numpy.typing import NDArray

from scripts.h01 import config, pipeline
from scripts.h01.classify import (
    EXPLORATORY,
    FLAG_CIRCULARITY,
    FLAG_CONTEXT_ONLY,
    FLAG_MERRA2_DEPENDENT_SPAN,
    REASON_NO_BY,
    REASON_NOT_EVALUABLE,
    REASON_REGIME,
    REASON_TOO_FEW_BLOCKS,
    REASON_TOO_FEW_ELIGIBLE,
    REPLICATED_DESCRIPTIVE,
    UNSUPPORTED,
)
from scripts.h01.geometry import centre_in_basin
from scripts.h01.inference import (
    benjamini_yekutieli,
    bootstrap_interval,
    pearson,
    permutation_pvalue,
    spearman,
    stratum_generator,
)
from scripts.h01.readers import OisstDay, WindMonth
from scripts.h01.regime import CPC_SEASONS, EL_NINO, LA_NINA
from scripts.h01.temporal import (
    days_in_month,
    development_window,
    month_range,
    season_months,
    season_of,
)
from scripts.h01.transforms import abstain_below_coverage, apply_series_transform

ERA5 = config.PATH_ERA5
MERRA2 = config.PATH_MERRA2
OISST = config.PATH_OISST
BASELINE = config.BASELINE_CROSSWALK
ADJUSTED = config.PRIMARY_SERIES_TRANSFORM
U_COMPONENT, V_COMPONENT = config.COMPONENTS
LEDGER = "H01-BASIN-MASK-LEDGER-synthetic-test"

MONTHS = month_range(config.STUDY_START, config.STUDY_END)
BASINS = config.REPORTING_BASIN_IDS
N_BASINS = len(BASINS)
SEASON = np.array([season_of(m)[0] for m in MONTHS])
SEASON_YEAR = np.array([season_of(m)[1] for m in MONTHS])
YEAR = np.array([m[0] for m in MONTHS])

OISST_LATS = np.arange(-87.5, 90.0, 5.0)
OISST_LONS = np.arange(2.5, 360.0, 5.0)
ERA5_LATS = np.arange(90.0, -90.1, -5.0)
ERA5_LONS = np.arange(0.0, 360.0, 5.0)
MERRA2_LATS = np.arange(-90.0, 90.1, 5.0)
MERRA2_LONS = np.arange(-180.0, 180.0, 7.5)
GRIDS = {ERA5: (ERA5_LATS, ERA5_LONS), MERRA2: (MERRA2_LATS, MERRA2_LONS)}

# Synthetic RONI years: every overlapping season of a listed year is warm (cold).
EL_NINO_YEARS = (1982, 1987, 1991, 1997, 2002, 2004, 2009, 2015, 2018, 2019, 2023)
LA_NINA_YEARS = (1988, 1999, 2000, 2007, 2010, 2011, 2017, 2021, 2022)

# Test-only replicate overrides. The smallest permutation p-value is 1 / 1001, and BY
# over 128 tests at q = 0.05 rejects k such p-values once k * q / (m * c(m)) >= 1 / 1001,
# that is k >= 14; the main world plants 18 primaries.
FAST = {"bootstrap_replicates": 100, "permutation_replicates": 1000}
N_RESULTS = (
    N_BASINS
    * len(config.SEASONS)
    * len(config.OUTER_FOLDS)
    * len(pipeline.WIND_PATHS)
    * len(config.SERIES_TRANSFORMS)
    * len(pipeline.MEASURES)
    * len(config.CROSSWALK_VARIANTS)
    * len(pipeline.WIND_VARIABLES)
)


def _labels(lats: NDArray[np.float64], lons: NDArray[np.float64]) -> NDArray[np.int64]:
    """Index of the basin owning each cell centre (R3), or ``N_BASINS`` for none."""
    lat2, lon2 = np.meshgrid(lats, lons, indexing="ij")
    labels = np.full(lat2.shape, N_BASINS, dtype=np.int64)
    for k, basin in enumerate(BASINS):
        labels[centre_in_basin(basin, lat2, lon2)] = k
    return labels


def roni_table(skip_year: int | None = None) -> dict[tuple[int, str], float]:
    return {
        (year, season): 1.0 if year in EL_NINO_YEARS else -1.0 if year in LA_NINA_YEARS else 0.0
        for year in range(1950, 2025)
        for season in CPC_SEASONS
        if year != skip_year
    }


class World:
    """Basin-level monthly anomalies, ice months, and wind gaps on three synthetic grids."""

    def __init__(self, seed: int = 20261004) -> None:
        self.rng = np.random.default_rng(seed)
        shape = (N_BASINS + 1, len(MONTHS))  # the last row is the no-basin background
        self.sst = self.rng.normal(size=shape)
        self.du = self.rng.normal(size=shape)
        self.dv = self.rng.normal(size=shape)
        for values in (self.sst, self.du, self.dv):
            values[N_BASINS] = 0.0
        self.ice = np.zeros(shape, dtype=bool)
        self.wind_gap = {path: np.zeros(shape, dtype=bool) for path in pipeline.WIND_PATHS}

    @staticmethod
    def select(
        basin: str, season: str | None = None, years: Sequence[int] | None = None
    ) -> tuple[int, NDArray[np.bool_]]:
        months = np.ones(len(MONTHS), dtype=bool) if season is None else season == SEASON
        if years is not None:
            months &= np.isin(YEAR if season is None else SEASON_YEAR, list(years))
        return BASINS.index(basin), months

    def plant(self, basin: str, season: str) -> None:
        """A stable association: dU follows SST, dV opposes it, in every season-year."""
        k, months = self.select(basin, season)
        n = int(months.sum())
        self.du[k, months] = self.sst[k, months] + 0.6 * self.rng.normal(size=n)
        self.dv[k, months] = -0.8 * self.sst[k, months] + 0.5 * self.rng.normal(size=n)

    def plant_el_nino_only(self, basin: str, season: str) -> None:
        """A strong association in the scored El Nino season-years only, small noise otherwise.

        The large T1 values come in sign-mirrored pairs, so they cancel in T2's
        development climatology; otherwise the shared climatology offsets would
        correlate the small non-El Nino values of both series.
        """
        k, months = self.select(basin, season)
        for values in (self.sst, self.du, self.dv):
            values[k, months] = 0.3 * self.rng.normal(size=int(months.sum()))
        warm = months & np.isin(SEASON_YEAR, [y for y in EL_NINO_YEARS if y >= 1997])
        for first, second in ((1997, 2002), (2004, 2009)):
            large = 5.0 * self.rng.normal(size=3)
            self.sst[k, months & (first == SEASON_YEAR)] = large
            self.sst[k, months & (second == SEASON_YEAR)] = -large
        t2 = warm & (SEASON_YEAR > 2010)
        self.sst[k, t2] = 5.0 * self.rng.normal(size=int(t2.sum()))
        n_warm = int(warm.sum())
        self.du[k, warm] = self.sst[k, warm] + 0.1 * self.rng.normal(size=n_warm)
        self.dv[k, warm] = -self.sst[k, warm] + 0.1 * self.rng.normal(size=n_warm)

    def freeze(
        self, basin: str, season: str | None = None, years: Sequence[int] | None = None
    ) -> None:
        """Ice on every day of the selected months (`D1`): OISST cell-months invalid."""
        k, months = self.select(basin, season, years)
        self.ice[k, months] = True

    def thaw(self, basin: str, season: str, years: Sequence[int]) -> None:
        k, months = self.select(basin, season, years)
        self.ice[k, months] = False

    def blank_winds(self, basin: str, paths: Sequence[str] = pipeline.WIND_PATHS) -> None:
        """Missing 200 hPa winds in every month: reanalysis cell-months invalid."""
        k, _ = self.select(basin)
        for path in paths:
            self.wind_gap[path][k] = True

    def oisst_days(self) -> Callable[[], Iterator[OisstDay]]:
        labels = _labels(OISST_LATS, OISST_LONS)
        land = np.broadcast_to(np.abs(OISST_LATS)[:, None] > 80.0, labels.shape)
        err = np.where(land, np.nan, 0.3)

        def days() -> Iterator[OisstDay]:
            for i, (year, number) in enumerate(MONTHS):
                sst = 20.0 + 2.0 * np.sin(2.0 * np.pi * (number - 1) / 12.0) + self.sst[labels, i]
                sst[land] = np.nan
                ice = np.where(self.ice[labels, i], 0.5, np.nan)
                for day in range(1, days_in_month((year, number)) + 1):
                    yield OisstDay(date(year, number, day), OISST_LATS, OISST_LONS, sst, err, ice)

        return days

    def winds(self, path: str) -> list[WindMonth]:
        lats, lons = GRIDS[path]
        labels = _labels(lats, lons)
        calm = np.zeros(labels.shape)
        months = []
        for i, (year, number) in enumerate(MONTHS):
            u200 = 10.0 + 3.0 * np.cos(2.0 * np.pi * (number - 1) / 12.0) + self.du[labels, i]
            u200[self.wind_gap[path][labels, i]] = np.nan
            v200 = 1.0 + self.dv[labels, i]
            months.append(WindMonth((year, number), lats, lons, u200, calm, v200, calm))
        return months

    def inputs(self, **changes: Any) -> dict[str, Any]:
        """Keyword arguments for ``run_pipeline``; ``changes`` replace any of them."""
        land_sea = np.zeros((ERA5_LATS.size, ERA5_LONS.size))
        land_sea[np.abs(ERA5_LATS) > 80.0] = 1.0
        # Land around one ERA5 cell at the Gibraltar corner of NA leaves an
        # isolated sliver of NA water below 100 000 km^2 (rule 3).
        for lat, lon in ((35.0, 350.0), (35.0, 355.0), (40.0, 350.0)):
            land_sea[lat == ERA5_LATS, lon == ERA5_LONS] = 1.0
        frocean = np.ones((MERRA2_LATS.size, MERRA2_LONS.size))
        frocean[np.abs(MERRA2_LATS) > 80.0] = 0.0
        kwargs: dict[str, Any] = {
            "ledger_version": LEDGER,
            "oisst_days": self.oisst_days(),
            "era5_invariants": (ERA5_LATS, ERA5_LONS, land_sea, np.zeros_like(land_sea)),
            "era5_winds": self.winds(ERA5),
            "merra2_constants": (MERRA2_LATS, MERRA2_LONS, frocean, np.zeros_like(frocean)),
            "merra2_winds": self.winds(MERRA2),
            "roni": roni_table(),
            **FAST,
        }
        kwargs.update(changes)
        return kwargs


def main_world() -> World:
    """Planted, regime-only, noise, and coverage-failure strata (see each line)."""
    world = World()
    for basin in ("NA", "WNP"):
        world.plant(basin, "DJF")  # replicated descriptive; SON stays noise
        world.freeze(basin, "MAM")  # coverage failure in one season only
    world.plant("NA", "JJA")
    world.plant_el_nino_only("WNP", "JJA")  # downgraded by the regime check
    world.plant("ENP", "JJA")
    world.freeze("ENP", "JJA", years=range(2012, 2017))  # T2 left with 9 season-years
    for season in ("DJF", "MAM", "SON"):
        world.freeze("ENP", season)
    for basin in ("NI", "SP", "SA", "MED"):
        world.freeze(basin)
    world.blank_winds("SI")  # wind coverage failure
    return world


def default_world() -> World:
    """Only NA JJA in T1 has data; its development years are all abstained."""
    world = World(seed=7)
    for basin in BASINS:
        world.freeze(basin)
        world.blank_winds(basin, paths=(MERRA2,))
    world.thaw("NA", "JJA", years=range(1997, 2011))
    return world


@pytest.fixture(scope="module")
def main() -> pipeline.PipelineResult:
    return pipeline.run_pipeline(**main_world().inputs())


@pytest.fixture(scope="module")
def tiny() -> pipeline.PipelineResult:
    kwargs = default_world().inputs()
    for name in FAST:
        del kwargs[name]  # the frozen 10 000 replicates
    return pipeline.run_pipeline(**kwargs)


def _result(
    run: pipeline.PipelineResult,
    basin: str,
    season: str,
    fold: str,
    path: str = ERA5,
    variant: str = BASELINE,
    variable: str = U_COMPONENT,
    kind: str = ADJUSTED,
    measure: str = pipeline.PEARSON,
) -> pipeline.AssociationResult:
    [result] = [
        r
        for r in run.results
        if (r.basin_id, r.season, r.fold_id, r.path, r.crosswalk_variant)
        == (basin, season, fold, path, variant)
        and (r.variable, r.series_transform, r.measure) == (variable, kind, measure)
    ]
    return result


def _classes(run: pipeline.PipelineResult) -> dict[tuple[str, str, str], Any]:
    return {(c.basin_id, c.season, c.component): c for c in run.classifications}


# --- End-to-end outcomes ------------------------------------------------------------


@pytest.mark.parametrize(("basin", "season"), [("NA", "DJF"), ("NA", "JJA"), ("WNP", "DJF")])
def test_planted_stable_association_is_replicated_descriptive(
    main: pipeline.PipelineResult, basin: str, season: str
) -> None:
    classes = _classes(main)
    for component, sign in zip(config.COMPONENTS, (1.0, -1.0)):
        classified = classes[(basin, season, component)]
        assert classified.result_class == REPLICATED_DESCRIPTIVE
        assert classified.reasons == ()
        assert classified.qualifiers == ()
        for fold in pipeline.FOLD_IDS:
            primary = _result(main, basin, season, fold, variable=component)
            assert primary.supported and primary.by_rejected
            assert sign * primary.estimate > 0.6
            assert primary.result_class == REPLICATED_DESCRIPTIVE
            assert primary.pvalue == pytest.approx(1.0 / 1001.0)


@pytest.mark.parametrize(("basin", "season"), [("NA", "SON"), ("WNP", "SON")])
def test_pure_noise_is_unsupported_without_a_by_surviving_association(
    main: pipeline.PipelineResult, basin: str, season: str
) -> None:
    classes = _classes(main)
    for component in config.COMPONENTS:
        assert classes[(basin, season, component)].result_class == UNSUPPORTED
        assert classes[(basin, season, component)].reasons == (REASON_NO_BY,)
        for fold in pipeline.FOLD_IDS:
            primary = _result(main, basin, season, fold, variable=component)
            assert primary.supported and not primary.by_rejected


def test_regime_instability_downgrades_a_planted_result(main: pipeline.PipelineResult) -> None:
    classes = _classes(main)
    regimes = {(r.basin_id, r.season, r.component, r.fold_id): r for r in main.regimes}
    for component in config.COMPONENTS:
        classified = classes[("WNP", "JJA", component)]
        # Every P7 stability condition held; only R2(b) lowers the class.
        assert classified.result_class == EXPLORATORY
        assert classified.reasons == (REASON_REGIME,)
        for fold in pipeline.FOLD_IDS:
            record = regimes[("WNP", "JJA", component, fold)]
            assert record.downgrade and record.qualifier is None
            assert record.transform_id == "H01-T-RONI-PHASE-v1"
            assert record.block_phases.count(EL_NINO) == 4
            assert record.outcome.check(EL_NINO).unstable
            assert not record.outcome.check(LA_NINA).unstable
            assert record.flags == ()
            primary = _result(main, "WNP", "JJA", fold, variable=component)
            assert primary.by_rejected and primary.result_class == EXPLORATORY


def test_coverage_failure_abstains_months_and_leaves_the_stratum_unsupported(
    main: pipeline.PipelineResult,
) -> None:
    classes = _classes(main)
    t2_reasons = (f"T2: {REASON_TOO_FEW_ELIGIBLE}", f"T2: {REASON_TOO_FEW_BLOCKS}")
    for component in config.COMPONENTS:
        assert classes[("ENP", "JJA", component)].result_class == UNSUPPORTED
        assert classes[("ENP", "JJA", component)].reasons == t2_reasons
        t1 = _result(main, "ENP", "JJA", "T1", variable=component)
        t2 = _result(main, "ENP", "JJA", "T2", variable=component)
        assert t1.supported and t1.by_rejected and t1.effective_blocks == 14
        # Season-years 2012--2016 have an iced July, so they are ineligible (R4 rule 3).
        assert t2.eligible_season_years == (2011, *range(2017, 2025))
        assert t2.effective_blocks == 9
        assert not t2.supported and math.isnan(t2.pvalue) and t2.bootstrap_replicates is None
        assert t2.unsupported_reasons == (REASON_TOO_FEW_ELIGIBLE, REASON_TOO_FEW_BLOCKS)
        assert math.isfinite(t2.estimate)  # still recorded
    months = {(m.path, m.basin_id, m.crosswalk_variant, m.month): m for m in main.support_months}
    for year in range(2012, 2017):
        july = months[(OISST, "ENP", BASELINE, (year, 7))]
        assert july.coverage < config.COVERAGE_THRESHOLD and not july.supported
    assert months[(OISST, "ENP", BASELINE, (2017, 7))].supported
    failed = [(b, "DJF") for b in ("NI", "SP", "SA", "MED", "SI")] + [("NA", "MAM"), ("WNP", "MAM")]
    for basin, season in failed:
        for component in config.COMPONENTS:
            classified = classes[(basin, season, component)]
            assert classified.result_class == UNSUPPORTED
            assert f"T1: {REASON_TOO_FEW_ELIGIBLE}" in classified.reasons
            assert f"T2: {REASON_TOO_FEW_ELIGIBLE}" in classified.reasons
    assert not any(
        m.supported for m in main.support_months if m.basin_id == "NI" and m.path == OISST
    )
    assert not any(
        m.supported for m in main.support_months if m.basin_id == "SI" and m.path != OISST
    )


def test_exactly_128_primary_p_values_enter_benjamini_yekutieli(
    main: pipeline.PipelineResult,
) -> None:
    primaries = main.primary_results
    assert len(primaries) == config.PRIMARY_FAMILY_SIZE == 128
    keys = {(r.basin_id, r.season, r.fold_id, r.variable) for r in primaries}
    assert len(keys) == 128
    for r in primaries:
        assert (r.path, r.series_transform, r.measure, r.crosswalk_variant) == (
            ERA5,
            ADJUSTED,
            pipeline.PEARSON,
            BASELINE,
        )
        assert r.variable in config.COMPONENTS
        assert r.family_id == pipeline.PRIMARY_FAMILY_ID
    expected = benjamini_yekutieli([r.pvalue for r in primaries])
    assert [r.by_rejected for r in primaries] == expected.tolist()
    # 12 stable planted + 4 regime-only + 2 ENP JJA T1 primaries reject; noise does not.
    assert sum(r.by_rejected for r in primaries) == 18
    missing = [r for r in primaries if math.isnan(r.pvalue)]
    assert missing and not any(r.by_rejected for r in missing)
    others = [r for r in main.results if r.family_id != pipeline.PRIMARY_FAMILY_ID]
    assert len(others) == N_RESULTS - 128
    assert all(r.family_id == pipeline.SENSITIVITY_FAMILY_ID for r in others)
    assert all(r.by_rejected is None and r.result_class is None for r in others)


def test_every_result_carries_complete_identifiers(main: pipeline.PipelineResult) -> None:
    assert len(main.results) == N_RESULTS == 6912
    digest = config.configuration_digest()
    keys = set()
    for r in main.results:
        keys.add(
            (
                r.basin_id,
                r.season,
                r.fold_id,
                r.path,
                r.crosswalk_variant,
                r.variable,
                r.series_transform,
                r.measure,
            )
        )
        assert r.ledger_version == LEDGER
        assert r.configuration_digest == digest
        assert r.basin_id in config.REPORTING_BASIN_IDS
        assert r.season in pipeline.SEASON_IDS
        assert r.fold_id in pipeline.FOLD_IDS
        assert r.sst_path == OISST
        assert r.path in pipeline.WIND_PATHS
        assert r.variable in pipeline.WIND_VARIABLES
        assert r.series_transform in config.SERIES_TRANSFORMS
        assert r.transform_ids == ("H01-T-OISST-D2M-v1", "H01-T-SHEAR-v1")
        assert r.measure in (pipeline.PEARSON, pipeline.SPEARMAN)
        assert r.null_id == config.NULL_ID
        assert r.family_id in (pipeline.PRIMARY_FAMILY_ID, pipeline.SENSITIVITY_FAMILY_ID)
        assert r.crosswalk_variant in config.CROSSWALK_VARIANTS
        assert r.effective_blocks == len(r.eligible_season_years)
        assert r.interval_level == config.INTERVAL_LEVEL
        assert FLAG_CONTEXT_ONLY in r.flags
        assert r.supported == (not r.unsupported_reasons)
        if r.supported:
            assert r.bootstrap_replicates == FAST["bootstrap_replicates"]
            assert r.permutation_replicates == FAST["permutation_replicates"]
            assert r.n_degenerate_bootstrap == 0 and r.n_degenerate_permutation == 0
            assert -1.0 <= r.lower <= r.upper <= 1.0 and 0.0 < r.pvalue <= 1.0
    assert len(keys) == N_RESULTS
    resampled = Counter(r.bootstrap_replicates is not None for r in main.results)
    # Six NA and WNP season x fold strata each, plus ENP JJA T1, reach the floors.
    assert resampled == {True: 13 * 108, False: N_RESULTS - 13 * 108}


def test_flags_mark_the_merra2_dependent_span_and_the_circularity_basins(
    main: pipeline.PipelineResult,
) -> None:
    for r in main.results:
        dependent = r.path == MERRA2 and r.fold_id == "T1"
        assert (FLAG_MERRA2_DEPENDENT_SPAN in r.flags) == dependent
    for classified in main.classifications:
        assert (FLAG_CIRCULARITY in classified.flags) == (classified.basin_id in ("ENP", "SP"))
        assert classified.flags[-1] == FLAG_CONTEXT_ONLY
        source_t1 = classified.sensitivity_comparisons[0]
        assert source_t1.fold_id == "T1" and FLAG_MERRA2_DEPENDENT_SPAN in source_t1.flags
    [enp] = [r for r in main.regimes if r.basin_id == "ENP" and r.component == U_COMPONENT]
    assert enp.fold_id == "T1" and enp.flags == (FLAG_CIRCULARITY,)
    primary = _result(main, "ENP", "JJA", "T1")
    assert primary.flags == (FLAG_CIRCULARITY, FLAG_CONTEXT_ONLY)


def test_regime_checks_cover_exactly_the_supported_primary_folds(
    main: pipeline.PipelineResult,
) -> None:
    supported = {
        (r.basin_id, r.season, r.variable, r.fold_id) for r in main.primary_results if r.supported
    }
    checked = {(r.basin_id, r.season, r.component, r.fold_id) for r in main.regimes}
    assert checked == supported
    for record in main.regimes:
        primary = _result(
            main, record.basin_id, record.season, record.fold_id, variable=record.component
        )
        assert record.season_years == primary.eligible_season_years
        assert record.outcome.full_r == primary.estimate
        assert len(record.block_phases) == len(record.season_years)


def test_support_record_lists_water_sets_and_dropped_components(
    main: pipeline.PipelineResult,
) -> None:
    assert [s.path for s in main.support] == [OISST] * 24 + [ERA5] * 24 + [MERRA2] * 24
    by_key = {(s.path, s.basin_id, s.crosswalk_variant): s for s in main.support}
    for variant in config.CROSSWALK_VARIANTS:
        [sliver] = by_key[(ERA5, "NA", variant)].dropped_components
        assert (sliver.centroid_lat, sliver.centroid_lon, sliver.n_cells) == (40.0, -5.0, 1)
        assert sliver.area_km2 < config.INLAND_COMPONENT_MIN_AREA_KM2
        assert by_key[(OISST, "NA", variant)].dropped_components == ()
    for support in main.support:
        assert support.n_cells > 0 and support.water_area_m2 > 0.0
    baseline = by_key[(ERA5, "NA", BASELINE)]
    assert baseline.water_area_m2 >= by_key[(ERA5, "NA", "full-containment")].water_area_m2
    assert len(main.support_months) == 3 * 24 * len(MONTHS)
    for month in main.support_months:
        assert 0.0 <= month.coverage <= 1.0
        assert month.supported == (month.coverage >= config.COVERAGE_THRESHOLD)
    oisst = [m for m in main.support_months if m.path == OISST]
    assert all(dict(m.diagnostics).keys() == {pipeline.ERR_DIAGNOSTIC} for m in oisst)
    assert all(dict(m.means).keys() == {pipeline.SST_VARIABLE} for m in oisst)
    # NA-centred cells are iced only in MAM; the baseline also overlaps iced ENP cells.
    na = [m for m in oisst if m.basin_id == "NA" and m.crosswalk_variant == "centroid"]
    assert [m.month for m in na] == MONTHS
    for m in na:
        err = dict(m.diagnostics)[pipeline.ERR_DIAGNOSTIC]
        if season_of(m.month)[0] == "MAM":
            assert m.coverage == 0.0 and math.isnan(err) and math.isnan(dict(m.means)["sst"])
        else:
            assert m.coverage == 1.0 and err == pytest.approx(0.3)
    winds = [m for m in main.support_months if m.path != OISST]
    assert all(dict(m.means).keys() == set(pipeline.WIND_VARIABLES) for m in winds)
    assert all(m.diagnostics == () for m in winds)


def test_transforms_are_fold_specific_and_fitted_on_development_only(
    main: pipeline.PipelineResult,
) -> None:
    n_series = 24 + 2 * 24 * len(pipeline.WIND_VARIABLES)
    assert len(main.transforms) == n_series * 2 * 3
    fitted = {
        (t.path, t.basin_id, t.crosswalk_variant, t.variable, t.fold_id, t.kind): t.transform
        for t in main.transforms
    }
    for fold in pipeline.FOLD_IDS:
        for kind in config.SERIES_TRANSFORMS:
            transform = fitted[(OISST, "NA", BASELINE, "sst", fold, kind)]
            assert transform is not None
            assert transform.kind == kind and transform.dev_window == development_window(fold)
        # A basin iced in every month has no development value to detrend.
        assert fitted[(OISST, "NI", BASELINE, "sst", fold, "detrended")] is None
        frozen = fitted[(OISST, "NI", BASELINE, "sst", fold, ADJUSTED)]
        assert frozen is not None and frozen.climatology is not None
        assert all(math.isnan(v) for v in frozen.climatology)
    t1 = fitted[(ERA5, "NA", BASELINE, U_COMPONENT, "T1", ADJUSTED)]
    t2 = fitted[(ERA5, "NA", BASELINE, U_COMPONENT, "T2", ADJUSTED)]
    assert t1 is not None and t2 is not None and t1.climatology != t2.climatology


def test_primary_result_rederives_from_the_support_and_transform_records(
    main: pipeline.PipelineResult,
) -> None:
    """Rebuild one primary from the emitted records alone, with fresh stratum generators."""
    rows = {
        (m.path, m.month): m
        for m in main.support_months
        if m.basin_id == "NA" and m.crosswalk_variant == BASELINE
    }
    fitted = {
        (t.path, t.variable): t
        for t in main.transforms
        if (t.basin_id, t.crosswalk_variant, t.fold_id, t.kind) == ("NA", BASELINE, "T1", ADJUSTED)
    }
    series = {}
    for path, variable in ((OISST, "sst"), (ERA5, U_COMPONENT)):
        abstained = {
            month: abstain_below_coverage(
                dict(rows[(path, month)].means)[variable], rows[(path, month)].coverage
            )
            for month in MONTHS
        }
        record = fitted[(path, variable)]
        assert record.transform is not None
        series[path] = apply_series_transform(record.transform, abstained)
        np.testing.assert_array_equal(record.values, [series[path][m] for m in MONTHS])
    primary = _result(main, "NA", "DJF", "T1")
    assert primary.eligible_season_years == tuple(range(1998, 2011))
    x = np.array([[series[OISST][m] for m in season_months("DJF", y)] for y in range(1998, 2011)])
    y = np.array([[series[ERA5][m] for m in season_months("DJF", y)] for y in range(1998, 2011)])
    association = pipeline.estimate_association(x, y, "NA", "DJF", "T1", pearson, **FAST)
    assert (association.estimate, association.lower, association.upper, association.pvalue) == (
        primary.estimate,
        primary.lower,
        primary.upper,
        primary.pvalue,
    )
    boot = bootstrap_interval(
        x, y, stratum_generator("block-bootstrap", "NA", "DJF", "T1"), replicates=100
    )
    perm = permutation_pvalue(
        x, y, stratum_generator("block-permutation", "NA", "DJF", "T1"), replicates=1000
    )
    assert (boot.lower, boot.upper, perm.pvalue) == (primary.lower, primary.upper, primary.pvalue)
    assert primary.lag1_autocorrelation_sst == pipeline.lag1_autocorrelation(x)
    assert primary.lag1_autocorrelation_wind == pipeline.lag1_autocorrelation(y)


def test_inner_split_is_a_development_only_diagnostic(main: pipeline.PipelineResult) -> None:
    assert len(main.inner_split) == N_BASINS * 4 * 2
    diagnostics = {(d.basin_id, d.season, d.component): d for d in main.inner_split}
    expected_years = {
        "DJF": tuple(range(1991, 1997)),
        "MAM": (),  # NA MAM is iced in every year
        "JJA": tuple(range(1990, 1997)),
        "SON": tuple(range(1990, 1997)),
    }
    for season, years in expected_years.items():
        diagnostic = diagnostics[("NA", season, U_COMPONENT)]
        assert diagnostic.season_years == years
        assert diagnostic.fit_window == config.INNER_FIT
        assert diagnostic.tune_window == config.INNER_TUNE
    assert diagnostics[("NA", "DJF", U_COMPONENT)].estimate > 0.5
    assert diagnostics[("NA", "DJF", V_COMPONENT)].estimate < -0.5
    assert diagnostics[("NI", "DJF", U_COMPONENT)].season_years == ()
    assert math.isnan(diagnostics[("NI", "DJF", U_COMPONENT)].estimate)


def test_to_records_is_plain_json(main: pipeline.PipelineResult) -> None:
    records = main.to_records()
    assert set(records) == {
        "run",
        "support",
        "support_months",
        "transforms",
        "results",
        "regimes",
        "classifications",
        "inner_split",
    }
    [run] = records["run"]
    assert run == {
        "config_version": config.CONFIG_VERSION,
        "ledger_version": LEDGER,
        "configuration_digest": config.configuration_digest(),
        **FAST,
    }
    assert len(records["results"]) == N_RESULTS
    json.dumps(records, allow_nan=False)  # NaN became None; tuples became lists
    unsupported = next(r for r in records["results"] if r["effective_blocks"] == 0)
    assert unsupported["estimate"] is None and unsupported["eligible_season_years"] == []
    frozen = next(t for t in records["transforms"] if t["transform"] is None)
    assert frozen["kind"] == "detrended"
    primary = next(r for r in records["results"] if r["family_id"] == pipeline.PRIMARY_FAMILY_ID)
    assert primary["by_rejected"] in (True, False) and isinstance(primary["result_class"], str)


# --- Default replicates, determinism, and support failures --------------------------------


def test_default_path_uses_the_frozen_10000_replicates(tiny: pipeline.PipelineResult) -> None:
    parameters = inspect.signature(pipeline.run_pipeline).parameters
    assert parameters["bootstrap_replicates"].default == config.BOOTSTRAP_REPLICATES == 10_000
    assert parameters["permutation_replicates"].default == config.PERMUTATION_REPLICATES == 10_000
    assert (tiny.bootstrap_replicates, tiny.permutation_replicates) == (10_000, 10_000)
    resampled = [r for r in tiny.results if r.bootstrap_replicates is not None]
    # NA JJA T1, ERA5, raw transform: 3 crosswalks x 3 variables x 2 measures.
    assert len(resampled) == 18
    for r in resampled:
        assert (r.basin_id, r.season, r.fold_id, r.path) == ("NA", "JJA", "T1", ERA5)
        assert r.series_transform == "raw"
        assert r.bootstrap_replicates == r.permutation_replicates == 10_000
        assert r.effective_blocks == 14 and r.supported


def test_abstained_development_months_leave_the_fold_not_evaluable(
    tiny: pipeline.PipelineResult,
) -> None:
    primary = _result(tiny, "NA", "JJA", "T1")
    assert primary.effective_blocks == 14  # the counts pass, but no climatology was fitted
    assert math.isnan(primary.estimate) and primary.bootstrap_replicates is None
    assert primary.unsupported_reasons == (REASON_NOT_EVALUABLE,)
    classified = _classes(tiny)[("NA", "JJA", U_COMPONENT)]
    assert classified.result_class == UNSUPPORTED
    assert classified.reasons == (
        f"T1: {REASON_NOT_EVALUABLE}",
        f"T2: {REASON_TOO_FEW_ELIGIBLE}",
        f"T2: {REASON_TOO_FEW_BLOCKS}",
        f"T2: {REASON_NOT_EVALUABLE}",
    )
    assert tiny.regimes == ()


def test_identical_inputs_give_byte_identical_records(
    tiny: pipeline.PipelineResult, tmp_path: Path
) -> None:
    kwargs = default_world().inputs()
    for name in FAST:
        del kwargs[name]
    again = pipeline.run_pipeline(**kwargs)
    first = tmp_path / "first.json"
    second = tmp_path / "second.json"
    first.write_text(json.dumps(tiny.to_records(), sort_keys=True, allow_nan=False))
    second.write_text(json.dumps(again.to_records(), sort_keys=True, allow_nan=False))
    assert first.read_bytes() == second.read_bytes()


# --- estimate_association and lag1_autocorrelation -----------------------------------------


def _blocks(n: int, seed: int = 3) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(n, 3))
    return x, 0.7 * x + rng.normal(size=(n, 3))


def test_estimate_association_defaults_to_10000_replicates_on_a_tiny_input() -> None:
    x, y = _blocks(12)
    association = pipeline.estimate_association(x, y, "SA", "MAM", "T2")
    assert association.bootstrap is not None and association.permutation is not None
    assert association.bootstrap.replicates == association.permutation.replicates == 10_000
    assert association.supported and association.unsupported_reasons == ()
    assert association.estimate == pearson(x.ravel(), y.ravel())


def test_estimate_association_uses_fresh_stratum_generators() -> None:
    x, y = _blocks(13)
    first = pipeline.estimate_association(x, y, "NA", "DJF", "T1", spearman, 50, 50)
    again = pipeline.estimate_association(x, y, "NA", "DJF", "T1", spearman, 50, 50)
    other = pipeline.estimate_association(x, y, "NA", "DJF", "T2", spearman, 50, 50)
    assert first == again
    assert (first.lower, first.upper) != (other.lower, other.upper)
    assert first.estimate == other.estimate == spearman(x.ravel(), y.ravel())


def test_estimate_association_below_the_floors_keeps_only_the_estimate() -> None:
    x, y = _blocks(11)
    association = pipeline.estimate_association(x, y, "NA", "DJF", "T1", pearson, 50, 50)
    assert math.isfinite(association.estimate)
    assert association.bootstrap is None and association.permutation is None
    assert math.isnan(association.lower) and math.isnan(association.pvalue)
    assert association.unsupported_reasons == (REASON_TOO_FEW_ELIGIBLE,)
    x[0, 0] = np.nan
    association = pipeline.estimate_association(x, y, "NA", "DJF", "T1", pearson, 50, 50)
    assert association.unsupported_reasons == (REASON_TOO_FEW_ELIGIBLE, REASON_NOT_EVALUABLE)


def test_estimate_association_rejects_mismatched_blocks() -> None:
    x, y = _blocks(12)
    for bad_x, bad_y in ((x, y[:, :2]), (x[:, :2], y[:, :2]), (x.ravel(), y.ravel())):
        with pytest.raises(ValueError, match="share a"):
            pipeline.estimate_association(bad_x, bad_y, "NA", "DJF", "T1")


def test_lag1_autocorrelation_of_block_means() -> None:
    blocks = np.array([[1.0, 1.0, 1.0], [2.0, 2.0, 2.0], [4.0, 4.0, 4.0], [3.0, 3.0, 3.0]])
    deviations = np.array([-1.5, -0.5, 1.5, 0.5])
    expected = float(deviations[:-1] @ deviations[1:] / (deviations @ deviations))
    assert pipeline.lag1_autocorrelation(blocks) == pytest.approx(expected)
    assert math.isnan(pipeline.lag1_autocorrelation(np.empty((0, 3))))
    assert math.isnan(pipeline.lag1_autocorrelation(blocks[:1]))
    assert math.isnan(pipeline.lag1_autocorrelation(np.ones((5, 3))))


def test_study_days_span_the_frozen_period() -> None:
    first, last = pipeline.study_days()
    assert (first, last) == (date(1982, 1, 1), date(2024, 12, 31))
    assert (last - first).days + 1 == 15_706


# --- Completeness and input stops ------------------------------------------------------------


@pytest.fixture(scope="module")
def world() -> World:
    return World(seed=11)


@pytest.fixture(scope="module")
def study_days(world: World) -> tuple[OisstDay, ...]:
    return tuple(world.oisst_days()())


def _shift(day: OisstDay, days: int) -> OisstDay:
    return dataclasses.replace(day, day=day.day + timedelta(days=days))


@pytest.mark.parametrize(
    ("edit", "message"),
    [
        (lambda d: d.pop(40), "item 41 is"),
        (lambda d: d.insert(41, d[40]), "item 42 is"),
        (lambda d: d.insert(40, d.pop(41)), "item 41 is"),
        (lambda d: d.append(_shift(d[-1], 1)), "item 15707 is"),
        (lambda d: d.pop(), "15705 days for the 15706-day study period"),
        (lambda d: d.clear(), "0 days for the 15706-day study period"),
    ],
)
def test_oisst_days_must_be_complete_and_in_order(
    study_days: tuple[OisstDay, ...], edit: Callable[[list[OisstDay]], None], message: str
) -> None:
    days = list(study_days)
    edit(days)
    with pytest.raises(ValueError, match=f"OISST pass 1: {message}"):
        list(pipeline._oisst_days(lambda: days, "pass 1"))
    assert len(list(pipeline._oisst_days(lambda: study_days, "pass 1"))) == 15_706


@pytest.mark.parametrize(
    ("edit", "message"),
    [
        (lambda d: d.pop(40), "OISST pass 1: item 41 is"),
        (
            lambda d: d.__setitem__(9, dataclasses.replace(d[9], lats=d[9].lats + 1.0)),
            "OISST 1982-01-10: coordinates differ",
        ),
    ],
)
def test_the_pipeline_stops_on_an_incomplete_or_regridded_oisst_stream(
    world: World,
    study_days: tuple[OisstDay, ...],
    edit: Callable[[list[OisstDay]], None],
    message: str,
) -> None:
    days = list(study_days)
    edit(days)
    with pytest.raises(ValueError, match=message):
        pipeline.run_pipeline(**world.inputs(oisst_days=lambda: days))


def test_oisst_factory_must_repeat_itself_on_the_second_pass(world: World) -> None:
    passes = []
    first_pass = world.oisst_days()

    def factory() -> Iterator[OisstDay]:
        passes.append(len(passes))
        for record in first_pass():
            sst = record.sst.copy()
            sst[18, 0] = np.nan if passes[-1] else sst[18, 0]
            yield dataclasses.replace(record, sst=sst)

    grid, water = pipeline._oisst_static(factory)
    weights = pipeline._path_weights(OISST, grid, water)
    with pytest.raises(ValueError, match="changed between passes"):
        pipeline._oisst_support(factory, grid, water, weights)
    assert passes == [0, 1]


@pytest.mark.parametrize(
    ("edit", "message"),
    [
        (lambda m: m.pop(1), "item 2 is month \\(1982, 3\\)"),
        (lambda m: m.insert(1, m[0]), "item 2 is month \\(1982, 1\\)"),
        (lambda m: m.append(dataclasses.replace(m[-1], month=(2025, 1))), "item 517 is month"),
        (lambda m: m.pop(), "515 months for the 516-month study period"),
        (lambda m: m.clear(), "0 months for the 516-month study period"),
    ],
)
def test_wind_months_must_be_complete_and_in_order(
    world: World, edit: Callable[[list[WindMonth]], None], message: str
) -> None:
    months = world.winds(MERRA2)
    edit(months)
    with pytest.raises(ValueError, match=f"{MERRA2}: {message}"):
        list(pipeline._wind_months(MERRA2, months))
    checked = list(pipeline._wind_months(MERRA2, world.winds(MERRA2)))
    assert [month for month, _ in checked] == MONTHS


def _wrong_shape(month: WindMonth) -> WindMonth:
    trimmed = {name: getattr(month, name)[:, :-1] for name in ("u200", "u850", "v200", "v850")}
    return dataclasses.replace(month, **trimmed)


@pytest.mark.parametrize(
    ("path", "edit", "message"),
    [
        (ERA5, lambda m: m.pop(1), "item 2 is month \\(1982, 3\\)"),
        (MERRA2, lambda m: m.pop(1), "item 2 is month \\(1982, 3\\)"),
        (
            ERA5,
            lambda m: m.__setitem__(2, dataclasses.replace(m[2], lons=m[2].lons + 0.5)),
            "\\(1982, 3\\): coordinates differ",
        ),
        (ERA5, lambda m: m.__setitem__(3, _wrong_shape(m[3])), "\\(1982, 4\\): wind fields"),
    ],
)
def test_the_pipeline_stops_on_an_incomplete_or_regridded_wind_stream(
    world: World, path: str, edit: Callable[[list[WindMonth]], None], message: str
) -> None:
    months = world.winds(path)
    edit(months)
    name = "era5_winds" if path == ERA5 else "merra2_winds"
    with pytest.raises(ValueError, match=f"{path}.*{message}"):
        pipeline.run_pipeline(**world.inputs(**{name: months}))


def test_a_basin_without_static_water_is_a_stop(world: World) -> None:
    land = np.ones((ERA5_LATS.size, ERA5_LONS.size))
    invariants = (ERA5_LATS, ERA5_LONS, land, np.zeros_like(land))
    with pytest.raises(ValueError, match="basin NA has no static water cells"):
        pipeline.run_pipeline(**world.inputs(era5_invariants=invariants))


def test_every_scored_season_year_needs_a_roni_phase(world: World) -> None:
    with pytest.raises(ValueError, match="no RONI phase for season-year 2005"):
        pipeline.run_pipeline(**world.inputs(roni=roni_table(skip_year=2005)))


@pytest.mark.parametrize(
    "changes",
    [
        {"ledger_version": ""},
        {"ledger_version": "   "},
        {"ledger_version": None},
        {"bootstrap_replicates": 0},
        {"bootstrap_replicates": True},
        {"permutation_replicates": 2.5},
    ],
)
def test_invalid_run_parameters_are_rejected(world: World, changes: dict[str, Any]) -> None:
    with pytest.raises(ValueError, match=r"ledger_version|replicates"):
        pipeline.run_pipeline(**world.inputs(**changes))

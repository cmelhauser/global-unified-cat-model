"""Tests for the H01 Stage A pipeline (synthetic in-memory fixtures; no data access).

Every input is built here: coarse global grids standing in for the three
paths (OISST-like 5 degree cells with 2.5 degree offsets; ERA5-like with
descending latitudes; MERRA-2-like from -180 degrees), daily and monthly
fields whose basin values follow a seeded generator, and a synthetic RONI
table. Each cell takes the values of the basin that owns its centre (R3), so a
basin's monthly series is planted at basin level on every grid; OISST edge cells
(inside the centroid but not the full-containment water set) add noise of their
own, so the three crosswalk variants give distinct series.
"""

from __future__ import annotations

import dataclasses
import inspect
import itertools
import json
import math
import subprocess
import sys
from collections import Counter
from collections.abc import Callable, Iterator, Sequence
from datetime import date, timedelta
from pathlib import Path
from typing import Any

import numpy as np
import pytest
from numpy.typing import NDArray

from scripts._config import STANDARD_GRAVITY_M_S2
from scripts.h01 import config, geometry, pipeline
from scripts.h01.classify import (
    EXPLORATORY,
    FLAG_CIRCULARITY,
    FLAG_CONTEXT_ONLY,
    FLAG_MERRA2_DEPENDENT_SPAN,
    REASON_BY_NOT_SURVIVED,
    REASON_NO_BY,
    REASON_NOT_EVALUABLE,
    REASON_REGIME,
    REASON_TOO_FEW_BLOCKS,
    REASON_TOO_FEW_ELIGIBLE,
    REPLICATED_DESCRIPTIVE,
    SENSITIVITY_LABELS,
    SOURCE_LABEL,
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
from scripts.h01.regime import (
    CPC_SEASONS,
    EL_NINO,
    LA_NINA,
    NEUTRAL,
    classify_episodes,
    season_year_phase,
)
from scripts.h01.temporal import (
    calendar_season_years,
    days_in_month,
    development_window,
    month_range,
    season_months,
    season_of,
)
from scripts.h01.transforms import (
    EXCLUDED_D1_ICE,
    EXCLUDED_INCOMPLETE_MONTH,
    EXCLUDED_SST_MISSING,
    EXCLUDED_WIND_MISSING,
    OISST_EXCLUSION_REASONS,
    abstain_below_coverage,
    apply_series_transform,
    fit_series_transform,
)

ERA5 = config.PATH_ERA5
MERRA2 = config.PATH_MERRA2
OISST = config.PATH_OISST
BASELINE = config.BASELINE_CROSSWALK
CENTROID, CONTAINMENT = config.CROSSWALK_VARIANTS[1:]
ADJUSTED = config.PRIMARY_SERIES_TRANSFORM
SPHERICAL = geometry.BASELINE_AREA_MODEL
WGS84 = pipeline.AREA_SENSITIVITY_MODEL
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

# Membership rule 2: surface geopotential (ERA5) or PHIS (MERRA-2) at the 1000 m guard
# and just above it, on SP cells whose footprints lie wholly inside SP.
GUARD_Z = config.ELEVATION_GUARD_M * STANDARD_GRAVITY_M_S2  # exactly 1000 m: kept
ABOVE_GUARD_Z = GUARD_Z + 1.0  # about 1000.1 m: excluded
ELEVATION_CELLS = {  # path: ((lat, lon) above the guard, (lat, lon) exactly at it)
    config.PATH_ERA5: ((-20.0, 200.0), (-25.0, 200.0)),
    config.PATH_MERRA2: ((-20.0, -157.5), (-25.0, -157.5)),
}

# Synthetic RONI episodes: a listed year is warm (cold) from its AMJ season through
# JFM of the next year, so its JJA and SON and the next year's DJF season-year are
# in the episode, and its MAM is not.
EL_NINO_YEARS = (1982, 1987, 1991, 1997, 2002, 2004, 2009, 2015, 2018, 2019, 2023)
LA_NINA_YEARS = (1988, 1999, 2000, 2007, 2010, 2011, 2017, 2021, 2022)
EPISODE_SEASONS = (*((0, s) for s in CPC_SEASONS[4:]), (1, "DJF"), (1, "JFM"))

# Test-only replicate overrides. The smallest permutation p-value is 1 / 1001, and BY
# over 128 tests at q = 0.05 rejects k such p-values once k * q / (m * c(m)) >= 1 / 1001,
# that is k >= 14; the main world plants 24 primaries that reject.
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
N_AREA_RESULTS = config.PRIMARY_FAMILY_SIZE  # the WGS84 area sensitivity of the primaries
INCOMPLETE = EXCLUDED_INCOMPLETE_MONTH


def _labels(lats: NDArray[np.float64], lons: NDArray[np.float64]) -> NDArray[np.int64]:
    """Index of the basin owning each cell centre (R3), or ``N_BASINS`` for none."""
    lat2, lon2 = np.meshgrid(lats, lons, indexing="ij")
    labels = np.full(lat2.shape, N_BASINS, dtype=np.int64)
    for k, basin in enumerate(BASINS):
        labels[centre_in_basin(basin, lat2, lon2)] = k
    return labels


def _edge_cells(lats: NDArray[np.float64], lons: NDArray[np.float64]) -> NDArray[np.bool_]:
    """Cells centred in a basin whose footprint the basin does not fully contain (rule 5).

    They belong to the centroid and baseline water sets but not to full containment.
    """
    grid = geometry.RegularGrid.from_centers(lats, lons)
    water = np.ones(grid.shape, dtype=bool)
    edge = _labels(lats, lons) < N_BASINS
    for basin in BASINS:
        contained = geometry.basin_weights(grid, basin, water, CONTAINMENT)
        edge[contained.rows, contained.cols] = False
    return edge


def surface_geopotential(path: str) -> NDArray[np.float64]:
    """Zero height but for one water cell above the elevation guard and one exactly at it."""
    lats, lons = GRIDS[path]
    z = np.zeros((lats.size, lons.size))
    for (lat, lon), value in zip(ELEVATION_CELLS[path], (ABOVE_GUARD_Z, GUARD_Z)):
        z[lat == lats, lon == lons] = value
    return z


def roni_table(skip_year: int | None = None) -> dict[tuple[int, str], float]:
    """A RONI table: warm in the El Niño years, cool in the La Niña years, neutral elsewhere, minus ``skip_year``."""
    table = {(year, season): 0.0 for year in range(1950, 2025) for season in CPC_SEASONS}
    for years, value in ((EL_NINO_YEARS, 1.0), (LA_NINA_YEARS, -1.0)):
        for year in years:
            for offset, season in EPISODE_SEASONS:
                table[(year + offset, season)] = value
    return {key: value for key, value in table.items() if key[0] != skip_year}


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
        self.source_flip = np.zeros(shape, dtype=bool)  # MERRA-2 dU = -(ERA5 dU)
        self.sst_gaps: dict[date, list[int]] = {}  # basins whose sst is missing that day
        # Edge cells (centroid but not full containment) carry extra SST noise, so the
        # three crosswalk variants give distinct series; drawn apart from ``rng``.
        self.edge_noise = np.random.default_rng(seed + 1).normal(scale=0.5, size=len(MONTHS))
        self.edge_ice = np.zeros(shape, dtype=bool)
        # 850 hPa winds of their own per path, component, basin, and month (drawn apart
        # from ``rng``); the 200 hPa winds add the planted shear to them (H01-T-SHEAR-v1).
        lower = np.random.default_rng(seed + 2)
        self.lower = {
            path: (lower.normal(2.0, 1.0, size=shape), lower.normal(-1.0, 1.0, size=shape))
            for path in pipeline.WIND_PATHS
        }

    @staticmethod
    def select(
        basin: str, season: str | None = None, years: Sequence[int] | None = None
    ) -> tuple[int, NDArray[np.bool_]]:
        """Return the basin index and the month mask of a basin/season/year selection on the toy calendar."""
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

    def plant_t1_only(self, basin: str, season: str) -> None:
        """An association in the T1 scoring season-years only; T2 stays noise."""
        k, months = self.select(basin, season, range(1997, 2011))
        n = int(months.sum())
        self.du[k, months] = self.sst[k, months] + 0.6 * self.rng.normal(size=n)
        self.dv[k, months] = -0.8 * self.sst[k, months] + 0.5 * self.rng.normal(size=n)

    def flip_source(self, basin: str, season: str) -> None:
        """MERRA-2 carries the opposite dU anomaly of ERA5 (a source disagreement)."""
        k, months = self.select(basin, season)
        self.source_flip[k, months] = True

    def freeze(
        self, basin: str, season: str | None = None, years: Sequence[int] | None = None
    ) -> None:
        """Ice on every day of the selected months (`D1`): OISST cell-months invalid."""
        k, months = self.select(basin, season, years)
        self.ice[k, months] = True

    def freeze_edges(self, basin: str, season: str, years: Sequence[int]) -> None:
        """Ice on the basin's edge cells only: centroid and baseline coverage drop."""
        k, months = self.select(basin, season, years)
        self.edge_ice[k, months] = True

    def freeze_month(self, basin: str, month: tuple[int, int]) -> None:
        self.ice[BASINS.index(basin), MONTHS.index(month)] = True

    def drop_sst(self, basin: str, day: date) -> None:
        """A missing ``sst`` day: the basin's OISST cell-months of that month are invalid."""
        self.sst_gaps.setdefault(day, []).append(BASINS.index(basin))

    def thaw(self, basin: str, season: str, years: Sequence[int]) -> None:
        k, months = self.select(basin, season, years)
        self.ice[k, months] = False

    def blank_winds(self, basin: str, paths: Sequence[str] = pipeline.WIND_PATHS) -> None:
        """Missing 200 hPa winds in every month: reanalysis cell-months invalid."""
        k, _ = self.select(basin)
        for path in paths:
            self.wind_gap[path][k] = True

    def oisst_days(self) -> Callable[[], Iterator[OisstDay]]:
        """Return a factory that yields the toy OISST days, with land where the latitude passes 80°."""
        labels = _labels(OISST_LATS, OISST_LONS)
        edge = _edge_cells(OISST_LATS, OISST_LONS)
        land = np.broadcast_to(np.abs(OISST_LATS)[:, None] > 80.0, labels.shape)
        err = np.where(land, np.nan, 0.3)

        def days() -> Iterator[OisstDay]:
            for i, (year, number) in enumerate(MONTHS):
                sst = 20.0 + 2.0 * np.sin(2.0 * np.pi * (number - 1) / 12.0) + self.sst[labels, i]
                sst += np.where(edge, self.edge_noise[i], 0.0)
                sst[land] = np.nan
                iced = self.ice[labels, i] | (edge & self.edge_ice[labels, i])
                ice = np.where(iced, 0.5, np.nan)
                for day in range(1, days_in_month((year, number)) + 1):
                    today = date(year, number, day)
                    gap = np.isin(labels, self.sst_gaps.get(today, []))
                    daily = np.where(gap, np.nan, sst)
                    yield OisstDay(today, OISST_LATS, OISST_LONS, daily, err, ice)

        return days

    def winds(self, path: str) -> list[WindMonth]:
        """Return the toy wind months of ``path``, with the MERRA-2 source flipped if asked."""
        lats, lons = GRIDS[path]
        labels = _labels(lats, lons)
        months = []
        du = np.where(self.source_flip, -self.du, self.du) if path == MERRA2 else self.du
        u_lower, v_lower = self.lower[path]
        # Each path has its own seasonal cycle, so a transform fitted on the other
        # path's series (manifest section 2: the paths are never combined) shows.
        u_cycle, v_cycle = ((3.0, 0.0), (5.0, 2.0))[path == MERRA2]
        for i, (year, number) in enumerate(MONTHS):
            phase = 2.0 * np.pi * (number - 1) / 12.0
            u850, v850 = u_lower[labels, i], v_lower[labels, i]
            u200 = u850 + (10.0 + u_cycle * np.cos(phase) + du[labels, i])
            u200[self.wind_gap[path][labels, i]] = np.nan
            v200 = v850 + (1.0 + v_cycle * np.sin(phase) + self.dv[labels, i])
            months.append(WindMonth((year, number), lats, lons, u200, u850, v200, v850))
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
            "era5_invariants": (ERA5_LATS, ERA5_LONS, land_sea, surface_geopotential(ERA5)),
            "era5_winds": self.winds(ERA5),
            "merra2_constants": (MERRA2_LATS, MERRA2_LONS, frocean, surface_geopotential(MERRA2)),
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
    for basin in ("SP", "MED"):
        world.freeze(basin)
    for basin, seasons in (("NI", ("DJF", "MAM", "SON")), ("SA", ("MAM", "SON"))):
        for season in seasons:
            world.freeze(basin, season)
    # NI JJA T1: three iced edge years leave centroid and baseline 11 eligible
    # season-years but full containment all 14 (variant-specific support).
    world.freeze_edges("NI", "JJA", years=(1998, 2000, 2002))
    world.blank_winds("SI")  # wind coverage failure
    # Drawn last, so every series above keeps its values.
    world.plant("SA", "DJF")
    world.flip_source("SA", "DJF")  # MERRA-2 disagrees on U only: U exploratory, V replicated
    world.plant_t1_only("SA", "JJA")  # BY survives in T1 only: exploratory
    world.freeze_month("NA", (1993, 7))  # one abstained month in an inner tune season-year
    world.drop_sst("NA", date(1985, 3, 10))  # iced and missing on one day: both reasons
    world.drop_sst("WNP", date(2000, 10, 5))  # WNP SON 2000 abstained: a gap inside T1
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
    """Run the pipeline on the default world with the fast resampling replicates."""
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
    area_model: str = SPHERICAL,
) -> pipeline.AssociationResult:
    [result] = [
        r
        for r in run.results
        if (r.basin_id, r.season, r.fold_id, r.path, r.crosswalk_variant)
        == (basin, season, fold, path, variant)
        and (r.variable, r.series_transform, r.measure) == (variable, kind, measure)
        and r.area_model == area_model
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


def test_a_source_disagreement_makes_a_planted_result_exploratory(
    main: pipeline.PipelineResult,
) -> None:
    # SA DJF: MERRA-2 carries the opposite dU anomaly of ERA5 and the same dV (P5, P7).
    classes = _classes(main)
    failures = ("sign does not match", "intervals do not overlap", "difference exceeds 0.15")
    u_class = classes[("SA", "DJF", U_COMPONENT)]
    assert u_class.result_class == EXPLORATORY
    assert u_class.reasons == tuple(
        f"{fold}: {SOURCE_LABEL} {failure}" for fold in pipeline.FOLD_IDS for failure in failures
    )
    assert classes[("SA", "DJF", V_COMPONENT)].result_class == REPLICATED_DESCRIPTIVE
    for fold in pipeline.FOLD_IDS:
        primary = _result(main, "SA", "DJF", fold)
        source = _result(main, "SA", "DJF", fold, path=MERRA2)
        assert primary.by_rejected and primary.estimate > 0.6 > -0.6 > source.estimate
        assert source.upper < primary.lower  # the source interval is the one P7 compares


def test_by_survival_in_one_fold_only_is_exploratory(main: pipeline.PipelineResult) -> None:
    # SA JJA: an association in the T1 scoring years only; BY is decided per fold (P7).
    for component in config.COMPONENTS:
        t1 = _result(main, "SA", "JJA", "T1", variable=component)
        t2 = _result(main, "SA", "JJA", "T2", variable=component)
        assert t1.supported and t2.supported
        assert t1.by_rejected and not t2.by_rejected
        classified = _classes(main)[("SA", "JJA", component)]
        assert classified.result_class == EXPLORATORY
        assert f"T2: {REASON_BY_NOT_SURVIVED}" in classified.reasons
        assert f"T1: {REASON_BY_NOT_SURVIVED}" not in classified.reasons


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
    months = _support_months(main)
    for year in range(2012, 2017):
        july = months[(OISST, "ENP", BASELINE, SPHERICAL, (year, 7))]
        assert july.coverage < config.COVERAGE_THRESHOLD and not july.supported
    assert months[(OISST, "ENP", BASELINE, SPHERICAL, (2017, 7))].supported
    failed = [(b, "DJF") for b in ("NI", "SP", "MED", "SI")]
    failed += [("NA", "MAM"), ("WNP", "MAM"), ("SA", "MAM")]
    for basin, season in failed:
        for component in config.COMPONENTS:
            classified = classes[(basin, season, component)]
            assert classified.result_class == UNSUPPORTED
            assert f"T1: {REASON_TOO_FEW_ELIGIBLE}" in classified.reasons
            assert f"T2: {REASON_TOO_FEW_ELIGIBLE}" in classified.reasons
    assert not any(
        m.supported for m in main.support_months if m.basin_id == "SP" and m.path == OISST
    )
    assert not any(
        m.supported for m in main.support_months if m.basin_id == "SI" and m.path != OISST
    )


def test_eligibility_follows_each_crosswalk_variants_own_support(
    main: pipeline.PipelineResult,
) -> None:
    # NI JJA T1: iced edge cells abstain the centroid and baseline months of three
    # season-years; full containment holds no edge cell, so its months stay supported.
    months = _support_months(main)
    for year, number in itertools.product((1998, 2000, 2002), (6, 7, 8)):
        assert not months[(OISST, "NI", BASELINE, SPHERICAL, (year, number))].supported
        assert not months[(OISST, "NI", CENTROID, SPHERICAL, (year, number))].supported
        assert months[(OISST, "NI", CONTAINMENT, SPHERICAL, (year, number))].coverage == 1.0
    for path, (variant, blocks) in itertools.product(
        pipeline.WIND_PATHS, ((BASELINE, 11), (CENTROID, 11), (CONTAINMENT, 14))
    ):
        result = _result(main, "NI", "JJA", "T1", path=path, variant=variant)
        assert result.effective_blocks == blocks
        assert result.supported == (blocks == 14)
    reasons = _classes(main)[("NI", "JJA", U_COMPONENT)].reasons
    assert reasons == (f"T1: {REASON_TOO_FEW_ELIGIBLE}",)


def test_exactly_128_primary_p_values_enter_benjamini_yekutieli(
    main: pipeline.PipelineResult,
) -> None:
    primaries = main.primary_results
    assert len(primaries) == config.PRIMARY_FAMILY_SIZE == 128
    keys = {(r.basin_id, r.season, r.fold_id, r.variable) for r in primaries}
    assert len(keys) == 128
    for r in primaries:
        assert (r.path, r.series_transform, r.measure, r.crosswalk_variant, r.area_model) == (
            ERA5,
            ADJUSTED,
            pipeline.PEARSON,
            BASELINE,
            SPHERICAL,
        )
        assert r.variable in config.COMPONENTS
        assert r.family_id == pipeline.PRIMARY_FAMILY_ID
    expected = benjamini_yekutieli([r.pvalue for r in primaries])
    assert [r.by_rejected for r in primaries] == expected.tolist()
    # 12 stable planted (NA, WNP) + 4 regime-only (WNP JJA) + 2 ENP JJA T1 + 4 SA DJF
    # + 2 SA JJA T1 primaries reject; noise does not.
    assert sum(r.by_rejected for r in primaries) == 24
    missing = [r for r in primaries if math.isnan(r.pvalue)]
    assert missing and not any(r.by_rejected for r in missing)
    others = [r for r in main.results if r.family_id != pipeline.PRIMARY_FAMILY_ID]
    assert len(others) == N_RESULTS + N_AREA_RESULTS - 128
    assert all(r.family_id == pipeline.SENSITIVITY_FAMILY_ID for r in others)
    assert all(r.by_rejected is None and r.result_class is None for r in others)


def _computed(pvalue: float) -> Any:
    association = pipeline.Association(0.5, 0.1, 0.9, pvalue, None, None, True, ())
    return pipeline._Computed((), np.empty((0, 3)), np.empty((0, 3)), association)


def test_benjamini_yekutieli_keeps_the_family_at_128_tests_with_missing_p_values() -> None:
    # P5-d: a missing p-value counts as p = 1, so m stays 128 (never the finite count).
    primary = [
        pipeline._primary_key(basin, season, fold, ERA5, BASELINE, component)
        for basin, season, fold, component in itertools.product(
            BASINS, pipeline.SEASON_IDS, pipeline.FOLD_IDS, config.COMPONENTS
        )
    ]
    assert len(primary) == 128 and all(pipeline._is_primary(key) for key in primary)
    others = [(*key[:3], MERRA2, *key[4:]) for key in primary[:40]]
    assert not any(pipeline._is_primary(key) for key in others)
    for smallest, n_rejected in ((0.004, 0), (0.0001, 20)):
        computed = {
            key: _computed(smallest if k < 20 else math.nan) for k, key in enumerate(primary)
        }
        computed.update({key: _computed(1e-6) for key in others})  # never in the family
        decisions = pipeline._multiplicity(computed)
        assert list(decisions) == primary
        assert [decisions[key] for key in primary] == [k < n_rejected for k in range(128)]
    # Shrinking the family to its 20 finite p-values would reject all of them.
    assert benjamini_yekutieli([0.004] * 20).all()


def _harmonic(m: int) -> float:
    return sum(1.0 / i for i in range(1, m + 1))


def test_benjamini_yekutieli_is_one_family_of_128_tests_at_q_005() -> None:
    # P5-d: BY runs once over all 128 primaries at q = 0.05. Each case below is decided
    # differently by one family of 128 than by any split into families of 64 or fewer
    # (by fold, component, season, or basin) or by a looser q, so neither change passes.
    primary = [
        pipeline._primary_key(basin, season, fold, ERA5, BASELINE, component)
        for basin, season, fold, component in itertools.product(
            BASINS, pipeline.SEASON_IDS, pipeline.FOLD_IDS, config.COMPONENTS
        )
    ]
    q = config.FDR_Q
    assert q == 0.05

    def decide(pvalues: Sequence[float]) -> list[bool]:
        decisions = pipeline._multiplicity(dict(zip(primary, map(_computed, pvalues))))
        return [decisions[key] for key in primary]

    # One finite p = 1e-4 and 127 missing: k = 1 needs p <= q / (128 c(128)) = 7.2e-5. A
    # family of 64 (1.6e-4) or q >= 0.07 (1.0e-4) would reject it.
    assert q / (128 * _harmonic(128)) < 1e-4 < q / (64 * _harmonic(64))
    assert 0.07 / (128 * _harmonic(128)) > 1e-4
    assert decide([1e-4] + [math.nan] * 127) == [False] * 128
    # Fourteen T1 U200-U850 p-values of 0.0012, the rest 1: k = 14 needs p <= 14 q / (128
    # c(128)) = 1.0e-3, so none is rejected; one fold or one component alone (64 tests,
    # 2.3e-3) would reject all fourteen. At 0.0010 all fourteen are rejected.
    chosen = [k for k, key in enumerate(primary) if (key[2], key[5]) == ("T1", U_COMPONENT)][:14]
    assert 14 * q / (128 * _harmonic(128)) < 0.0012 < 14 * q / (64 * _harmonic(64))
    for value, rejected in ((0.0012, False), (0.0010, True)):
        decisions = decide([value if k in chosen else 1.0 for k in range(128)])
        assert decisions == [rejected and k in chosen for k in range(128)]


def test_every_result_carries_complete_identifiers(main: pipeline.PipelineResult) -> None:
    assert len(main.results) == N_RESULTS + N_AREA_RESULTS == 7040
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
                r.area_model,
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
        assert r.area_model in (SPHERICAL, WGS84)
        assert r.effective_blocks == len(r.eligible_season_years)
        assert 0 <= r.lag1_pairs <= max(r.effective_blocks - 1, 0)
        assert r.valid_area_spread_max_m2 >= 0.0 and 0.0 <= r.coverage_spread_max <= 1.0
        assert r.interval_level == config.INTERVAL_LEVEL
        assert FLAG_CONTEXT_ONLY in r.flags
        assert r.supported == (not r.unsupported_reasons)
        if r.supported:
            assert r.bootstrap_replicates == FAST["bootstrap_replicates"]
            assert r.permutation_replicates == FAST["permutation_replicates"]
            assert r.n_degenerate_bootstrap == 0 and r.n_degenerate_permutation == 0
            assert -1.0 <= r.lower <= r.upper <= 1.0 and 0.0 < r.pvalue <= 1.0
    assert len(keys) == N_RESULTS + N_AREA_RESULTS
    resampled = Counter((r.area_model, r.bootstrap_replicates is not None) for r in main.results)
    # 18 basin x season x fold strata reach the floors on every path and variant (six NA,
    # six WNP, four SA, ENP JJA T1, NI JJA T2); NI JJA T1 only under full containment.
    assert resampled == {
        (SPHERICAL, True): 18 * 108 + 36,
        (SPHERICAL, False): N_RESULTS - 18 * 108 - 36,
        (WGS84, True): 18 * 2,
        (WGS84, False): N_AREA_RESULTS - 18 * 2,
    }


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


def _same(a: float, b: float) -> bool:
    return (math.isnan(a) and math.isnan(b)) or a == b


def test_classification_compares_each_fold_with_its_own_sensitivity_results(
    main: pipeline.PipelineResult,
) -> None:
    # P7 compares, in each fold, the primary with the same stratum on MERRA-2 and on
    # each crosswalk variant (season-adjusted Pearson); the main world makes them differ.
    estimates = {
        (r.basin_id, r.season, r.fold_id, r.path, r.crosswalk_variant, r.variable): r.estimate
        for r in main.results
        if (r.series_transform, r.measure, r.area_model) == (ADJUSTED, pipeline.PEARSON, SPHERICAL)
    }
    sources = dict(
        zip(SENSITIVITY_LABELS, ((MERRA2, BASELINE), (ERA5, CENTROID), (ERA5, CONTAINMENT)))
    )
    for classified in main.classifications:
        comparisons = classified.sensitivity_comparisons
        order = [(c.fold_id, c.sensitivity) for c in comparisons]
        assert order == list(itertools.product(pipeline.FOLD_IDS, SENSITIVITY_LABELS))
        for comparison in comparisons:
            stratum = (classified.basin_id, classified.season, comparison.fold_id)
            reference = estimates[(*stratum, ERA5, BASELINE, classified.component)]
            sensitivity = estimates[
                (*stratum, *sources[comparison.sensitivity], classified.component)
            ]
            assert _same(comparison.r_reference, reference)
            assert _same(comparison.r_sensitivity, sensitivity)
    supported = [c for c in main.classifications if c.result_class != UNSUPPORTED]
    for classified in supported:  # distinct values, so a crossed wire cannot pass
        values = {c.r_sensitivity for c in classified.sensitivity_comparisons}
        values |= {c.r_reference for c in classified.sensitivity_comparisons}
        assert len(values) == 8


def test_regime_checks_cover_exactly_the_supported_primary_folds(
    main: pipeline.PipelineResult,
) -> None:
    supported = {
        (r.basin_id, r.season, r.variable, r.fold_id) for r in main.primary_results if r.supported
    }
    checked = {(r.basin_id, r.season, r.component, r.fold_id) for r in main.regimes}
    assert checked == supported
    phases = classify_episodes(roni_table())
    for record in main.regimes:
        primary = _result(
            main, record.basin_id, record.season, record.fold_id, variable=record.component
        )
        assert record.season_years == primary.eligible_season_years
        assert record.outcome.full_r == primary.estimate
        # R2(b): H01 season-year y takes the CPC column of its season in row y.
        expected = tuple(season_year_phase(phases, record.season, y) for y in record.season_years)
        assert record.block_phases == expected
    # DJF season-year y is CPC row y DJF (December y - 1 to February y): the 1997 El Nino
    # labels DJF 1998, and the neutral 1997 MAM stays neutral.
    na_djf = next(
        r for r in main.regimes if (r.basin_id, r.season, r.fold_id) == ("NA", "DJF", "T1")
    )
    assert dict(zip(na_djf.season_years, na_djf.block_phases))[1998] == EL_NINO
    assert season_year_phase(phases, "DJF", 1997) == NEUTRAL
    assert season_year_phase(phases, "MAM", 1997) == NEUTRAL
    assert season_year_phase(phases, "JJA", 1997) == EL_NINO


def _support_months(run: pipeline.PipelineResult) -> dict[tuple[Any, ...], Any]:
    return {
        (m.path, m.basin_id, m.crosswalk_variant, m.area_model, m.month): m
        for m in run.support_months
    }


def test_support_record_lists_water_sets_and_dropped_components(
    main: pipeline.PipelineResult,
) -> None:
    n_sets = N_BASINS * len(pipeline.WEIGHT_SETS)
    assert [s.path for s in main.support] == [OISST] * n_sets + [ERA5] * n_sets + [MERRA2] * n_sets
    by_key = {(s.path, s.basin_id, s.crosswalk_variant, s.area_model): s for s in main.support}
    assert len(by_key) == 3 * n_sets
    for variant, area_model in pipeline.WEIGHT_SETS:
        [sliver] = by_key[(ERA5, "NA", variant, area_model)].dropped_components
        assert (sliver.centroid_lat, sliver.centroid_lon, sliver.n_cells) == (40.0, -5.0, 1)
        assert sliver.area_km2 < config.INLAND_COMPONENT_MIN_AREA_KM2
        assert by_key[(OISST, "NA", variant, area_model)].dropped_components == ()
    for support in main.support:
        assert support.n_cells > 0 and support.water_area_m2 > 0.0
    baseline = by_key[(ERA5, "NA", BASELINE, SPHERICAL)]
    assert baseline.water_area_m2 >= by_key[(ERA5, "NA", CONTAINMENT, SPHERICAL)].water_area_m2
    assert len(main.support_months) == 3 * n_sets * len(MONTHS)
    for month in main.support_months:
        assert 0.0 <= month.coverage <= 1.0
        assert month.supported == (month.coverage >= config.COVERAGE_THRESHOLD)
    oisst = [m for m in main.support_months if m.path == OISST]
    assert all(dict(m.diagnostics).keys() == {pipeline.ERR_DIAGNOSTIC} for m in oisst)
    assert all(dict(m.means).keys() == {pipeline.SST_VARIABLE} for m in oisst)
    # NA-centred cells are iced in MAM and July 1993; the baseline also overlaps ENP cells.
    na = [m for m in oisst if (m.basin_id, m.crosswalk_variant) == ("NA", CENTROID)]
    assert [m.month for m in na if m.area_model == SPHERICAL] == MONTHS
    for m in na:
        err = dict(m.diagnostics)[pipeline.ERR_DIAGNOSTIC]
        if season_of(m.month)[0] == "MAM" or m.month == (1993, 7):
            assert m.coverage == 0.0 and math.isnan(err) and math.isnan(dict(m.means)["sst"])
        else:
            assert m.coverage == 1.0 and err == pytest.approx(0.3)
    winds = [m for m in main.support_months if m.path != OISST]
    assert all(dict(m.means).keys() == set(pipeline.WIND_VARIABLES) for m in winds)
    assert all(m.diagnostics == () for m in winds)


@pytest.mark.parametrize("path", [ERA5, MERRA2])
def test_the_elevation_guard_removes_high_reanalysis_water_from_the_run(
    main: pipeline.PipelineResult, path: str
) -> None:
    # Membership rule 2: a cell above 1000 m (surface geopotential or PHIS / g0) leaves
    # the static water set of both reanalysis paths; a cell exactly at 1000 m stays.
    lats, lons = GRIDS[path]
    grid = geometry.RegularGrid.from_centers(lats, lons)
    (above, at_guard) = (
        (int(np.flatnonzero(lats == lat)[0]), int(np.flatnonzero(lons == lon)[0]))
        for lat, lon in ELEVATION_CELLS[path]
    )
    unguarded = np.zeros(grid.shape, dtype=bool)
    unguarded[np.abs(lats) <= 80.0] = True  # SP has no other land or high ground
    support = {(s.path, s.basin_id, s.crosswalk_variant, s.area_model): s for s in main.support}
    for variant, area_model in pipeline.WEIGHT_SETS:
        reference = geometry.basin_weights(grid, "SP", unguarded, variant, area_model)
        cells = list(zip(reference.rows.tolist(), reference.cols.tolist()))
        assert above in cells and at_guard in cells
        weight = reference.weights_m2[cells.index(above)]
        guarded = support[(path, "SP", variant, area_model)]
        assert guarded.n_cells == reference.weights_m2.size - 1  # the at-guard cell is kept
        assert guarded.water_area_m2 == pytest.approx(
            reference.weights_m2.sum() - weight, rel=1e-12
        )


def test_support_months_record_valid_area_count_and_excluded_support_reasons(
    main: pipeline.PipelineResult,
) -> None:
    # The ledger coverage diagnostic: valid area and count, weighted coverage, reasons.
    static = {(s.path, s.basin_id, s.crosswalk_variant, s.area_model): s for s in main.support}
    for m in main.support_months:
        water = static[(m.path, m.basin_id, m.crosswalk_variant, m.area_model)]
        assert (m.water_area_m2, m.n_static_cells) == (water.water_area_m2, water.n_cells)
        assert m.valid_area_m2 / m.water_area_m2 == pytest.approx(m.coverage, rel=1e-12)
        assert 0 <= m.n_valid_cells <= m.n_static_cells
        assert (m.n_valid_cells == m.n_static_cells) == (m.coverage == 1.0)
        reasons = OISST_EXCLUSION_REASONS if m.path == OISST else (EXCLUDED_WIND_MISSING,)
        assert tuple(e.reason for e in m.excluded) == reasons
        invalid_area = m.water_area_m2 - m.valid_area_m2
        largest = max(e.area_m2 for e in m.excluded)
        assert largest <= invalid_area * (1 + 1e-12) + 1e-3
        assert invalid_area <= sum(e.area_m2 for e in m.excluded) * (1 + 1e-12) + 1e-3
        assert max(e.n_cells for e in m.excluded) <= m.n_static_cells - m.n_valid_cells
    months = _support_months(main)

    def excluded(path: str, basin: str, variant: str, month: tuple[int, int]) -> Any:
        row = months[(path, basin, variant, SPHERICAL, month)]
        return row, {e.reason: e.n_cells for e in row.excluded}

    row, cells = excluded(OISST, "NA", CENTROID, (1986, 4))  # D1 ice alone
    assert cells == {EXCLUDED_D1_ICE: row.n_static_cells, EXCLUDED_SST_MISSING: 0, INCOMPLETE: 0}
    row, cells = excluded(OISST, "NA", CENTROID, (1985, 3))  # ice and a missing sst day
    assert cells == {
        EXCLUDED_D1_ICE: row.n_static_cells,
        EXCLUDED_SST_MISSING: row.n_static_cells,
        INCOMPLETE: 0,
    }
    row, cells = excluded(OISST, "WNP", CENTROID, (2000, 10))  # a missing sst day alone
    assert row.coverage == 0.0 and row.valid_area_m2 == 0.0 and row.n_valid_cells == 0
    assert cells == {EXCLUDED_D1_ICE: 0, EXCLUDED_SST_MISSING: row.n_static_cells, INCOMPLETE: 0}
    row, cells = excluded(OISST, "NI", CENTROID, (1998, 7))  # edge cells only
    assert 0 < cells[EXCLUDED_D1_ICE] == row.n_static_cells - row.n_valid_cells
    assert row.supported is False and row.coverage > 0.8
    row, cells = excluded(ERA5, "SI", CENTROID, (2000, 1))  # SI-centred winds are missing
    assert cells == {EXCLUDED_WIND_MISSING: row.n_static_cells} and row.coverage == 0.0
    [excluded_wind] = row.excluded
    assert excluded_wind.area_m2 == row.water_area_m2
    row, cells = excluded(ERA5, "NA", CENTROID, (2000, 1))
    assert cells == {EXCLUDED_WIND_MISSING: 0} and row.valid_area_m2 == row.water_area_m2


def test_cross_path_valid_area_spread_is_reported_with_every_stratum(
    main: pipeline.PipelineResult,
) -> None:
    # C3: each path's valid area per basin x month, the spread between paths, and the
    # largest spread over each stratum's calendar months on every result.
    months = _support_months(main)
    assert len(main.support_spread) == N_BASINS * len(pipeline.WEIGHT_SETS) * len(MONTHS)
    spreads = {}
    for spread in main.support_spread:
        areas, coverage = dict(spread.valid_area_m2), dict(spread.coverage)
        assert tuple(areas) == tuple(coverage) == pipeline.PATHS
        for path in pipeline.PATHS:
            row = months[
                (path, spread.basin_id, spread.crosswalk_variant, spread.area_model, spread.month)
            ]
            assert (areas[path], coverage[path]) == (row.valid_area_m2, row.coverage)
        assert spread.valid_area_spread_m2 == max(areas.values()) - min(areas.values())
        assert spread.coverage_spread == max(coverage.values()) - min(coverage.values())
        spreads[(spread.basin_id, spread.crosswalk_variant, spread.area_model, spread.month)] = (
            spread
        )
    si = spreads[("SI", CENTROID, SPHERICAL, (2000, 1))]  # no valid SI-centred winds
    assert si.coverage_spread == 1.0
    assert si.valid_area_spread_m2 == dict(si.valid_area_m2)[OISST] > 0.0
    na = spreads[("NA", CENTROID, SPHERICAL, (2000, 1))]  # three grids, three water areas
    assert na.coverage_spread == 0.0 < na.valid_area_spread_m2
    for r in main.results:
        stratum_months = [
            month
            for year in calendar_season_years(r.fold_id, r.season)
            for month in season_months(r.season, year)
        ]
        local = [
            spreads[(r.basin_id, r.crosswalk_variant, r.area_model, m)] for m in stratum_months
        ]
        assert r.valid_area_spread_max_m2 == max(s.valid_area_spread_m2 for s in local)
        assert r.coverage_spread_max == max(s.coverage_spread for s in local)


def test_the_wgs84_area_sensitivity_reestimates_the_primary_family(
    main: pipeline.PipelineResult,
) -> None:
    # Conventions B: the same water sets under ellipsoidal weights, as an unadjusted
    # sensitivity of the 128 primaries that never enters BY or a class.
    primaries = {(r.basin_id, r.season, r.fold_id, r.variable): r for r in main.primary_results}
    area = [r for r in main.results if r.area_model == WGS84]
    assert len(area) == N_AREA_RESULTS == len(primaries)
    months = _support_months(main)
    changed = 0
    for r in area:
        primary = primaries[(r.basin_id, r.season, r.fold_id, r.variable)]
        assert (r.path, r.crosswalk_variant, r.series_transform, r.measure) == (
            ERA5,
            BASELINE,
            ADJUSTED,
            pipeline.PEARSON,
        )
        assert r.family_id == pipeline.SENSITIVITY_FAMILY_ID
        assert r.by_rejected is None and r.result_class is None
        # Its own month support: the ellipsoidal OISST and ERA5 basin-month records.
        stratum = (r.basin_id, r.season, r.fold_id, r.path, r.crosswalk_variant)
        assert r.eligible_season_years == _eligible(months, stratum, WGS84)
        if r.supported and primary.supported:
            assert r.estimate == pytest.approx(primary.estimate, abs=0.01)
            changed += r.estimate != primary.estimate
    assert changed > 0
    support = {(s.path, s.basin_id, s.crosswalk_variant, s.area_model): s for s in main.support}
    for path, basin in itertools.product(pipeline.PATHS, BASINS):
        sphere = support[(path, basin, BASELINE, SPHERICAL)]
        ellipsoid = support[(path, basin, BASELINE, WGS84)]
        assert ellipsoid.n_cells == sphere.n_cells
        assert ellipsoid.dropped_components == sphere.dropped_components
        assert ellipsoid.water_area_m2 == pytest.approx(sphere.water_area_m2, rel=1e-2)
        assert ellipsoid.water_area_m2 != sphere.water_area_m2


def _eligible(
    months: dict[tuple[Any, ...], Any], stratum: Sequence[str], area_model: str
) -> tuple[int, ...]:
    """Eligible season-years of ``(basin, season, fold, path, variant)`` (`P2-c`, R4 rule 3).

    Taken from one area model's basin-month records alone.
    """
    basin, season, fold, path, variant = stratum
    return tuple(
        year
        for year in calendar_season_years(fold, season)
        if all(
            months[(source, basin, variant, area_model, m)].supported
            for source in (OISST, path)
            for m in season_months(season, year)
        )
    )


def test_the_area_sensitivity_takes_eligibility_from_its_own_month_support(
    main: pipeline.PipelineResult,
) -> None:
    # Conventions B: the WGS84 sensitivity has its own month support. An NA basin-month
    # whose valid fraction is at least 0.90 under spherical weights but below it under
    # ellipsoidal ones is abstained in the sensitivity only, and its season-year with it.
    month, season, fold = (2005, 1), "DJF", "T1"
    target = (ERA5, "NA", BASELINE, WGS84, month)
    rows = []
    for row in main.support_months:
        if (row.path, row.basin_id, row.crosswalk_variant, row.area_model, row.month) == target:
            coverage = float(np.nextafter(config.COVERAGE_THRESHOLD, 0.0))
            row = dataclasses.replace(
                row, coverage=coverage, supported=False, valid_area_m2=coverage * row.water_area_m2
            )
        rows.append(row)
    sphere = _support_months(main)[(ERA5, "NA", BASELINE, SPHERICAL, month)]
    assert sphere.supported and sphere.coverage >= config.COVERAGE_THRESHOLD
    _, computed = pipeline._area_sensitivity(rows, 10, 10)
    edited = {(m.path, m.basin_id, m.crosswalk_variant, m.area_model, m.month): m for m in rows}
    for key, item in computed.items():
        assert item.years == _eligible(edited, key[:5], WGS84), key
    primary = _result(main, "NA", season, fold)
    for component in config.COMPONENTS:
        item = computed[("NA", season, fold, ERA5, BASELINE, component, ADJUSTED, pipeline.PEARSON)]
        assert 2005 in primary.eligible_season_years and 2005 not in item.years
        assert item.association.supported and math.isfinite(item.association.estimate)


def test_transforms_are_fold_specific_and_fitted_on_development_only(
    main: pipeline.PipelineResult,
) -> None:
    n_series = 24 + 2 * 24 * len(pipeline.WIND_VARIABLES)
    spherical = [t for t in main.transforms if t.area_model == SPHERICAL]
    assert len(spherical) == n_series * 2 * 3
    area = [t for t in main.transforms if t.area_model == WGS84]
    assert len(area) == (N_BASINS + 2 * N_BASINS) * 2 == len(main.transforms) - len(spherical)
    assert {(t.path, t.crosswalk_variant, t.kind) for t in area} == {
        (OISST, BASELINE, ADJUSTED),
        (ERA5, BASELINE, ADJUSTED),
    }
    fitted = {
        (t.path, t.basin_id, t.crosswalk_variant, t.variable, t.fold_id, t.kind): t.transform
        for t in spherical
    }
    for fold in pipeline.FOLD_IDS:
        for kind in config.SERIES_TRANSFORMS:
            transform = fitted[(OISST, "NA", BASELINE, "sst", fold, kind)]
            assert transform is not None
            assert transform.kind == kind and transform.dev_window == development_window(fold)
        # A basin iced in every month has no development value to detrend.
        assert fitted[(OISST, "SP", BASELINE, "sst", fold, "detrended")] is None
        frozen = fitted[(OISST, "SP", BASELINE, "sst", fold, ADJUSTED)]
        assert frozen is not None and frozen.climatology is not None
        assert all(math.isnan(v) for v in frozen.climatology)
    t1 = fitted[(ERA5, "NA", BASELINE, U_COMPONENT, "T1", ADJUSTED)]
    t2 = fitted[(ERA5, "NA", BASELINE, U_COMPONENT, "T2", ADJUSTED)]
    assert t1 is not None and t2 is not None and t1.climatology != t2.climatology


def test_every_transform_is_refitted_from_its_own_series(main: pipeline.PipelineResult) -> None:
    """Spec G step 3: one fit per path x basin x variant x variable x fold, on its own series.

    Every fitted object is refitted from the emitted basin-month records of its
    own series, on that fold's supported development months only, and its
    values re-applied. A fit on another path's series (manifest section 2: the
    paths are never combined) or another crosswalk variant's fails here.
    """
    series: dict[tuple[str, ...], dict[tuple[int, int], float]] = {}
    for row in main.support_months:
        for variable, mean in row.means:
            key = (row.path, row.basin_id, row.crosswalk_variant, row.area_model, variable)
            series.setdefault(key, {})[row.month] = abstain_below_coverage(mean, row.coverage)
    unfittable = 0
    for t in main.transforms:
        own = series[(t.path, t.basin_id, t.crosswalk_variant, t.area_model, t.variable)]
        window = development_window(t.fold_id)
        development = {m: own[m] for m in month_range(*window)}
        if t.transform is None:
            unfittable += 1
            assert t.kind == "detrended" and np.isfinite(list(development.values())).sum() < 2
            assert all(math.isnan(v) for v in t.values)
            continue
        refit = fit_series_transform(development, window, t.kind)
        assert repr(t.transform) == repr(refit), t
        applied = apply_series_transform(refit, own)
        np.testing.assert_array_equal(t.values, [applied[m] for m in MONTHS])
    assert 0 < unfittable < len(main.transforms)
    # The world makes every mix-up visible: the paths have their own seasonal cycles,
    # and OISST edge noise sets the crosswalk variants apart.
    fitted = {
        (t.path, t.basin_id, t.crosswalk_variant, t.variable, t.fold_id, t.kind): t.transform
        for t in main.transforms
        if t.area_model == SPHERICAL
    }
    for fold, variable in itertools.product(pipeline.FOLD_IDS, config.COMPONENTS):
        era5, merra2 = (fitted[(p, "NA", BASELINE, variable, fold, ADJUSTED)] for p in GRIDS)
        assert era5 is not None and merra2 is not None
        assert era5.climatology != merra2.climatology
        variants = [
            fitted[(OISST, "NA", v, "sst", fold, ADJUSTED)] for v in config.CROSSWALK_VARIANTS
        ]
        assert len({repr(v) for v in variants}) == len(variants)


def _rederive(
    run: pipeline.PipelineResult, key: tuple[str, ...]
) -> tuple[tuple[int, ...], NDArray[np.float64], NDArray[np.float64]]:
    """Eligible season-years and blocks of one result, from the emitted records alone."""
    basin, season, fold, path, variant, variable, kind, _, area_model = key
    rows = {
        (m.path, m.month): m
        for m in run.support_months
        if (m.basin_id, m.crosswalk_variant, m.area_model) == (basin, variant, area_model)
    }
    series = {}
    for source, name in ((OISST, pipeline.SST_VARIABLE), (path, variable)):
        [record] = [
            t
            for t in run.transforms
            if (t.path, t.basin_id, t.crosswalk_variant, t.area_model, t.variable)
            == (source, basin, variant, area_model, name)
            and (t.fold_id, t.kind) == (fold, kind)
        ]
        window = development_window(fold)
        assert record.transform is not None
        assert record.transform.dev_window == window
        abstained = {
            m: abstain_below_coverage(
                dict(rows[(source, m)].means)[name], rows[(source, m)].coverage
            )
            for m in MONTHS
        }
        # Refit on this series' own development months (spec G step 3), so the
        # check does not take the pipeline's fitted object on trust.
        refit = fit_series_transform({m: abstained[m] for m in month_range(*window)}, window, kind)
        assert repr(record.transform) == repr(refit)
        series[source] = apply_series_transform(record.transform, abstained)
        np.testing.assert_array_equal(record.values, [series[source][m] for m in MONTHS])
    years = tuple(
        year
        for year in calendar_season_years(fold, season)
        if all(
            rows[(OISST, m)].supported and rows[(path, m)].supported
            for m in season_months(season, year)
        )
    )
    x, y = (
        np.array([[series[s][m] for m in season_months(season, year)] for year in years])
        for s in (OISST, path)
    )
    return years, x, y


REDERIVED = [
    ("NA", "DJF", "T1", ERA5, BASELINE, U_COMPONENT, ADJUSTED, "pearson", SPHERICAL),
    ("NA", "DJF", "T2", ERA5, BASELINE, V_COMPONENT, ADJUSTED, "pearson", SPHERICAL),
    ("WNP", "JJA", "T2", ERA5, BASELINE, U_COMPONENT, ADJUSTED, "pearson", SPHERICAL),
    ("WNP", "JJA", "T2", ERA5, BASELINE, U_COMPONENT, ADJUSTED, "spearman", SPHERICAL),
    ("WNP", "SON", "T1", ERA5, BASELINE, V_COMPONENT, ADJUSTED, "pearson", SPHERICAL),
    ("NA", "SON", "T2", ERA5, BASELINE, U_COMPONENT, ADJUSTED, "pearson", SPHERICAL),
    ("SA", "DJF", "T1", MERRA2, CENTROID, "shear-magnitude", "detrended", "spearman", SPHERICAL),
    ("NA", "JJA", "T2", ERA5, CONTAINMENT, V_COMPONENT, "raw", "pearson", SPHERICAL),
    ("NI", "JJA", "T1", MERRA2, CONTAINMENT, U_COMPONENT, ADJUSTED, "pearson", SPHERICAL),
    ("SA", "JJA", "T1", ERA5, BASELINE, V_COMPONENT, ADJUSTED, "pearson", WGS84),
]


@pytest.mark.parametrize("key", REDERIVED, ids=["-".join(k[:3] + k[4:]) for k in REDERIVED])
def test_results_rederive_from_the_support_and_transform_records(
    main: pipeline.PipelineResult, key: tuple[str, ...]
) -> None:
    """Rebuild a result from the emitted records with fresh generators of its own stratum.

    Covers both folds' transforms (P1), each stratum's seeds (section 4), both
    measures (P5), every path, crosswalk variant, and transform, and the area model.
    """
    basin, season, fold, path, variant, variable, kind, measure, area_model = key
    years, x, y = _rederive(main, key)
    result = _result(main, basin, season, fold, path, variant, variable, kind, measure, area_model)
    assert result.supported and result.eligible_season_years == years
    estimator = {pipeline.PEARSON: pearson, pipeline.SPEARMAN: spearman}[measure]
    boot = bootstrap_interval(
        x,
        y,
        stratum_generator("block-bootstrap", basin, season, fold),
        replicates=FAST["bootstrap_replicates"],
        estimator=estimator,
    )
    perm = permutation_pvalue(
        x,
        y,
        stratum_generator("block-permutation", basin, season, fold),
        replicates=FAST["permutation_replicates"],
        estimator=estimator,
    )
    assert (boot.estimate, boot.lower, boot.upper, perm.pvalue) == (
        result.estimate,
        result.lower,
        result.upper,
        result.pvalue,
    )
    assert result.lag1_pairs == pipeline.lag1_pairs(years)
    assert result.lag1_autocorrelation_sst == pipeline.lag1_autocorrelation(x, years)
    assert result.lag1_autocorrelation_wind == pipeline.lag1_autocorrelation(y, years)


def test_rederived_p_values_pin_the_permutation_seeds_of_both_folds(
    main: pipeline.PipelineResult,
) -> None:
    # A planted stratum's p-value sits at the 1 / 1001 floor, which every seed gives, so
    # only a result off the floor shows its seed: REDERIVED holds one in each outer fold.
    floor = 1.0 / (1 + FAST["permutation_replicates"])
    off_floor = {key[2] for key in REDERIVED if _result(main, *key).pvalue > floor}
    assert off_floor == set(pipeline.FOLD_IDS)


def test_compute_results_uses_each_results_own_series_and_support() -> None:
    # Every key has its own abstained months and series, so a result wired to another
    # fold, variant, or path cannot reproduce its blocks (P1, P2-c, R4 rule 3).
    rng = np.random.default_rng(17)
    supported = {
        key: dict(zip(MONTHS, (rng.random(len(MONTHS)) > 0.03).tolist()))
        for key in itertools.product(pipeline.PATHS, BASINS, config.CROSSWALK_VARIANTS)
    }
    transformed: dict[tuple[str, ...], dict[tuple[int, int], float]] = {}
    for (path, basin, variant), fold, kind in itertools.product(
        supported, pipeline.FOLD_IDS, config.SERIES_TRANSFORMS
    ):
        variables = (pipeline.SST_VARIABLE,) if path == OISST else pipeline.WIND_VARIABLES
        for variable in variables:
            values = rng.normal(size=len(MONTHS)).tolist()
            transformed[(path, basin, variant, variable, fold, kind)] = dict(zip(MONTHS, values))
    computed = pipeline._compute_results(supported, transformed, 1, 1)
    assert len(computed) == N_RESULTS
    estimators = dict(pipeline.MEASURES)
    for (basin, season, fold, path, variant, variable, kind, measure), item in computed.items():
        sst_support = supported[(OISST, basin, variant)]
        wind_support = supported[(path, basin, variant)]
        years = tuple(
            year
            for year in calendar_season_years(fold, season)
            if all(sst_support[m] and wind_support[m] for m in season_months(season, year))
        )
        assert item.years == years
        for blocks, source, name in (
            (item.x, OISST, pipeline.SST_VARIABLE),
            (item.y, path, variable),
        ):
            values = transformed[(source, basin, variant, name, fold, kind)]
            expected = [[values[m] for m in season_months(season, year)] for year in years]
            np.testing.assert_array_equal(blocks, np.reshape(expected, (-1, 3)))
        estimate = estimators[measure](item.x.ravel(), item.y.ravel())
        assert _same(item.association.estimate, estimate)
    scoped = pipeline._compute_results(
        supported, transformed, 1, 1, pipeline.AREA_SENSITIVITY_SCOPE
    )
    assert len(scoped) == 128 and all(pipeline._is_primary(key) for key in scoped)


def test_inner_split_is_a_development_only_diagnostic(main: pipeline.PipelineResult) -> None:
    assert len(main.inner_split) == N_BASINS * 4 * 2
    diagnostics = {(d.basin_id, d.season, d.component): d for d in main.inner_split}
    expected_years = {
        "DJF": tuple(range(1991, 1997)),
        "MAM": (),  # NA MAM is iced in every year
        "JJA": (1990, 1991, 1992, 1994, 1995, 1996),  # July 1993 is abstained
        "SON": tuple(range(1990, 1997)),
    }
    for season, years in expected_years.items():
        diagnostic = diagnostics[("NA", season, U_COMPONENT)]
        assert diagnostic.season_years == years
        assert diagnostic.fit_window == config.INNER_FIT
        assert diagnostic.tune_window == config.INNER_TUNE
    assert diagnostics[("NA", "DJF", U_COMPONENT)].estimate > 0.5
    assert diagnostics[("NA", "DJF", V_COMPONENT)].estimate < -0.5
    assert diagnostics[("SP", "DJF", U_COMPONENT)].season_years == ()
    assert math.isnan(diagnostics[("SP", "DJF", U_COMPONENT)].estimate)


@pytest.mark.parametrize(("season", "component"), [("DJF", U_COMPONENT), ("JJA", V_COMPONENT)])
def test_inner_split_rederives_from_the_support_records(
    main: pipeline.PipelineResult, season: str, component: str
) -> None:
    # P1-a: season-adjusted fits on 1982-01 -- 1989-09 only, a Pearson estimate on the
    # tune season-years whose three months are supported for both series.
    fit_window, tune_window = config.INNER_FIT, config.INNER_TUNE
    rows = {
        (m.path, m.month): m
        for m in main.support_months
        if (m.basin_id, m.crosswalk_variant, m.area_model) == ("NA", BASELINE, SPHERICAL)
    }
    series = {}
    for path, variable in ((OISST, pipeline.SST_VARIABLE), (ERA5, component)):
        abstained = {
            m: abstain_below_coverage(
                dict(rows[(path, m)].means)[variable], rows[(path, m)].coverage
            )
            for m in MONTHS
        }
        fit_only = {m: abstained[m] for m in month_range(*fit_window)}
        fitted = fit_series_transform(fit_only, fit_window, ADJUSTED)
        series[path] = apply_series_transform(fitted, abstained)
    years = [
        year
        for year in range(1989, 1998)
        if all(tune_window[0] <= m <= tune_window[1] for m in season_months(season, year))
        and all(
            rows[(OISST, m)].supported and rows[(ERA5, m)].supported
            for m in season_months(season, year)
        )
    ]
    x, y = (
        np.array([[series[p][m] for m in season_months(season, year)] for year in years])
        for p in (OISST, ERA5)
    )
    [diagnostic] = [
        d
        for d in main.inner_split
        if (d.basin_id, d.season, d.component) == ("NA", season, component)
    ]
    assert diagnostic.season_years == tuple(years)
    assert diagnostic.estimate == pearson(x.ravel(), y.ravel())


def test_to_records_is_plain_json(main: pipeline.PipelineResult) -> None:
    records = main.to_records()
    assert set(records) == {
        "run",
        "support",
        "support_months",
        "support_spread",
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
    assert len(records["results"]) == N_RESULTS + N_AREA_RESULTS
    json.dumps(records, allow_nan=False)  # NaN became None; tuples became lists
    unsupported = next(r for r in records["results"] if r["effective_blocks"] == 0)
    assert unsupported["estimate"] is None and unsupported["eligible_season_years"] == []
    frozen = next(t for t in records["transforms"] if t["transform"] is None)
    assert frozen["kind"] == "detrended"
    primary = next(r for r in records["results"] if r["family_id"] == pipeline.PRIMARY_FAMILY_ID)
    assert primary["by_rejected"] in (True, False) and isinstance(primary["result_class"], str)
    month = records["support_months"][0]
    assert {e["reason"] for e in month["excluded"]} == set(OISST_EXCLUSION_REASONS)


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


# --- Peak memory (section 4 resource bounds, R5) -----------------------------------------

PEAK_MEMORY_CEILING_BYTES = 2 * 1024**3  # the 2 GiB ceiling; a breach is a stop
ROOT = Path(__file__).resolve().parents[1]


def _peak_memory_probe() -> dict[str, int]:
    """Peak memory of the pipeline, run in a fresh interpreter by the test below.

    First the grid-sized stages (static support, both OISST passes, the wind
    summaries, and the `C3` spread) on the production grids (OISST 720 x 1440,
    ERA5 721 x 1440, MERRA-2 361 x 576) over one study month, every input a
    generator yielding one day or month at a time; then the whole pipeline on
    the main synthetic world, whose later stages hold only basin-level series
    and so do not grow with the grid. Water everywhere below 80 degrees gives
    every basin its largest possible water set.
    """
    import resource
    import tracemalloc

    def one_month() -> tuple[date, date]:
        return date(1982, 1, 1), date(1982, 1, 31)

    study, months = pipeline.study_days, pipeline.STUDY_MONTHS
    pipeline.study_days, pipeline.STUDY_MONTHS = one_month, ((1982, 1),)  # this interpreter only
    grids = {
        OISST: (np.arange(-89.875, 90.0, 0.25), np.arange(0.125, 360.0, 0.25)),
        ERA5: (np.arange(90.0, -90.01, -0.25), np.arange(0.0, 360.0, 0.25)),
        MERRA2: (np.arange(-90.0, 90.01, 0.5), -180.0 + 0.625 * np.arange(576)),
    }
    polar = {
        p: np.broadcast_to(np.abs(la)[:, None] > 80.0, (la.size, lo.size))
        for p, (la, lo) in grids.items()
    }

    def oisst_days() -> Iterator[OisstDay]:
        lats, lons = grids[OISST]
        for day in range(1, 32):
            sst = np.where(polar[OISST], np.nan, 20.0 + 0.01 * day)
            err, ice = np.full(sst.shape, 0.3), np.full(sst.shape, np.nan)
            yield OisstDay(date(1982, 1, day), lats, lons, sst, err, ice)

    def winds(path: str) -> Iterator[WindMonth]:
        lats, lons = grids[path]
        shape = (lats.size, lons.size)
        u200, u850, v200 = np.full(shape, 12.0), np.full(shape, 2.0), np.full(shape, 1.0)
        yield WindMonth((1982, 1), lats, lons, u200, u850, v200, np.zeros(shape))

    lsm = polar[ERA5].astype(np.float64)
    frocean = 1.0 - polar[MERRA2]
    tracemalloc.start()
    _, rows = pipeline._support_and_series(
        oisst_days,
        (*grids[ERA5], lsm, np.zeros_like(lsm)),
        winds(ERA5),
        (*grids[MERRA2], frocean, np.zeros_like(frocean)),
        winds(MERRA2),
    )
    pipeline._spreads(rows)
    _, streaming_peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    pipeline.study_days, pipeline.STUDY_MONTHS = study, months
    pipeline.run_pipeline(**main_world().inputs())
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return {
        "streaming_tracemalloc_peak_bytes": streaming_peak,
        "max_rss_bytes": rss if sys.platform == "darwin" else rss * 1024,  # Linux: KiB
        "production_support_months": len(rows),
    }


def test_peak_memory_stays_below_the_2_gib_ceiling(
    record_testsuite_property: Callable[[str, object], None],
) -> None:
    """Measure and record the Stage A peak memory (section 4, R5) in a fresh interpreter."""
    code = (
        "import json, runpy, sys\n"
        f"sys.path.insert(0, {str(ROOT)!r})\n"
        f"probe = runpy.run_path({str(Path(__file__).resolve())!r})['_peak_memory_probe']\n"
        "print(json.dumps(probe()))\n"
    )
    done = subprocess.run(
        [sys.executable, "-c", code],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=900,
        check=False,
    )
    assert done.returncode == 0, done.stderr
    measured = json.loads(done.stdout.strip().splitlines()[-1])
    for name, value in measured.items():
        record_testsuite_property(f"h01_{name}", value)  # the R5 record (--junitxml)
    assert measured["production_support_months"] == 3 * N_BASINS * len(pipeline.WEIGHT_SETS)
    assert 0 < measured["streaming_tracemalloc_peak_bytes"] < PEAK_MEMORY_CEILING_BYTES
    assert 0 < measured["max_rss_bytes"] < PEAK_MEMORY_CEILING_BYTES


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
    assert first == again
    # Section 4: the stratum is basin x season x fold; each one alone changes the draws.
    for other in (("NA", "DJF", "T2"), ("WNP", "DJF", "T1"), ("NA", "JJA", "T1")):
        changed = pipeline.estimate_association(x, y, *other, spearman, 50, 50)
        assert (first.lower, first.upper) != (changed.lower, changed.upper)
        assert changed.estimate == first.estimate == spearman(x.ravel(), y.ravel())
    # The resampling uses the result's own measure (P4, R1).
    boot = bootstrap_interval(
        x, y, stratum_generator("block-bootstrap", "NA", "DJF", "T1"), 50, estimator=spearman
    )
    perm = permutation_pvalue(
        x, y, stratum_generator("block-permutation", "NA", "DJF", "T1"), 50, estimator=spearman
    )
    assert (first.lower, first.upper, first.pvalue) == (boot.lower, boot.upper, perm.pvalue)


def test_each_strata_permutation_null_uses_its_own_seed() -> None:
    # R1 and section 4: the permutation seed stratum is basin x season x outer fold. The
    # blocks are weakly associated, so p stays off its 1 / (1 + replicates) floor (which
    # every seed gives) and shows each component of the stratum, the fold and season of
    # T2 strata included.
    rng = np.random.default_rng(5)
    x = rng.normal(size=(14, 3))
    y = 0.1 * x + rng.normal(size=(14, 3))
    replicates = 1000
    strata = [
        ("NA", "SON", "T1"),
        ("NA", "SON", "T2"),
        ("WNP", "SON", "T2"),
        ("NA", "JJA", "T2"),
        ("NA", "DJF", "T2"),
    ]
    pvalues = []
    for stratum in strata:
        result = pipeline.estimate_association(x, y, *stratum, pearson, 10, replicates)
        own = permutation_pvalue(
            x, y, stratum_generator("block-permutation", *stratum), replicates=replicates
        )
        assert result.pvalue == own.pvalue > 1.0 / (1 + replicates), stratum
        pvalues.append(result.pvalue)
    assert len(set(pvalues)) == len(strata)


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


BLOCK_MEANS = np.array([[1.0, 1.0, 1.0], [2.0, 2.0, 2.0], [4.0, 4.0, 4.0], [3.0, 3.0, 3.0]])
DEVIATIONS = np.array([-1.5, -0.5, 1.5, 0.5])


def test_lag1_autocorrelation_of_block_means() -> None:
    years = [2001, 2002, 2003, 2004]
    expected = float(DEVIATIONS[:-1] @ DEVIATIONS[1:] / (DEVIATIONS @ DEVIATIONS))
    assert pipeline.lag1_autocorrelation(BLOCK_MEANS, years) == pytest.approx(expected)
    assert pipeline.lag1_pairs(years) == 3
    assert math.isnan(pipeline.lag1_autocorrelation(np.empty((0, 3)), []))
    assert math.isnan(pipeline.lag1_autocorrelation(BLOCK_MEANS[:1], [2001]))
    assert math.isnan(pipeline.lag1_autocorrelation(np.ones((5, 3)), range(2001, 2006)))


def test_lag1_autocorrelation_pairs_consecutive_season_years_only(
    main: pipeline.PipelineResult,
) -> None:
    # P3: lag 1 is one season-year. An abstained season-year inside a fold breaks a
    # pair; the mean and variance still use every eligible block.
    gapped = [2001, 2002, 2005, 2006]
    pairs = DEVIATIONS[0] * DEVIATIONS[1] + DEVIATIONS[2] * DEVIATIONS[3]
    expected = float(pairs / (DEVIATIONS @ DEVIATIONS))
    assert pipeline.lag1_autocorrelation(BLOCK_MEANS, gapped) == pytest.approx(expected)
    assert pipeline.lag1_pairs(gapped) == 2
    assert math.isnan(pipeline.lag1_autocorrelation(BLOCK_MEANS, [2001, 2003, 2005, 2007]))
    assert pipeline.lag1_pairs([2001, 2003, 2005, 2007]) == 0
    for bad in ([2001, 2002, 2003], [2001, 2002, 2002, 2003], [2004, 2003, 2002, 2001]):
        with pytest.raises(ValueError, match="strictly increasing"):
            pipeline.lag1_autocorrelation(BLOCK_MEANS, bad)
    # WNP SON 2000 is abstained (a missing sst day), so T1 keeps 13 blocks and 11 pairs.
    wnp = _result(main, "WNP", "SON", "T1")
    assert wnp.eligible_season_years == (1997, 1998, 1999, *range(2001, 2011))
    assert wnp.supported and wnp.lag1_pairs == 11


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
    static = pipeline.StaticSupport({OISST: grid}, {OISST: water}, {OISST: weights})
    with pytest.raises(ValueError, match="changed between passes"):
        pipeline._oisst_support(factory, static)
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
        list(pipeline.wind_months(MERRA2, months))
    checked = list(pipeline.wind_months(MERRA2, world.winds(MERRA2)))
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


def _refused_days() -> Iterator[OisstDay]:
    raise AssertionError("no field may be read before the pre-flight checks pass")


@pytest.mark.parametrize(
    "missing", [(1997, "JJA"), (2005, "DJF"), (2016, "SON"), (2024, "MAM")], ids=str
)
def test_preflight_needs_a_roni_phase_for_every_scored_season_year(
    world: World, missing: tuple[int, str]
) -> None:
    # R2(b): the pre-flight checks find a scored season-year without a phase before any
    # field is read, whichever fold and season it scores in.
    full = roni_table()
    assert pipeline.preflight(LEDGER, full, 10, 10) == classify_episodes(full)
    gapped = {key: value for key, value in full.items() if key != missing}
    unscored = {key: value for key, value in full.items() if key != (missing[0], "JFM")}
    assert pipeline.preflight(LEDGER, unscored, 10, 10) == classify_episodes(unscored)
    message = f"no RONI phase for season-year {missing[0]} {missing[1]}"
    with pytest.raises(ValueError, match=message):
        pipeline.preflight(LEDGER, gapped, 10, 10)
    with pytest.raises(ValueError, match=message):
        pipeline.run_pipeline(**world.inputs(roni=gapped, oisst_days=_refused_days))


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


# --- The Stage D parts: static support, one month, analysis ---------------------------------


@pytest.fixture(scope="module")
def main_inputs() -> dict[str, Any]:
    return main_world().inputs()


@pytest.fixture(scope="module")
def main_static(main_inputs: dict[str, Any]) -> pipeline.StaticSupport:
    return pipeline.static_support(
        main_inputs["oisst_days"], main_inputs["era5_invariants"], main_inputs["merra2_constants"]
    )


def _days_of(factory: Callable[[], Iterator[OisstDay]], month: tuple[int, int]) -> list[OisstDay]:
    later = itertools.dropwhile(lambda d: (d.day.year, d.day.month) < month, factory())
    return list(itertools.takewhile(lambda d: (d.day.year, d.day.month) == month, later))


def test_static_support_gives_the_runs_support_records(
    main: pipeline.PipelineResult, main_static: pipeline.StaticSupport
) -> None:
    assert main_static.records == main.support
    assert tuple(main_static.grids) == tuple(main_static.water) == pipeline.PATHS
    assert tuple(main_static.weights) == pipeline.PATHS


def test_each_reanalysis_paths_static_support_needs_only_its_static_fields(
    main_inputs: dict[str, Any], main_static: pipeline.StaticSupport
) -> None:
    # R5 Stage B freezes these parts before any OISST day exists.
    for path, name in ((ERA5, "era5_invariants"), (MERRA2, "merra2_constants")):
        part = pipeline.reanalysis_static(path, main_inputs[name])
        whole = main_static.path(path)
        assert part.path == whole.path == path
        np.testing.assert_array_equal(part.water, whole.water)
        np.testing.assert_array_equal(part.grid.lats, whole.grid.lats)
        assert part.records == tuple(r for r in main_static.records if r.path == path)
    with pytest.raises(ValueError, match="'oisst-daily' is not a reanalysis path"):
        pipeline.reanalysis_static(OISST, main_inputs["era5_invariants"])


@pytest.mark.parametrize("month", [(1985, 3), (2000, 10), (2024, 12)])
def test_month_support_gives_the_runs_rows_for_that_month(
    main: pipeline.PipelineResult,
    main_inputs: dict[str, Any],
    main_static: pipeline.StaticSupport,
    month: tuple[int, int],
) -> None:
    # The Stage D resume unit: one month on every path equals that month of a whole run.
    index = MONTHS.index(month)
    rows = pipeline.month_support(
        main_static,
        month,
        _days_of(main_inputs["oisst_days"], month),
        main_inputs["era5_winds"][index],
        main_inputs["merra2_winds"][index],
    )
    expected = [m for m in main.support_months if m.month == month]
    assert len(rows) == 3 * N_BASINS * len(pipeline.WEIGHT_SETS)
    assert [pipeline.plain_record(r) for r in rows] == [pipeline.plain_record(m) for m in expected]


def test_each_shear_component_takes_its_own_850_hpa_level(
    main_inputs: dict[str, Any], main_static: pipeline.StaticSupport
) -> None:
    # H01-T-SHEAR-v1: dU = U200 - U850 and dV = V200 - V850 per native cell-month, with
    # the magnitude from both; a cell-month is invalid if either level of either component
    # is missing or fill, and an invalid cell stays in the coverage denominator (rule 6).
    # The world's 850 hPa winds differ by path, component, basin, and month; here two
    # MERRA-2 NA cells also carry the below-ground fill (NaN) at 850 hPa only.
    month = (1990, 7)
    index = MONTHS.index(month)
    era5 = main_inputs["era5_winds"][index]
    merra2 = main_inputs["merra2_winds"][index]
    inside = main_static.weights[MERRA2][("NA", CONTAINMENT, SPHERICAL)]  # in every variant
    first, last = ((int(inside.rows[k]), int(inside.cols[k])) for k in (0, -1))
    u850, v850 = merra2.u850.copy(), merra2.v850.copy()
    u850[first] = np.nan
    v850[last] = np.nan
    merra2 = dataclasses.replace(merra2, u850=u850, v850=v850)
    assert np.isfinite(merra2.u200[first]) and np.isfinite(merra2.v200[last])  # 850 hPa only
    records = {ERA5: era5, MERRA2: merra2}
    for record in records.values():
        assert not np.array_equal(record.u850, record.v850)
    assert not np.array_equal(era5.u850, main_inputs["era5_winds"][index + 1].u850)
    rows = pipeline.month_support(
        main_static, month, _days_of(main_inputs["oisst_days"], month), era5, merra2
    )
    gaps = 0
    for row in rows:
        if row.path == OISST:
            continue
        record = records[row.path]
        weights = main_static.weights[row.path][
            (row.basin_id, row.crosswalk_variant, row.area_model)
        ]
        cells = (weights.rows, weights.cols)
        du = (record.u200 - record.u850)[cells]
        dv = (record.v200 - record.v850)[cells]
        valid = np.isfinite(du) & np.isfinite(dv)
        w = weights.weights_m2
        expected = {
            U_COMPONENT: du,
            V_COMPONENT: dv,
            pipeline.MAGNITUDE_VARIABLE: np.sqrt(du**2 + dv**2),
        }
        for variable, mean in row.means:
            if not valid.any():
                assert math.isnan(mean)
                continue
            value = np.sum(w[valid] * expected[variable][valid]) / np.sum(w[valid])
            assert mean == pytest.approx(value, rel=1e-12, abs=1e-12), (row.path, variable)
        assert row.coverage == pytest.approx(np.sum(w[valid]) / np.sum(w), rel=1e-12)
        assert row.n_valid_cells == int(valid.sum()) and row.n_static_cells == w.size
        if row.basin_id == "NA":  # NA's only invalid cells are the two 850 hPa gaps
            invalid = set(zip(weights.rows[~valid].tolist(), weights.cols[~valid].tolist()))
            assert invalid == ({first, last} if row.path == MERRA2 else set())
            assert (row.coverage < 1.0) == (row.path == MERRA2)
            gaps += row.path == MERRA2
    assert gaps == len(pipeline.WEIGHT_SETS)


def test_month_support_stops_on_an_incomplete_or_mislabelled_month(
    main_inputs: dict[str, Any], main_static: pipeline.StaticSupport
) -> None:
    month = (1982, 2)
    days = _days_of(main_inputs["oisst_days"], month)
    era5, merra2 = main_inputs["era5_winds"], main_inputs["merra2_winds"]
    cases = [
        ((2025, 1), days, era5[1], merra2[1], "\\(2025, 1\\) is not a study month"),
        (month, days[:-1], era5[1], merra2[1], "27 days for a 28-day month"),
        (month, days[1:], era5[1], merra2[1], "item 1 is"),
        (month, [*days, _shift(days[-1], 1)], era5[1], merra2[1], "item 29 is"),
        (month, days, era5[2], merra2[1], f"{ERA5}: the record holds month \\(1982, 3\\)"),
        (month, days, era5[1], merra2[0], f"{MERRA2}: the record holds month \\(1982, 1\\)"),
    ]
    for target, oisst, era5_month, merra2_month, message in cases:
        with pytest.raises(ValueError, match=message):
            pipeline.month_support(main_static, target, oisst, era5_month, merra2_month)


def test_analyze_needs_every_support_record_and_month_once(
    main: pipeline.PipelineResult,
) -> None:
    kwargs: dict[str, Any] = {"ledger_version": LEDGER, "roni": roni_table(), **FAST}
    rows = list(main.support_months)
    with pytest.raises(ValueError, match="support records must list"):
        pipeline.analyze(support=main.support[::-1], support_months=rows, **kwargs)
    first = rows[0]
    cases = [
        (rows[:-1], "exactly once"),
        ([*rows, dataclasses.replace(rows[-1])], "is repeated"),
        ([*rows, dataclasses.replace(first, month=(2025, 1))], "exactly once"),
        (
            [dataclasses.replace(first, n_static_cells=first.n_static_cells + 1), *rows[1:]],
            "no matching static support record",
        ),
        ([dataclasses.replace(first, area_model="planar"), *rows[1:]], "no matching static"),
    ]
    for months, message in cases:
        with pytest.raises(ValueError, match=message):
            pipeline.analyze(support=main.support, support_months=months, **kwargs)
    with pytest.raises(ValueError, match="ledger_version"):
        pipeline.analyze(
            support=main.support, support_months=rows, **{**kwargs, "ledger_version": ""}
        )

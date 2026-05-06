# GUCM-H Implementation Plan

> **Status.** Living document. Every phase below has acceptance criteria; do not advance to the next phase until those criteria are met. The plan is owned by the maintainer; AI-assisted contributions follow the rules in [`AGENTS.md`](../AGENTS.md). Scope decisions documented in the [`README.md`](../README.md) and the manuscript are inputs to this plan, not negotiable inside it.

This document translates the four-layer hazard architecture and six-peril scope of the GUCM-H from the manuscript into a phase-by-phase, dependency-aware build-out plan. It is structured so that each phase produces a tagged, testable artifact before the next phase begins.

---

## Table of contents

1. [Guiding principles](#1-guiding-principles)
2. [Target end-state](#2-target-end-state)
3. [Phase map and dependency graph](#3-phase-map-and-dependency-graph)
4. [Phase 0 — Repository scaffolding](#phase-0--repository-scaffolding)
5. [Phase 1 — Shared infrastructure](#phase-1--shared-infrastructure)
6. [Phase 2 — Per-peril module skeletons](#phase-2--per-peril-module-skeletons)
7. [Phase 3 — Per-peril science pipelines](#phase-3--per-peril-science-pipelines)
8. [Phase 4 — Multi-peril stochastic catalog integration](#phase-4--multi-peril-stochastic-catalog-integration)
9. [Phase 5 — Uncertainty quantification outer loop](#phase-5--uncertainty-quantification-outer-loop)
10. [Phase 6 — Validation and benchmarks](#phase-6--validation-and-benchmarks)
11. [Phase 7 — Manuscript completion](#phase-7--manuscript-completion)
12. [ML governance gates (cross-cutting)](#ml-governance-gates-cross-cutting)
13. [Risk register](#risk-register)
14. [Out-of-scope explicitly](#out-of-scope-explicitly)

---

## 1. Guiding principles

These principles override any tactical decision in the plan below. They are the same principles enforced in [`AGENTS.md`](../AGENTS.md):

- **Physics before statistics before ML.** Layer 3 parametric models exist before any Layer 4 ML model is trained.
- **Sparse `(rows, cols, vals)` representation throughout.** Dense `(n_events, n_rows, n_cols)` arrays are forbidden in stochastic loops; a CI test fails any commit that materializes one above the configured memory threshold.
- **Reproducibility governance is enforced in CI, not promised in prose.** Constants registry import, sparse-schema compliance, ERA5 cache validation, and ML-governance metadata are checked on every commit.
- **Earthquake / tsunami / volcanic eruption are out of scope.** No phase below adds them. The literature review for these perils is preserved in the methodology document for completeness.
- **Companion model patterns are the template.** The 15-stage pipeline structure, sparse event schema, and `_config.py` / `_logging.py` / `_io.py` share-library pattern come from [`us-hail-cat-model`](https://github.com/cmelhauser/us-hail-cat-model) and [`us-hurricane-cat-model`](https://github.com/cmelhauser/us-hurricane-cat-model). Adapt; do not reinvent.
- **Smoke before full.** Every catalog or simulation step runs at a 1,000-year smoke length and passes its diagnostics before the 100,000-year production length is generated.

---

## 2. Target end-state

When the plan completes, the repository delivers:

| # | Artifact | Description |
|---|----------|-------------|
| 1 | `gucm/` shared library | Constants registry, logging, I/O, sparse schema, ERA5 cache client, event-validation utilities. |
| 2 | Six peril hazard modules | TC, hail/SCS, flood, wildfire, drought, coastal — each a 14-stage **hazard-only** Python pipeline producing calibrated historical catalogs, EVT models, and stochastic catalogs. No vulnerability or financial-loss stages. |
| 3 | Multi-peril stochastic catalog | 100,000-year integrated event set with shared `(peril_id, event_id, year, rows, cols, vals, intensity_metric)` schema; climate-state-conditioned event frequencies preserve physical inter-peril coherence. |
| 4 | Five-category UQ outer loop | Propagation-traceable credible intervals on every per-peril RP map and on aggregate multi-peril catalog statistics. |
| 5 | Validation suite | Per-peril hindcast and out-of-sample tests; geographic cross-validation for global ML extrapolation; catalog-convergence diagnostics. |
| 6 | Reproducibility surface | `run_pipeline.py` orchestrator with `--peril`, `--from`, `--only`, `--skip`, `--skip-ml`, `--n-years`, `--dry-run`, `--validate` flags; provenance manifests at every stage; tagged release with archived Zenodo DOI. |
| 7 | Completed manuscript | `docs/pnas_unified_multipleril_article.md` Results section populated from real pipeline outputs; figures rendered; AI-disclosure quantitative evidence section filled in. |

---

## 3. Phase map and dependency graph

```
Phase 0 ─┬─▶ Phase 1 ─┬─▶ Phase 2 ─┬─▶ Phase 3a (TC)
         │            │            │
         │            │            ├─▶ Phase 3b (hail/SCS)
         │            │            │
         │            │            ├─▶ Phase 3c (flood)
         │            │            │
         │            │            ├─▶ Phase 3d (wildfire)
         │            │            │
         │            │            ├─▶ Phase 3e (drought + compound)
         │            │            │
         │            │            └─▶ Phase 3f (coastal / SLR)
         │            │
         │            └─▶ ML governance harness ──┐
         │                                        │
         └────────────────────────────────────────┴─▶ Phase 4 ─▶ Phase 5 ─▶ Phase 6 ─▶ Phase 7
```

Phases 3a–3f are parallelizable once Phases 0–2 complete and the ML governance harness is in place. Phase 4 cannot start until at least three perils have completed Phase 3 at smoke-test length so that inter-peril coherence diagnostics have something to test. Phase 5 (UQ) wraps Phases 3 and 4 — it does not run as a single end-of-build task; each per-peril Phase 3 produces UQ-ready outputs and the Phase 5 harness composes them.

---

## Phase 0 — Repository scaffolding

**Goal.** Make the repository runnable in CI, with a working environment, lint/format/type configuration, test scaffold, and documentation index. No science code yet.

### Deliverables

- `environment.yml` with Python 3.11+, the dependency stack documented in the manuscript Materials and Methods, and pinned versions for `numpy`, `pandas`, `xarray`, `rasterio`, `scipy`, `lmoments3`, `pymc`, `xgboost`, `lightgbm`, `torch`, `cdsapi`.
- `Dockerfile` and `.dockerignore` mirroring the conda environment for reproducibility on CI runners.
- `pyproject.toml` upgraded with `ruff`, `mypy`, `pytest`, `pytest-cov` configuration; package name `gucm`; placeholder `dependencies = []` replaced with the runtime subset of `environment.yml`.
- `.pre-commit-config.yaml` enabling `ruff`, `ruff-format`, `mypy --strict` (where typed), and a custom hook that fails any commit that contains forbidden tokens (e.g. inline `NROWS = 520`).
- `.github/workflows/tests.yml` running lint, type-check, unit tests, and a "no dense array" CI test against a synthetic-events fixture.
- `.github/PULL_REQUEST_TEMPLATE.md` and `.github/ISSUE_TEMPLATE/` lifted from the companion repos and adapted to GUCM-H scope.
- `CHANGELOG.md` initialized with `0.1.0 — scaffolding` entry.
- `docs/README.md` documentation index listing every document under `docs/` with one-line descriptions.

### Acceptance criteria

- `pre-commit run --all-files` clean.
- `pytest -q` green on a placeholder test that asserts the package imports.
- CI green on `main` after the scaffolding PR.
- `python -c "import gucm; print(gucm.__version__)"` works.

### Risks

- Conda solver instability with CDS / cfgrib / eccodes on Linux runners. **Mitigation:** pin an Anaconda channel snapshot and document fallback to `mamba`.

---

## Phase 1 — Shared infrastructure

**Goal.** Build the cross-peril substrate every Phase 3 module will depend on.

### Deliverables

#### 1.1 Constants registry — `gucm/_config.py`

Single source of truth for:

- **Global grid:** `NROWS_GLOBAL`, `NCOLS_GLOBAL`, `DX = 0.05`, `LAT_MAX`, `LAT_MIN`, `LON_MIN`, `LON_MAX`.
- **CONUS grid (legacy companion-model output ingest):** `NROWS_CONUS = 520`, `NCOLS_CONUS = 1180`.
- **Return periods:** `RP_YEARS = (10, 25, 50, 100, 200, 250, 500, 1000, 5000, 10000)`.
- **Catalog lengths:** `N_SIM_YEARS_SMOKE = 1_000`, `N_SIM_YEARS_SHORT = 10_000`, `N_SIM_YEARS_FULL = 100_000`.
- **Per-peril intensity metrics and thresholds:** TC `WIND_MS_TS = 17.0`, hail `MESH_MM_THRESH = 25.4`, flood depth thresholds, FWI cuts, SPI cuts, SLR scenario set.
- **ERA5 era boundaries:** `ERA5_PRE_RADIOSONDE = (1940, 1957)`, `ERA5_MODERN = (1958, 1978)`, `ERA5_SATELLITE = (1979, 2099)`.
- **Climate-state index columns:** `CLIMATE_INDICES = ("ENSO34", "AMO", "PDO", "NAO")`.
- **RNG defaults:** `RNG_SEED = 42`.
- **Sparse-schema memory ceiling:** `SPARSE_DENSE_FORBIDDEN_BYTES`.

A test (`tests/test_no_duplicated_constants.py`) parses every script in `gucm/`, `perils/`, and `stochastic/` and fails if a forbidden token (any of the constant names above) appears as an assignment target.

#### 1.2 Logging — `gucm/_logging.py`

Lift `get_logger()` from companion repos. Adds a structured-log formatter that records stage, peril, and provenance-manifest hash on every log line.

#### 1.3 I/O — `gucm/_io.py`

Lift the companion `_io.py`. Adds:

- `write_geotiff(path, arr, profile)` with deterministic compression and tag set.
- `latlon_to_grid(lat, lon, grid="global")` and the inverse, returning `(row, col)` for the registry-defined grid.
- `haversine_km(lat1, lon1, lat2, lon2)`.
- `read_sparse_event(path) -> SparseEvent` and `write_sparse_event(path, event)`.
- `read_provenance_manifest(path) -> Manifest` and a `Manifest` dataclass capturing stage name, input checksums, applied quality flags, active assumptions, output checksums, and run timestamp.

#### 1.4 Sparse schema — `gucm/_schema.py`

Define the canonical schema as a `dataclass`:

```python
@dataclass(frozen=True)
class SparseEvent:
    peril_id: int                 # 0=TC_wind, 1=TC_surge, ...
    event_id: int
    year: int
    rows: np.ndarray              # int16
    cols: np.ndarray              # int16
    vals: np.ndarray              # float32
    intensity_metric: str         # "m/s", "mm", "m", "FRP", "SPI", "mm_SLR"
```

A `validate(event)` function checks: dtype compliance, shape parity, intensity-metric ↔ peril-id consistency, no NaN, value bounds, and that no row/col exceeds grid bounds. The validator is invoked at write time and at the boundary of every Phase 3 stage.

A CI test (`tests/test_sparse_safety.py`) instruments stochastic loops via a `numpy` allocation tracker and fails if any allocation exceeds `SPARSE_DENSE_FORBIDDEN_BYTES`.

#### 1.5 ERA5 feature cache — `gucm/era5_cache/`

A versioned feature-store that every peril module reads from:

- `download.py` — `cdsapi`-driven ERA5 / ERA5-Land download for a registry-defined variable list. Idempotent; skips if checksum matches.
- `extract.py` — peril-agnostic interpolation onto the global 0.05° grid; standardized coordinate convention (`lat` ascending, `lon` -180..180); standardized unit conversion (Kelvin → Celsius for 2 m T; Pa → hPa for surface pressure; m·s⁻¹ retained for wind).
- `feature_views.py` — peril-specific feature builders (TC: SST, shear, vorticity; SCS: CAPE, CIN, shear; flood: precip, soil moisture; wildfire: FWI components; drought: SPI). Each feature view emits a versioned checksum stored alongside the feature.
- `cache_validator.py` — at the start of every Phase 3 stage 01, compares the live cache checksums against the values recorded in the previous stage's manifest. Mismatch aborts the run with an explicit error.

#### 1.6 ML governance harness — `gucm/ml_governance/`

A lightweight harness any Layer-4 ML model must use:

- `BaselineRegistry` — every ML component must register (i) a callable baseline function, (ii) a held-out validation specification (temporal split, geographic CV folds, bootstrap), (iii) a pre-specified error-tolerance threshold, (iv) an out-of-support detector (Mahalanobis-distance threshold by default), (v) a fallback callable.
- A decorator `@governed_ml(name=..., baseline=..., tolerance=..., detector=..., fallback=...)` that, at call time, runs the detector and routes out-of-support inputs to the fallback automatically.
- A `verify_governance.py` CI script that scans the codebase for `@governed_ml` uses and confirms each one has a corresponding entry in the registry with non-null fields. Fails CI if any field is missing.

### Acceptance criteria

- `gucm/_config.py` is the only file that defines the constants enumerated above (test).
- `gucm/_schema.SparseEvent` and `validate()` are used by every I/O function.
- `python -m gucm.era5_cache.download --variables sst --year 2020 --month 9` writes a deterministic checksum-stamped artifact and is skipped on rerun.
- `verify_governance.py` runs green when there are no ML models registered (vacuous), and fails when a synthetic test introduces an `@governed_ml`-decorated function with a missing baseline.
- A "no dense array" CI test passes on a synthetic stochastic-loop fixture.

### Risks

- **ERA5 download throughput.** CDS API throttles aggressive concurrency. **Mitigation:** the download tool implements `tenacity` retry with exponential backoff and chunks requests by year × variable.
- **Coordinate convention drift.** Several ERA5 distributions vary in `lat` ordering and longitude convention. **Mitigation:** `extract.py` enforces canonical convention at the cache boundary; downstream code never has to choose.
- **Sparse-schema CI false positives.** Allocation-tracking can flag legitimate large-but-bounded allocations (e.g., reading a full-year ERA5 field). **Mitigation:** annotate intentional bulk reads with a context manager that whitelists them.

---

## Phase 2 — Per-peril module skeletons

**Goal.** Stand up the six peril module directory trees as runnable but empty 14-stage hazard-only pipelines. Each peril produces an end-to-end `--dry-run` that validates orchestration without doing any science.

### Deliverables

#### 2.1 Per-peril directory pattern (hazard-only — 14 stages)

For each peril `<P>` ∈ `{tc, hail, flood, wildfire, drought, coastal}`, create:

```
perils/<P>/
├── __init__.py
├── _peril_config.py           # peril-specific constants imported from gucm/_config
├── 01_download_*.py           # primary hazard input download
├── 02_download_era5.py        # peril-specific ERA5 feature view (uses gucm/era5_cache)
├── 03_download_validation.py  # validation observations only — never used as hazard input
├── 04_process_<input>.py
├── 05_build_footprints.py
├── 06_calibrate_<param>.py
├── 07_build_climo.py
├── 08_build_event_catalog.py  # sparse from day one
├── 09_fit_cdf_regional.py
├── 10_build_smooth_cdf.py
├── 11_build_occurrence_probs.py
├── 11b_prepare_topography.py  # optional ancillary
├── 12_apply_mask.py
├── 13_generate_stochastic_catalog.py  # sparse-safe; smoke-first
├── 14_train_governed_ml.py    # Layer-4 ML training + governance validation (NOT vulnerability)
└── 15_render_figures.py       # hazard-intensity diagnostics only
```

> **Hazard-only scope.** The companion CONUS hail and US hurricane pipelines reserved a stage 14 slot for placeholder vulnerability-curve scaffolding. **The GUCM-H pipeline does not have that stage.** Stage 14 in the GUCM-H is repurposed for governed Layer-4 ML training and governance validation. Stage 15 produces hazard-intensity diagnostics only — return-period maps, calibration scatter plots, catalog-convergence diagnostics — never damage ratios, loss curves, or financial outputs. There is no `14_build_vulnerability.py` in this repository, and a CI test fails any commit that introduces one.

Each script implements a `main(args)` function and emits a provenance manifest. Stage 01 writes a manifest even when downloading nothing.

#### 2.2 Pipeline orchestrator — `run_pipeline.py`

CLI flags mirror the companion models:

```bash
python run_pipeline.py --peril tc --only 01
python run_pipeline.py --peril hail --from 06
python run_pipeline.py --peril all --skip 14,15
python run_pipeline.py --peril flood --dry-run
python run_pipeline.py --peril wildfire --validate
python run_pipeline.py --peril tc --skip-ml
python run_pipeline.py --peril tc --n-years 1000      # smoke
```

The orchestrator routes to `perils/<P>/<NN>_<name>.py:main(args)`. For `--peril all`, perils run in registry order.

#### 2.3 Conftest and fixtures

`tests/conftest.py` provides:

- `load_stage(peril, stage)` — resolves a stage script.
- A synthetic-data fixture for each peril that exercises stages 01–15 in `--dry-run` mode without real data.

### Acceptance criteria

- `python run_pipeline.py --peril <P> --dry-run` for every `P` produces a manifest at every stage and exits 0.
- `tests/test_run_pipeline.py` covers `--only`, `--from`, `--skip`, `--peril all`, and `--dry-run` modes.
- Per-peril `_peril_config.py` files import from `gucm/_config.py` and define no shadowing constants.

### Risks

- **Stage-numbering collisions across perils.** Some perils have a natural stage that does not map onto the 15-stage template (e.g. drought has no rupture-style event boundary). **Mitigation:** keep the 15-stage scaffold for orchestration uniformity; some stages emit a "no-op manifest" with a documented justification rather than skipping the script entirely.

---

## Phase 3 — Per-peril science pipelines

**Goal.** Build the science. Each phase 3 sub-phase produces a calibrated historical catalog, a fitted EVT/regional frequency model, and a smoke-length stochastic catalog with provenance manifests at every step. Each sub-phase is a standalone deliverable; perils can run in parallel after Phase 2.

The recommended order is: **TC → hail → flood → wildfire → drought → coastal**. TC and hail have CONUS proof-of-concept models to lift from; the remaining four are new builds and benefit from the patterns established by the first two.

### Phase 3a — Tropical cyclone

**Goal.** Global TC wind, surge, and inland-flood hazard generation grounded in HURDAT2 / IBTrACS, parametrized by the Holland (1980/2010) vortex with Kaplan–DeMaria inland decay, and ERA5-conditioned for frequency.

**Reuse from companion model.** Lift HURDAT2 parsing, era-stratified track-quality assignment, Holland vortex implementation, Kaplan–DeMaria decay, and Bayesian hierarchical regional GPD code from `us-hurricane-cat-model`. Wrap in the GUCM-H sparse schema and global grid.

**Per-stage notes.**

- **01.** HURDAT2 + IBTrACS download, era stratification, manifest. Extend track parser beyond CONUS coastline to global basins (Eastern Pacific, Western Pacific, North Indian, South Indian, South Pacific, Southwest Indian).
- **02.** ERA5 feature view: SST, 850 hPa vorticity, 200–850 hPa shear magnitude, 600 hPa RH, ENSO 3.4. All from `gucm/era5_cache`.
- **04.** Holland $R_{\text{max}}$ regression (Willoughby–Rahn 2004) plus shape parameter $B$ (Vickery–Wadhera 2008) where wind radii missing.
- **05.** Holland vortex on the global 0.05° grid; forward-motion asymmetry; Kaplan–DeMaria inland decay; Davenport–Wieringa surface-roughness correction.
- **06.** Bias / RMSE calibration against ASOS for North Atlantic; deterministic fallback when ML calibration not used.
- **08.** Sparse event catalog at 17 m s⁻¹ TS-force threshold.
- **09.** Bayesian hierarchical GPD by basin (NA, EP, WP, NI, SI, SP, SWI), pooling shape across basins with regional scale.
- **13.** Stochastic catalog by perturbed historical track resampling, with frequency conditioned on Layer 1 ERA5 climate state. Smoke at `N_SIM_YEARS_SMOKE`, then full at `N_SIM_YEARS_FULL`.
- **Layer 4 ML — TC surge surrogate.** ADCIRC reference runs define training truth; surrogate maps track features to peak surge at coastal locations. Governed via the harness; fallback is the analytical surge approximation (Resio & Irish 2015).
- **Layer 4 ML — Holland $B$ / $R_{\text{max}}$ PINN.** Optional; deployed only if it beats Willoughby–Rahn / Vickery–Wadhera on held-out ASOS RMSE.

**Acceptance criteria.**

- Global historical catalog covers HURDAT2 + IBTrACS through current year; manifest documents era boundaries.
- Hindcast wind RMSE vs. ASOS in the NA basin is within ±10% of the companion hurricane model.
- Smoke-catalog (1k years) Poisson-rate diagnostic by basin matches the historical observed rate within 95% credible interval.
- TC surge surrogate passes the five-component governance check; out-of-support trigger rate documented per basin.
- 100k-year RP map at 100-yr return is reproducible bit-for-bit from the seed.

### Phase 3b — Hail and severe convective storm

**Goal.** Hail hazard derived from the CONUS MESH75 sparse event templates (Melhauser 2026a) and extended globally via an ERA5-ingredient gradient-boosted-tree occurrence model.

**Reuse from companion model.** Lift the entire `us-hail-cat-model` 15-stage pipeline output: corrected daily MESH75 GeoTIFFs, sparse `event_peaks.npz`, regional GPD parameters. Treat these as a *historical event template library* indexed by ERA5 ingredient signature.

**Per-stage notes.**

- **02.** ERA5 feature view: mixed-layer CAPE, CIN, 0–6 km bulk shear, freezing-level height.
- **08.** Two event sources: (i) CONUS MESH75 sparse templates (lifted from companion); (ii) globally extrapolated occurrence from the GBT model.
- **09.** Regional GPD by ingredient-derived hail-environment cluster; CONUS uses the companion's regional clustering as anchor.
- **13.** For CONUS, resample MESH75 templates conditional on simulated ERA5 ingredients. Outside CONUS, simulate event size from the GBT intensity regression and a simplified convective cell model.
- **Layer 4 ML — global occurrence GBT.** Trained on US CAPE/CIN/shear/freezing-level features with SPC report climatology as label. Geographic cross-validation against ESWD (Europe) and Australian radar climatologies. Out-of-support detector flags regions far from US training feature support; fallback is a CAPE-shear threshold baseline.

**Acceptance criteria.**

- CONUS RP map reproduces the companion hail model within ±5%.
- ESWD validation BSS exceeds the CAPE-shear baseline by the pre-specified tolerance (≥ 0.15).
- Out-of-support flags are propagated to the per-cell credible interval.

### Phase 3c — Flood (riverine and pluvial)

**Goal.** Globally generalizable flood hazard generation conditioned on ERA5 precipitation, soil moisture, and circulation, footprinted via Fathom Global at baseline RP and refined by a LISFLOOD-FP ML surrogate where reference runs are available.

**Per-stage notes.**

- **02.** ERA5 feature view: total precipitation, convective fraction, antecedent soil-water index (ERA5-Land), blocking circulation index.
- **04–05.** Basin definitions from GloFAS (Alfieri et al. 2013).
- **08.** Synthetic flood event catalog by sampling from ERA5 precipitation conditional on the climate state, routed through simplified catchment hydrologic proxies.
- **13.** Stochastic events scale the Fathom Global baseline envelope to the simulated event's RP.
- **Layer 4 ML — LISFLOOD-FP surrogate.** Trained on a curated set of LISFLOOD-FP reference runs per major basin. Validation: RMSE against held-out runs by basin and event magnitude. Out-of-support detector by basin / antecedent state. Fallback is the Fathom-baseline scaling.

**Acceptance criteria.**

- Surrogate RMSE per basin within tolerance documented in `gucm/ml_governance/registry`.
- Smoke catalog Poisson-rate diagnostic by climate region matches GloFAS observed rate within 95% CI.

### Phase 3d — Wildfire

**Goal.** Ignition + spread hazard conditioned on ERA5 FWI components and ERA5-Land soil moisture, with Rothermel (1972) spread physics constraining footprint generation.

**Per-stage notes.**

- **02.** ERA5 feature view: FWI components (FFMC, DMC, DC, ISI, BUI, FWI per Van Wagner 1987), MODIS NDVI anomaly, PDSI from ERA5-Land soil moisture.
- **08.** Historical event catalog from MTBS (Eidenshink et al. 2007) for CONUS and GFED v4 (van der Werf et al. 2017) globally.
- **13.** Synthetic ignition Poisson rate from the GBT; per-ignition Rothermel spread on ERA5 wind and slope grids; sparse perimeter rasterized to grid.
- **Layer 4 ML — ignition-frequency GBT.** Trained on MTBS + GFED with ERA5 FWI features. Geographic CV across Australia, southern Europe, Canada. Fallback is FWI climatological base rate.

**Acceptance criteria.**

- Ignition GBT BSS exceeds FWI base-rate baseline by ≥ 0.10.
- Spread footprint statistics match GFED burned-area distribution moments by region.

### Phase 3e — Drought and compound drought–heat

**Goal.** Three drought tiers (meteorological, agricultural, hydrological) plus a compound drought–heat joint exceedance model.

**Per-stage notes.**

- **02.** ERA5 feature view: SPI-3 / SPI-6 / SPI-12 (McKee et al. 1993), soil-water index, surface temperature anomaly.
- **08.** Drought "events" are continuous-state windows defined by SPI threshold crossings; the sparse event schema records onset, peak, decay rasters per window.
- **13.** Stochastic catalog samples from joint ERA5 distribution of (SPI, $T_{\max}$ anomaly) conditional on the climate state. Shared backbone with TC and SCS perils ensures the ENSO-forced co-variation is preserved.
- No Layer 4 ML in v1.0.

**Acceptance criteria.**

- Joint exceedance map at 100-yr RP for compound drought–heat reproduces published global hotspots (Zscheischler & Seneviratne 2017) qualitatively.
- Shared-backbone test: cross-correlation of (TC frequency anomaly, drought severity anomaly) in the simulated catalog matches the ERA5-historical analog correlation within ±0.1.

### Phase 3f — Coastal inundation (SLR + storm-surge convolution)

**Goal.** Long-horizon coastal inundation hazard combining probabilistic sea-level-rise projections (Kopp et al. 2014; IPCC AR6 Chapter 9) with the TC storm-surge stochastic catalog from Phase 3a.

**Per-stage notes.**

- **02.** SSP scenario SLR distributions per Kopp et al. (2014); ERA5 coastal wind/pressure for non-TC extratropical surge.
- **08.** Coastal flood "events" are joint (SLR sample, surge sample) occurrences integrated against tide.
- **13.** Convolution of SLR distribution with TC-surge stochastic distribution + extratropical-surge contribution; produces RP maps under SSP1-2.6 through SSP5-8.5.
- No Layer 4 ML in v1.0.

**Acceptance criteria.**

- SLR scenario coverage SSP1-2.6, SSP2-4.5, SSP3-7.0, SSP5-8.5 all produce RP maps.
- 100-yr RP shift under SSP2-4.5 at 2100 vs. 1995 matches IPCC AR6 Chapter 9 published shifts within ±20%.

---

## Phase 4 — Multi-peril stochastic catalog integration

**Goal.** Compose the per-peril stochastic catalogs into a single, climate-state-conditioned multi-peril catalog with the shared `(peril_id, event_id, year, rows, cols, vals, intensity_metric)` schema.

### Deliverables

- `stochastic/integrate.py` — orchestrates per-peril stochastic catalog generators, drawing each simulated year from a *single* climate-state sample (ENSO, AMO, PDO) and feeding that sample into every peril's frequency model. The shared sample is the mechanism by which physical inter-peril coherence is preserved.
- `stochastic/aggregate_diagnostics.py` — computes joint-occurrence statistics: years with TC + hail > X-yr RP, years with drought + wildfire > Y-yr RP, ENSO-stratified per-peril counts.
- `stochastic/store.py` — single-file (peril-partitioned) sparse storage of the integrated catalog with a documented checksum.
- A 1k-year smoke run, a 10k-year short run, and a 100k-year full run, each producing a manifest and convergence diagnostics.

### Acceptance criteria

- Joint co-occurrence frequencies in the simulated 100k catalog reproduce the ERA5 historical analog co-occurrence within tolerance bands documented in the manifest.
- Catalog passes the sparse-safety CI test.
- 100-yr RP per peril changes by less than 5% (per cell, p95) when going from 10k to 100k years (catalog convergence criterion from Mitchell-Wallace et al. 2017).
- A documented seed reproduces the catalog bit-for-bit.

### Risks

- **Climate-state index distribution drift.** Drawing climate states from the 1979–present ERA5 record assumes the future joint distribution is close to the historical joint distribution. **Mitigation:** Phase 5 SSP-perturbed catalogs explicitly relax this assumption.
- **Inter-peril dependence overfitting.** The shared backbone preserves *physical* dependence; if the per-peril frequency models implicitly double-count climate state (e.g. wildfire frequency conditioned on PDSI which is itself a function of ENSO), spurious dependence may appear. **Mitigation:** Phase 6 validation includes a partial-correlation analysis to detect double-counting.

---

## Phase 5 — Uncertainty quantification outer loop

**Goal.** Deliver propagation-traceable credible intervals on every per-peril RP map and on aggregate multi-peril catalog statistics, following the five-category framework in the manuscript.

### Deliverables

- `uq/outer_loop.py` — for each of $K$ outer-loop draws, samples (1) hazard-model structural choice, (2) ERA5 era-stratified observational bias factor, (3) frequency-model parameter posterior, (4) severity-model parameter posterior (or non-parametric bootstrap), (5) stochastic Monte Carlo sub-catalog. The inner simulation runs with the sampled parameters.
- `uq/category_registry.py` — per-peril metadata declaring how each of the five categories is sampled (Bayesian posterior, era-stratified perturbation, model-form discrete choice, non-parametric bootstrap, sub-catalog bootstrap).
- `uq/credible_intervals.py` — produces $(p_{05}, \text{median}, p_{95})$ rasters per peril and per RP year.

### Acceptance criteria

- Era-stratification uncertainty contribution to TC frequency posterior is quantified per basin.
- A pre-specified UQ stress test ($K = 200$, smoke-length inner loop) runs end-to-end with bounded memory.
- Per-peril credible interval widths at 100-yr RP are documented and published in the manuscript Results section.

### Risks

- **UQ outer loop runtime.** Five categories × $K$ draws × 100k inner-year catalog is computationally infeasible naively. **Mitigation:** Run UQ at 10k inner-year length; use sub-catalog bootstrap to extrapolate variance to 100k. Document this approximation explicitly in the manuscript.

---

## Phase 6 — Validation and benchmarks

**Goal.** Demonstrate that GUCM-H outputs behave correctly against historical observations, against companion-model outputs (where overlapping), and against published benchmark hazard estimates.

### Deliverables

- **Per-peril validation reports** (one per peril, in `docs/validation/`):
  - Hindcast reconstruction of major historical events (TC: Andrew, Katrina, Harvey, Maria, Idalia; flood: 2010 Pakistan; wildfire: 2020 California complex; drought: 2010 Russian heatwave) — model intensity vs. observed.
  - Distributional validation of stochastic catalogs (annual-maximum distribution, return-level diagnostics).
  - Geographic cross-validation skill scores for global ML extrapolation.
  - Sensitivity analysis: which inputs dominate output variance per peril, per cell.
- **Companion-model overlap test.** GUCM-H hail and TC RP maps over CONUS reproduce the companion-model RP maps within documented tolerances.
- **Catalog-convergence diagnostics.** Per-peril RP stability from 10k to 100k years (cell-level p95 of percentage change).
- **Inter-peril coherence test.** Years with simultaneous extreme events are at frequencies consistent with ERA5-historical analog co-occurrence.

### Acceptance criteria

- All per-peril validation reports merged.
- Companion-model overlap test green.
- Catalog convergence within tolerance.

### Risks

- **Hindcast cherry-picking.** Validating only on events where the model performs well biases the report. **Mitigation:** the hindcast event list is fixed before validation runs; failures are reported with the same prominence as successes.

---

## Phase 7 — Manuscript completion

**Goal.** Populate the placeholder Results sections of `docs/pnas_unified_multipleril_article.md` with real pipeline outputs, render figures, complete the AI-disclosure quantitative evidence section, and tag a release.

### Deliverables

- Results section populated for every peril (validation RMSE, RP medians, credible-interval widths, era-stratified contributions, ML governance tables).
- All ten suggested main figures rendered from `15_render_figures.py` outputs.
- All seven suggested tables populated.
- AI-assisted development quantitative evidence section filled in (commit count, defects resolved, tests added, methodological contributions, wall-clock time, API cost).
- Tagged release `v1.0.0` with archived Zenodo DOI.
- `CHANGELOG.md` entry summarizing the release.

### Acceptance criteria

- Manuscript merged to `main` with no `[To be inserted]` or `[placeholder]` markers in Results, Figures, or Tables.
- Release tag pushed; Zenodo DOI inserted into the Data and code availability section.

---

## ML governance gates (cross-cutting)

These gates apply to every Layer-4 ML component across all perils. They are enforced by `gucm/ml_governance/verify_governance.py` in CI.

| Gate | Check | Failure mode |
|---|---|---|
| Documented baseline | Baseline callable registered and evaluated on the same out-of-sample set. | CI fail if baseline missing. |
| Out-of-sample validation design | Temporal split (train ≤ 2010, val 2011+) for temporal models; geographic CV for global extrapolation models. | CI fail if validation spec not registered. |
| Pre-specified error tolerance | Tolerance threshold registered before training. | CI fail if threshold absent or set post-hoc. |
| Out-of-support detector | Mahalanobis-distance threshold (default) or peril-specific equivalent calibrated on the training set. | CI fail if detector missing. |
| Fallback rule | Fallback callable resolves to the baseline. | CI fail if fallback is `None` or a no-op. |

Components that exist as of this plan:

| Peril | Component | Baseline | Fallback |
|---|---|---|---|
| TC | Storm-surge surrogate | Resio & Irish (2015) analytical surge | Analytical surge |
| TC | Holland $B$/$R_{\max}$ PINN | Willoughby-Rahn (2004); Vickery-Wadhera (2008) | Deterministic regression |
| Hail | Global occurrence GBT | CAPE × shear threshold | Threshold baseline |
| Flood | LISFLOOD-FP surrogate | Fathom baseline scaling | Fathom-baseline scaling |
| Wildfire | Ignition GBT | FWI climatological base rate | Base-rate sampling |

Drought and coastal modules ship without Layer-4 ML in v1.0.

---

## Risk register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| ERA5 download throughput / quota exhaustion | Medium | High | `tenacity` retry; chunked requests; cache reuse; documented re-run protocol. |
| CDS API auth / cdsapi version skew | Medium | Medium | Pinned `cdsapi` version; environment-variable-driven credentials; CI smoke test against a tiny fixture region. |
| Sparse-schema CI false positives | High | Low | Whitelist context manager for legitimate bulk reads; documented in `_schema.py`. |
| Inter-peril dependence double-counting | Medium | Medium | Phase 6 partial-correlation diagnostic; conservative reporting in manuscript. |
| Global ML extrapolation OOD failure not caught by detector | Medium | High | Conservative tolerance thresholds; widened credible intervals in flagged regions; explicit limitation language in README and manuscript. |
| Compute budget for 100k-year UQ outer loop | High | Medium | Run UQ at 10k inner length; document approximation in manuscript. |
| Companion-model output drift over time | Low | Medium | Pin a specific companion-model release for ingest; document the version in `gucm/_config.COMPANION_VERSIONS`. |
| Earthquake scope creep | Medium | High | Scope is documented in three places (README, AGENTS.md, manuscript); PRs that add seismic content are auto-flagged for review. |
| Vulnerability / loss scope creep | Medium | High | The GUCM-H pipeline has **no** vulnerability stage; CI fails any commit that adds `14_build_vulnerability.py`, introduces an MDR or fragility curve, references a `damage_ratio` or `insured_loss` field in any peril module, or imports a vulnerability-related package (e.g. HAZUS-MH wrappers, Oasis kernel calls). The future-work pattern in the manuscript Discussion describes the external composition pattern; it is not a backlog item for v1.0. |

---

## Out-of-scope explicitly

These are excluded from the v1.0 plan and should not appear in Phase 0–7 work. The first three items are not deferred; they are **deliberately not part of this project**.

- **Exposure modeling.** Building inventories, OED-compliant portfolios, GEM Building Inventory composition, SSP-driven exposure-growth projections, agricultural and infrastructure exposure surfaces. Composed externally at portfolio time.
- **Vulnerability and fragility curves.** HAZUS-MH wind/flood curves, FCHLPM hurricane curves, GEM Vulnerability, JRC global flood damage curves, multi-hazard fragility, claims-calibrated MDR surfaces. Composed externally at portfolio time.
- **Financial loss analytics.** Ground-up loss, insured loss, deductibles, limits, occurrence/aggregate covers, treaty logic, retrocession, CAT-bond pricing, EP curves. Composed externally at portfolio time.
- Earthquake, tsunami, and volcanic hazard generation. (Composed at portfolio time via external seismic infrastructure.)
- Tornado-specific hazard (separate from the SCS module's hail focus).
- Lightning hazard.
- Real-time or operational forecasting.
- Catastrophe bond pricing or treaty optimization.

Each of these is a legitimate scientific or commercial activity but belongs in a downstream module or a separate repository. The boundary at which "physical hazard science" ends and "exposure / vulnerability / financial modeling" begins is treated as a **methodological commitment** in this project, not a logistical convenience: keeping the layers separate preserves auditability of the hazard chain in isolation, allows the same hazard outputs to be paired with multiple vulnerability hypotheses, and makes the distinction explicit rather than implicit.

### Future work — composition with exposure / vulnerability / financial layers

The intended downstream pattern (a v2.0 successor effort, not part of this plan):

1. The GUCM-H hazard module emits stochastic event catalogs and RP intensity surfaces in a stable, schema-versioned form.
2. A separately governed exposure module (OED-schema-compliant, with versioned inventories) ingests the GUCM-H grid spec.
3. A separately governed vulnerability layer (interpretable impact functions, claims-calibrated where data permits) maps GUCM-H hazard intensity to damage ratios.
4. A financial / treaty layer (OASIS-LMF compatible) applies policy conditions and reinsurance structures to vulnerability output.

The composition is a **successor project** with its own scientific governance and its own manuscript. This implementation plan does not include phases for it; the manuscript Discussion documents it as future work; and CI in this repository fails any commit that introduces vulnerability or financial-loss artifacts.

---

## Sequencing summary

```
v0.1.0  Phase 0 complete — repository scaffolding green in CI.
v0.2.0  Phase 1 complete — shared infrastructure usable; ERA5 cache populated.
v0.3.0  Phase 2 complete — six peril skeletons orchestratable in --dry-run.
v0.4.x  Phase 3 in progress — one minor version per peril completed at smoke length.
v0.5.0  Phase 4 complete — multi-peril stochastic catalog smoke run.
v0.6.0  Phase 5 complete — UQ outer loop integrated.
v0.7.0  Phase 6 complete — validation reports merged.
v1.0.0  Phase 7 complete — manuscript Results populated; release tagged; Zenodo DOI archived.
```

The plan is not a deadline — it is a dependency map. Phase boundaries are quality gates, not calendar gates.

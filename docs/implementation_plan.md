# GUCM-H Implementation Plan

> **Status.** Living document. Every phase below has acceptance criteria; do not advance to the next phase until those criteria are met. The plan is owned by the maintainer; contributions attributed to **theonlymuffinbot** follow the rules in [`AGENTS.md`](../AGENTS.md). Active development is on branch **`v0.0.1`**. Scope decisions documented in the [`README.md`](../README.md) and the manuscript are inputs to this plan, not negotiable inside it.

This document translates the four-layer hazard architecture and six-peril scope of the GUCM-H from the manuscript into a phase-by-phase, dependency-aware build-out plan. It is structured so that each phase produces a tagged, testable artifact before the next phase begins.

> **Pipeline template note (important).** This repository follows the **15-stage pipeline template** established in the companion CONUS hail and US hurricane proof-of-concept models. The GUCM-H is **hazard-only**: there is **no vulnerability or financial-loss stage**. In this repo, **stage 14 is reserved for governed Layer-4 ML training/validation (optional)**, and **stage 15 is reserved for hazard diagnostics only** (return-period maps, calibration plots, convergence checks). Any contribution that introduces a vulnerability stage (e.g. `14_build_vulnerability.py`), damage ratios, or loss numbers is out of scope and should be rejected.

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
- **Earthquake / tsunami / volcanic eruption are out of scope.** No phase below adds them and no future phase in this repository is intended to add them. They are not driven by atmospheric state and cannot share the ERA5 conditioning backbone that defines the GUCM-H architecture; seismic risk is composed externally at portfolio time using dedicated open seismic tools.
- **Companion model patterns are the template.** The 15-stage pipeline structure, sparse event schema, and `_config.py` / `_logging.py` / `_io.py` share-library pattern come from [`us-hail-cat-model`](https://github.com/cmelhauser/us-hail-cat-model) and [`us-hurricane-cat-model`](https://github.com/cmelhauser/us-hurricane-cat-model). Adapt; do not reinvent.
- **Smoke before full.** Every catalog or simulation step runs at a 1,000-year smoke length and passes its diagnostics before the 100,000-year production length is generated.
- **Production-quality engineering and PhD-quality science are required.** Every addition to this repository (code, tests, and docs) must meet both standards:
  - **Production-quality engineering**: deterministic runs for fixed seeds, typed interfaces where practical, clear docstrings, offline-by-default unit/contract tests, CI-gated lint/format/type/test, and explicit versioning for any interface/schema changes.
  - **PhD-quality science**: explicit assumptions, citations for scientific claims, a pre-specified validation design for any new model component, quantified uncertainty where applicable, and audit-ready provenance manifests that allow reproduction and root-cause analysis of output changes.

---

## 1A. Pipeline contract (future-proofing for new perils and new science)

This section defines the **software contract** that makes the 15-stage pipeline template extensible. The contract is intended to allow:

- adding a new peril module without changing the orchestrator,
- changing science within a peril without breaking previously published catalogs,
- adding new climate-conditioning indices, scenarios, or grids as **versioned interfaces**,
- enforcing the hazard-only boundary (no exposure, vulnerability, or financial loss) in CI.

### 1A.1 Stable interfaces (must remain backward compatible within a major version)

**1) Peril registry.** A single registry defines what “peril” means in this repo.

- `gucm/perils/registry.py` (planned): `PerilSpec` entries with:
  - `peril_key` (string, stable) and `peril_id` (int, stable within major version)
  - `intensity_metric` (e.g. `"m/s"`, `"mm"`, `"m"`, `"FRP"`, `"SPI"`, `"mm_SLR"`)
  - stage availability (which stages are no-ops vs implemented)
  - validation datasets declared as **validation-only** (never used as hazard input)

**2) Stage interface.** Every stage script implements a uniform entry point and emits a manifest.

- File convention: `perils/<peril_key>/<NN>_<stage_name>.py` where `NN` is 2-digit.
- Required: `main(args) -> None`, where `args` is produced by the orchestrator and includes:
  - `run_id`, `peril_key`, `stage`, `n_years`, `dry_run`, `validate`, `skip_ml`
  - canonical input/output directories for that stage
  - a random seed (derived deterministically from `RNG_SEED` + `run_id` + `peril_key` + `stage`)
- Required side effects: write a provenance manifest, even for no-op stages.

**3) Artifact store layout.** All outputs live under a run directory with a stable structure.

- `runs/<run_id>/<peril_key>/<NN>_<stage_name>/`
  - `manifest.json` (or `manifest.yaml`) is always present
  - stage outputs have deterministic filenames and include checksums in the manifest
- `runs/<run_id>/stochastic/` for integrated multi-peril catalogs
- `runs/<run_id>/uq/` for outer-loop outputs

**4) Schema versions are explicit.**

- Sparse events and integrated catalogs include a `schema_version` string (e.g. `"1.0"`) in:
  - the manifest,
  - the top-level catalog metadata,
  - and/or the output file header (if a container format supports it).
- Any schema-incompatible change increments `schema_version` and triggers a major-version bump.

**5) Climate-state contract (strong NWP → peril link).** Every simulated year (and, where relevant, every simulated season) must be conditioned on an explicit, versioned climate state derived from the shared NWP/reanalysis backbone. This is the architectural mechanism that makes the GUCM-H “unified” across perils.

- `gucm/climate_state/state.py` (planned): `ClimateState` dataclass (versioned) containing:
  - canonical indices (e.g. ENSO-3.4, AMO, PDO, NAO as configured in `gucm/_config.py`)
  - optional basin/region-conditioned fields (e.g. basin SST anomaly) where the peril needs it
  - the time window definition (`year`, optional `season`, and any averaging convention)
  - a `source` descriptor (ERA5 / CMIP6 perturbation) and a `checksum` reference to the feature cache snapshot used
- `gucm/climate_state/sampler.py` (planned): deterministic sampling of climate states for stochastic catalogs:
  - **historical mode**: draw from the ERA5-era joint distribution of indices
  - **scenario mode**: draw from an SSP-perturbed index distribution or apply a documented perturbation mapping
- **Contract requirement:** Stage 13 (stochastic catalog generation) for every peril must accept a `ClimateState` object (or its serialized representation) and record it in the provenance manifest for every simulated year. If a peril’s frequency model does not depend on `ClimateState`, the manifest must explicitly state that (and why) and the peril must still consume the shared climate state to preserve multi-peril synchronization.

This contract prevents a subtle but common failure mode: building perils that “use ERA5 somewhere” but do not share a single climate-state draw per simulated year, thereby silently breaking inter-peril dependence.

### 1A.2 Extensibility points (how new models get added safely)

**Add a new peril module** (e.g., later: lightning, tornado, heatwave) by adding a new `perils/<new_key>/` directory that follows the stage template and a new `PerilSpec` registry entry. The orchestrator should not require code changes.

> **Explicit exclusion (non-negotiable).** This extensibility mechanism is for **meteorological / hydrological / climate-conditioned** perils only. It must not be used to add earthquake, tsunami, or volcanic eruption modules inside this repository.

**Add a new sub-peril / component** within an existing peril (e.g., TC rainfall) by:

- assigning a new `peril_key` (e.g. `tc_rain`) if it needs a distinct intensity metric and catalog stream, or
- keeping it internal to the peril module if it is purely diagnostic and does not emit events.

**Add a new grid** (future major version) by registering it in `gucm/_config.py` and re-running the full catalog. Grids are never swapped silently.

**Add new climate-state indices or scenarios** (ENSO variants, SSP conditioning) by extending:

- `gucm/climate_state/indices.py` (planned): computes indices from ERA5/CMIP6
- `gucm/climate_state/scenarios.py` (planned): declares scenario perturbations

All such additions must be versioned and recorded in manifests so catalogs remain interpretable.

### 1A.4 Stage responsibilities (minimal contract per stage number)

The 15-stage template is intentionally uniform across perils so the orchestrator, storage layout, and CI gates are generic. Not every peril must do “real work” in every stage, but every stage must emit a manifest.

- **01 — Hazard inputs**: download/ingest primary hazard inputs (e.g. HURDAT2, IBTrACS, MTBS, GFED, Fathom) and emit checksums + quality flags.
- **02 — NWP feature view**: build or reference the peril’s ERA5/ERA5-Land feature view from the shared cache, recording cache checksums.
- **03 — Validation-only**: download/ingest validation observations (ASOS, gauges, station data). Must be flagged `validation_only=true` in the manifest.
- **04 — Process inputs**: cleaning, harmonization, regridding of non-NWP hazard inputs; definition of event objects/metadata.
- **05 — Footprints (Layer 3 baseline)**: first-order parametric footprint construction (must exist before any ML refinement).
- **06 — Calibration**: calibrate baseline parameters using validation sets without fitting the hazard surface directly to validation observations (calibration is parameter-level, not “train to stations”).
- **07 — Climatology**: compute baseline climatologies and intermediate diagnostics used downstream (e.g. regional thresholds).
- **08 — Historical event catalog**: write sparse historical events under the canonical schema; record thresholds and definitions.
- **09 — Regional frequency/severity fitting**: EVT and/or regional distribution fitting; record fit diagnostics and priors.
- **10 — Smoothing / spatial generalization**: spatial smoothing of distribution parameters where required (must be documented and reversible).
- **11 — Occurrence probabilities / frequency model**: define climate-conditioned rates; must explicitly reference `ClimateState` variables used.
- **11b — Ancillary topography (optional)**: only if a peril needs terrain/slope/land-cover derived covariates.
- **12 — Masking**: apply land/sea masks, domain restrictions, and reporting regions.
- **13 — Stochastic catalog generation (Layer 2 + Layer 3)**: generate events using a **shared per-year `ClimateState` draw** and write sparse events; must remain sparse-safe.
- **14 — Governed ML (Layer 4, optional)**: train ML surrogates or residual correctors only with governance metadata (baseline, OOS design, tolerance, OOD detector, fallback). Must be skippable.
- **15 — Hazard diagnostics only**: render figures, RP surfaces, calibration plots, convergence diagnostics, and emit a manifest. No loss analytics.

### 1A.5 Stage output contracts (file formats, versioning, and compatibility)

The stage contracts above define *what* each stage does. This subsection defines *how outputs are serialized* so downstream stages, validation, and future extensions remain stable.

#### 1A.5.1 Canonical sparse event file (`event_peaks.npz`)

All event catalogs (historical and stochastic) must be stored in a sparse, append-friendly format. The canonical per-stage artifact is an NPZ file containing **one event table** (metadata) and **one sparse payload**.

- Filename (canonical): `event_peaks.npz`
- Required arrays/fields:
  - `schema_version` (scalar string)
  - `peril_key` (scalar string) and/or `peril_id` (scalar int)
  - `event_id` (int32[nevents])
  - `year` (int32[nevents]) — simulated year index (or actual year) but consistent within run
  - `rows` (int16[nnz]) / `cols` (int16[nnz]) / `vals` (float32[nnz])
  - `event_ptr` (int64[nevents+1]) — CSR-style pointer into `rows/cols/vals` so events are retrievable without scanning
  - `intensity_metric` (scalar string)
  - `grid_key` (scalar string, e.g. `"global_0p05_v1"`)
  - `climate_state_stream_id` (scalar string) for stochastic catalogs (required for stage 13 output; optional for historical)
- Required invariants:
  - `event_ptr[0] = 0`, `event_ptr[-1] = nnz`, and `event_ptr` is non-decreasing
  - For each event, `rows/cols` are within grid bounds; `vals` has no NaN/inf

Any change to field names or interpretation increments `schema_version`.

#### 1A.5.2 Regional model parameter tables (Stage 09–11)

Stage 09–11 outputs must be stored as **small, diffable tables**:

- Preferred format: `parquet` (small only) or `csv` (if schema is simple). Do not commit large tables to git.
- Required metadata:
  - `schema_version`
  - `peril_key`
  - `region_id` and region definition reference (hash)
  - distribution family and parameter names (e.g. GPD shape/scale; Poisson rate)
  - calibration window and data provenance references (checksums)

#### 1A.5.3 Return-period (RP) hazard surfaces (Stage 15)

Stage 15 outputs must be:

- GeoTIFFs for RP maps (one file per RP year, per peril, per metric):
  - deterministic compression settings and tags
  - embedded metadata: `schema_version`, `peril_key`, `intensity_metric`, `rp_year`, `grid_key`
- Optional: lightweight PNG previews for documentation (derived from GeoTIFFs).

#### 1A.5.4 Versioning and compatibility rules

- **Patch/minor version changes** may add new optional fields and new outputs but must not break readers.
- **Major version changes** are required if any of the following change:
  - grid definition (extent/resolution/indexing),
  - sparse event field semantics,
  - climate-state sampling semantics,
  - `peril_id` assignments.

### 1A.6 ClimateState computation specification (reproducibility rules)

The `ClimateState` must be computed deterministically from the shared NWP/reanalysis backbone. The plan requires an explicit spec so that “ENSO34” or “basin SST anomaly” always means the same thing.

- **Temporal windows**: define canonical windows in `gucm/_config.py`:
  - annual (`Jan–Dec`) and peril-specific seasons where required (e.g., TC season by basin; SCS season by hemisphere)
  - all windows must be recorded in manifests
- **Spatial aggregation**:
  - basin/region masks used for aggregation must be versioned and referenced by checksum
  - aggregation operators (mean, percentile, threshold exceedance count) must be declared per field
- **Index provenance**:
  - ENSO34/AMO/PDO/NAO calculation method must be declared (dataset inputs, filtering, normalization) and versioned
  - if an index is imported from an external published index time series, that source must be checksummed and pinned
- **Scenario perturbations**:
  - scenario mode must apply a versioned mapping from historical indices/features to perturbed distributions (no ad-hoc shifts)
  - the mapping parameters must be recorded in the top-level run manifest

### 1A.7 Scenario plumbing contract (end-to-end)

Scenario conditioning must flow through the same interfaces as historical runs:

- A scenario run is defined by `(scenario_key, horizon_year, warming_level_or_ssp)` recorded in the top-level run manifest.
- `gucm/climate_state/scenarios.py` owns scenario definitions and perturbation mappings.
- Stage 13 manifests must record:
  - `catalog.climate_state_sampler.mode = "scenario"`
  - scenario identifiers and parameters
- All perils must consume the same scenario-conditioned `ClimateState` stream per simulated year (synchronized).

This contract ensures “scenario conditioning” cannot be applied in one peril but not another, and cannot drift silently between perils.

### 1A.3 CI enforcement (future-proofing by preventing scope creep)

CI should fail commits that violate the hazard-only boundary or reproducibility rules:

- any new file matching `**/14_build_vulnerability.py`,
- any reference to output fields like `damage_ratio`, `ground_up_loss`, `insured_loss`,
- any dependency import that clearly indicates vulnerability/loss tooling (e.g. Oasis kernel calls),
- any stage that reads validation observations and writes hazard outputs without an explicit “validation-only” guard,
- any stochastic loop that materializes a dense `(n_events, n_rows, n_cols)` array above the configured ceiling.

CI should also fail commits that violate the **output contracts** (format drift):

- `tests/test_sparse_npz_contract.py` validates that any produced `event_peaks.npz` contains the required fields (`schema_version`, `peril_key`/`peril_id`, `event_id`, `year`, `rows`, `cols`, `vals`, `event_ptr`, `intensity_metric`, `grid_key`) and that invariants hold (`event_ptr` monotone, bounds checks, dtype checks, no NaN/inf in `vals`).
- `tests/test_sparse_npz_roundtrip.py` validates a write→read roundtrip preserves byte-level equality for a synthetic sparse catalog fixture (within dtype constraints), ensuring deterministic serialization.
- `tests/test_rp_geotiff_metadata.py` validates that Stage 15 RP GeoTIFF outputs (when present) include required metadata tags: `schema_version`, `peril_key`, `intensity_metric`, `rp_year`, `grid_key`, and that the geotransform matches the configured grid definition.

CI should also enforce **determinism and run provenance**:

- `tests/test_seed_determinism.py` asserts that for a fixed `(run_id, peril_key, stage, year)` the derived RNG seed is stable across runs and platforms (to the extent possible), and that stage 13 outputs for synthetic fixtures are bit-for-bit reproducible.
- `tests/test_run_manifest_required_fields.py` asserts a top-level `runs/<run_id>/manifest.json` contains git commit, schema versions, peril registry version, climate-state sampler parameters, and a list of executed stages/perils.
- `tests/test_timezone_utc.py` asserts manifests record timestamps in UTC and do not embed local timezone-dependent formatting.

---

## 2. Target end-state

When the plan completes, the repository delivers:

| # | Artifact | Description |
|---|----------|-------------|
| 1 | `gucm/` shared library | Constants registry, logging, I/O, sparse schema, ERA5 cache client, event-validation utilities. |
| 2 | Six peril hazard modules | TC, hail/SCS, flood, wildfire, drought, coastal — each a **15-stage hazard-only** Python pipeline producing calibrated historical catalogs, EVT models, stochastic catalogs, and hazard diagnostics. **Stage 14 is governed Layer-4 ML (optional), not vulnerability.** |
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
- `CHANGELOG.md` initialized (see current `[0.0.1]` entry on branch `v0.0.1`).
- `docs/README.md` documentation index listing every document under `docs/` with one-line descriptions.

#### Test/fixture policy (must be true from the first code PR)

- **No-network unit tests.** Unit and contract tests (schema, manifest, sparse NPZ, GeoTIFF metadata, orchestration logic) must run without network access and without downloading ERA5 or other datasets.
- **Synthetic fixtures only in git.** All committed fixtures must be synthetic and small (order-of-kilobytes to low-megabytes). Real data slices belong outside git and are referenced by manifest checksums.
- **Integration tests are opt-in.** Any test that requires real data downloads must be marked as an integration test and skipped by default in CI unless an explicit flag is set.

#### Integration-test data protocol (tight boundary; prevents accidental dataset commits)

This repo must support a small number of “real-data” integration tests for scientific sanity checks, but those tests must not compromise the **no datasets in git** rule.

- **All integration inputs live outside git** under a user-configurable directory (e.g. `GUCM_DATA_DIR=/path/to/gucm_data`).
- Integration tests may either:
  - download their own inputs into `GUCM_DATA_DIR` (never into the repo), or
  - use pre-existing files in `GUCM_DATA_DIR` whose checksums are verified.
- Integration tests must record the expected input checksums in a small committed text file (e.g. `tests/integration/EXPECTED_INPUT_CHECKSUMS.txt`) so results are reproducible without embedding data.
- Integration outputs must write only to `runs/` (gitignored) and must emit manifests with checksums.
- CI must not run integration downloads by default; integration CI is allowed only in a dedicated workflow with explicit permissions and caching rules.

### Acceptance criteria

- `pre-commit run --all-files` clean.
- `pytest -q` green on a placeholder test that asserts the package imports.
- CI green on `main` after the scaffolding PR.
- `python -c "import gucm; print(gucm.__version__)"` works.
- Contract tests for sparse schemas and manifests run in CI in offline mode (no downloads).
- Integration tests are present but skipped by default (e.g., `pytest -m integration` is the only way to run them).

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
    peril_id: int  # 0=TC_wind, 1=TC_surge, ...
    event_id: int
    year: int
    rows: np.ndarray  # int16
    cols: np.ndarray  # int16
    vals: np.ndarray  # float32
    intensity_metric: str  # "m/s", "mm", "m", "FRP", "SPI", "mm_SLR"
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

#### 1.7 Peril registry — `gucm/perils/registry.py`

A single source of truth for “what perils exist” and their stable interface.

- `PerilSpec` entries define:
  - `peril_key` (string, stable public identifier) and `peril_id` (int, stable within major version)
  - canonical `intensity_metric`
  - stage availability (which stages are required vs permissible no-ops)
  - declared validation datasets with `validation_only=true`
  - required `ClimateState` fields (names of indices/features that the peril’s frequency model depends on)

This registry is the mechanism that allows the orchestrator (`run_pipeline.py`) to remain generic as new meteorological/hydrological perils are added.

#### 1.8 Climate-state subsystem (strong NWP → peril link) — `gucm/climate_state/`

A versioned, manifest-recorded climate state derived from the shared ERA5/ERA5-Land backbone that every peril consumes during stochastic simulation.

- `state.py`: `ClimateState` dataclass with indices/features, averaging window semantics, `source` descriptor, and feature-cache checksum references.
- `indices.py`: index calculators (ENSO/AMO/PDO/NAO, etc.) from ERA5 feature cache (and, later, CMIP6).
- `sampler.py`: deterministic sampling of per-year (and optional seasonal) climate states for stochastic catalogs:
  - historical mode draws from ERA5-era joint distribution
  - scenario mode applies a versioned SSP perturbation mapping
- `scenarios.py`: scenario definitions and perturbation logic (kept explicit; no silent drift)

**Contract requirement:** every peril’s stage 13 consumes a shared per-year `ClimateState` draw (even if a given peril uses only a subset of fields) and records it in the manifest so integrated multi-peril catalogs preserve inter-peril dependence.

#### 1.9 Run / artifact store conventions — `gucm/_runs.py` (or `gucm/_paths.py`)

Centralize all filesystem conventions so stage scripts never invent ad-hoc paths.

- Canonical run root: `runs/<run_id>/`
- Per-peril stage root: `runs/<run_id>/<peril_key>/<NN>_<stage_name>/`
- Integrated outputs: `runs/<run_id>/stochastic/` and `runs/<run_id>/uq/`

Every stage writes a manifest with checksums to its stage root. A helper resolves these directories from `(run_id, peril_key, stage)`.

#### 1.10 Determinism, numeric stability, and performance budgets

The GUCM-H is a stochastic simulation engine. Reproducibility requires that runs be deterministic given a run configuration, within practical floating-point limits.

- **Seed derivation**:
  - a single base seed lives in `gucm/_config.py`
  - per-stage/per-year seeds are derived deterministically from `(base_seed, run_id, peril_key, stage, simulated_year_index)`
  - no stage may call `np.random.*` without an explicit RNG passed in
- **Floating-point determinism**:
  - exact bit-for-bit reproducibility is required for synthetic fixtures and smoke runs where computation is purely NumPy and deterministic I/O is used
  - for ML components, reproducibility is “functional determinism”: fixed seeds + pinned versions + saved model artifacts with checksums
- **Sparse memory budget**:
  - stochastic loops must not allocate dense global grids at catalog scale; any unavoidable dense reads (e.g. a full-year ERA5 field) must be isolated behind an explicit context manager and recorded in the manifest
- **Time budgets** (guidance, not gates):
  - 1k-year smoke catalogs per peril should complete on a workstation-scale machine
  - CI must never attempt a real 1k-year catalog on real data; only synthetic fixtures

### Acceptance criteria

- `gucm/_config.py` is the only file that defines the constants enumerated above (test).
- `gucm/_schema.SparseEvent` and `validate()` are used by every I/O function.
- `python -m gucm.era5_cache.download --variables sst --year 2020 --month 9` writes a deterministic checksum-stamped artifact and is skipped on rerun.
- `verify_governance.py` runs green when there are no ML models registered (vacuous), and fails when a synthetic test introduces an `@governed_ml`-decorated function with a missing baseline.
- A "no dense array" CI test passes on a synthetic stochastic-loop fixture.
- `gucm/perils/registry.py` defines the peril keys/IDs used by the orchestrator; `run_pipeline.py --peril all --dry-run` iterates over this registry (not a hard-coded list).
- `gucm/climate_state/state.py` and `sampler.py` produce a deterministic sequence of per-year `ClimateState` draws (seeded) and the manifest for any stage 13 run records the climate-state version and checksum references.
- A CI test fails if any stage 13 implementation does not accept a `ClimateState` (or its serialized form) as an input.
- Output-contract tests pass on synthetic fixtures:
  - `tests/test_sparse_npz_contract.py`
  - `tests/test_sparse_npz_roundtrip.py`
  - `tests/test_rp_geotiff_metadata.py` (when GeoTIFF support is enabled)
- Determinism/provenance tests pass on synthetic fixtures:
  - `tests/test_seed_determinism.py`
  - `tests/test_run_manifest_required_fields.py`
  - `tests/test_timezone_utc.py`

### Risks

- **ERA5 download throughput.** CDS API throttles aggressive concurrency. **Mitigation:** the download tool implements `tenacity` retry with exponential backoff and chunks requests by year × variable.
- **Coordinate convention drift.** Several ERA5 distributions vary in `lat` ordering and longitude convention. **Mitigation:** `extract.py` enforces canonical convention at the cache boundary; downstream code never has to choose.
- **Sparse-schema CI false positives.** Allocation-tracking can flag legitimate large-but-bounded allocations (e.g., reading a full-year ERA5 field). **Mitigation:** annotate intentional bulk reads with a context manager that whitelists them.

---

## Phase 2 — Per-peril module skeletons

**Goal.** Stand up the six peril module directory trees as runnable but empty **15-stage hazard-only** pipelines. Each peril produces an end-to-end `--dry-run` that validates orchestration without doing any science.

### Deliverables

#### 2.1 Per-peril directory pattern (hazard-only — 15 stages)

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

> **Hazard-only scope.** The companion CONUS hail and US hurricane pipelines reserved stage 14 for placeholder vulnerability-curve scaffolding. **The GUCM-H pipeline does not include vulnerability at any stage.** Stage 14 in the GUCM-H is reserved for governed Layer-4 ML training and governance validation (optional; skippable with `--skip-ml`). Stage 15 produces hazard-intensity diagnostics only — return-period maps, calibration scatter plots, and catalog-convergence diagnostics — never damage ratios, loss curves, or financial outputs. There is no `14_build_vulnerability.py` in this repository, and CI should fail any commit that introduces one.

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

**Tightening requirements (non-optional).**

- `run_pipeline.py` must iterate perils from `gucm/perils/registry.py` (no hard-coded list).
- `run_pipeline.py` must construct a deterministic, per-run `ClimateState` stream using `gucm/climate_state/sampler.py` and pass the appropriate `ClimateState` object to every stage 13 call.
- `run_pipeline.py` must write a top-level run manifest at `runs/<run_id>/manifest.json` that records:
  - code version (git commit), schema versions, and registry versions,
  - the climate-state sampling mode (historical vs scenario) and sampler parameters,
  - the set of perils and stages executed/skipped.
- `--dry-run` mode must still validate stage discovery and manifest writing, but it may use synthetic `ClimateState` draws (marked as such).

#### 2.3 Conftest and fixtures

`tests/conftest.py` provides:

- `load_stage(peril, stage)` — resolves a stage script.
- A synthetic-data fixture for each peril that exercises stages 01–15 in `--dry-run` mode without real data.

### Acceptance criteria

- `python run_pipeline.py --peril <P> --dry-run` for every `P` produces a manifest at every stage and exits 0.
- `tests/test_run_pipeline.py` covers `--only`, `--from`, `--skip`, `--peril all`, and `--dry-run` modes.
- Per-peril `_peril_config.py` files import from `gucm/_config.py` and define no shadowing constants.
- `tests/test_climate_state_plumbing.py` fails if stage 13 is executed without an explicit `ClimateState` (or serialized equivalent) being passed into the stage `main(args)` call.
- `tests/test_registry_driven_orchestration.py` fails if `run_pipeline.py --peril all` does not match the peril keys defined in `gucm/perils/registry.py`.

### Risks

- **Stage-numbering collisions across perils.** Some perils have a natural stage that does not map onto the 15-stage template (e.g. drought has no rupture-style event boundary). **Mitigation:** keep the 15-stage scaffold for orchestration uniformity; some stages emit a "no-op manifest" with a documented justification rather than skipping the script entirely.

---

## Phase 3 — Per-peril science pipelines

**Goal.** Build the science. Each phase 3 sub-phase produces a calibrated historical catalog, a fitted EVT/regional frequency model, and a smoke-length stochastic catalog with provenance manifests at every step. Each sub-phase is a standalone deliverable; perils can run in parallel after Phase 2.

The recommended order is: **TC → hail → flood → wildfire → drought → coastal**. TC and hail have CONUS proof-of-concept models to lift from; the remaining four are new builds and benefit from the patterns established by the first two.

### Phase 3 cross-cutting requirements (enforce the NWP/climate → peril link)

These requirements apply to **every peril** in Phase 3 and are designed to prevent a subtle failure mode: a peril pipeline that appears to “use ERA5” but does not actually condition event generation on the shared `ClimateState` and therefore breaks multi-peril dependence.

#### 3.X.1 Declare climate dependencies explicitly

Each peril must declare, in `gucm/perils/registry.py` (or peril config), a list of `ClimateState` fields it consumes in:

- **frequency / occurrence** (stage 11 + stage 13)
- **severity / footprint scaling** (stage 13, and where relevant stages 05–06)

If a peril consumes *no* climate-state fields for frequency, it must still consume the shared `ClimateState` for synchronization and explicitly justify why the frequency is climate-invariant in v1.0.

#### 3.X.2 Record climate dependencies in manifests

Every stage 13 manifest must record:

- `climate_state.schema_version`
- `climate_state.source` (historical vs scenario)
- the exact `ClimateState` fields used by that peril (names and values) for that year/season
- the feature-cache checksum references used to compute the climate state

##### 3.X.2a Required manifest schema for Stage 11 and Stage 13 (implementation contract)

To make the climate-conditioning linkage testable and uniform across perils, Stage 11 and Stage 13 must emit manifests with the following **required keys**. The manifest format can be JSON or YAML, but the keys and semantics must be consistent.

**Stage 11 (`11_build_occurrence_probs.py`) manifest must include:**

- `stage`: `"11"`
- `peril_key`: string
- `schema_version`: string (schema for any produced intermediate tables)
- `climate_dependencies`:
  - `frequency_fields`: list of `ClimateState` field names the frequency model uses (may be empty only with explicit justification)
  - `severity_fields`: list of `ClimateState` field names used later for severity/footprint scaling (may be empty)
  - `justification_if_empty`: string (required if `frequency_fields` is empty)
- `frequency_model`:
  - `family`: e.g. `"Poisson"`, `"Poisson-Gamma"`, `"neg_binomial"`, etc.
  - `conditioning_form`: short string describing how `ClimateState` enters (e.g. log-linear, GAM, lookup table)
  - `fit_window`: years used for calibration (e.g. `1979–2023`)
  - `regions`: list of region IDs if frequency is regionalized
- `inputs` and `outputs` with checksums (as per the global manifest conventions).

**Stage 13 (`13_generate_stochastic_catalog.py`) manifest must include:**

- `stage`: `"13"`
- `peril_key`: string
- `schema_version`: string (sparse event schema version)
- `catalog`:
  - `n_sim_years`: int
  - `seed`: int
  - `climate_state_stream_id`: string (identifier of the sampled climate-state stream for this run)
  - `climate_state_sampler`:
    - `mode`: `"historical"` or `"scenario"`
    - `params`: dict (must be stable + versioned)
- `climate_state`:
  - `schema_version`: string
  - `source`: `"ERA5"` or `"scenario_perturbed"` (or equivalent)
  - `feature_cache_checksums`: dict of named checksums used to compute indices/features
  - `years`: list of per-year entries, each with:
    - `year`: int (simulated year index or actual year label, but consistent)
    - `fields_used`: dict of `{field_name: value}` for the fields this peril used
    - `fields_all` (optional): dict of all fields present in `ClimateState` for debugging (may be omitted for size, but then `fields_used` is mandatory)
- `sparse_safety`:
  - `dense_allocations_max_bytes`: int
  - `dense_allocations_exceeded`: bool (must be false)
- `inputs` and `outputs` with checksums (as per the global manifest conventions).

These keys intentionally force every peril to (i) declare what climate variables are used, (ii) demonstrate they were actually consumed during catalog generation, and (iii) preserve cross-peril synchronization by tying every run to a single climate-state stream identifier.

#### 3.X.3 Prove the conditioning signal exists (diagnostics, not prose)

Stage 15 must render at least two diagnostics per peril demonstrating climate conditioning is active:

1. **Stratified event-rate diagnostic**: event counts (or occurrence probability) stratified by a relevant climate index bin (e.g. ENSO terciles).
2. **Sensitivity / elasticity diagnostic**: a simple partial dependence or finite-difference sensitivity of event rate (and, if applicable, severity) with respect to at least one `ClimateState` field.

These diagnostics do not need to prove physical truth globally in v1.0; they must prove the code path is wired and the conditioning is not accidentally ignored.

#### 3.X.4 CI checks to prevent silent de-conditioning

Add CI tests that fail if:

- a peril registry entry declares climate dependencies that are not referenced in stage 11/13 outputs (manifest mismatch), or
- stage 13 runs but the manifest omits the year’s `ClimateState`, or
- the integrated catalog run uses a different climate-state stream than the peril-only run (already required in Phase 4).

Add CI tests that validate the required manifest keys above:

- `tests/test_manifest_schema_stage11.py` validates Stage 11 manifests contain `climate_dependencies.frequency_fields` and `frequency_model` metadata.
- `tests/test_manifest_schema_stage13.py` validates Stage 13 manifests contain `catalog.climate_state_stream_id` and per-year `climate_state.years[*].fields_used`.

### Phase 3a — Tropical cyclone

**Goal.** Global TC wind, surge, and inland-flood hazard generation grounded in HURDAT2 / IBTrACS, parametrized by the Holland (1980/2010) vortex with Kaplan–DeMaria inland decay, and ERA5-conditioned for frequency.

**Reuse from companion model.** Lift HURDAT2 parsing, era-stratified track-quality assignment, Holland vortex implementation, Kaplan–DeMaria decay, and Bayesian hierarchical regional GPD code from `us-hurricane-cat-model`. Wrap in the GUCM-H sparse schema and global grid.

**Per-stage notes.**

- **ClimateState dependencies (must be explicit).**
  - Frequency: `ENSO34` (required), plus basin-aggregated SST anomaly and shear proxies (from the TC feature view).
  - Severity/footprint scaling: basin SST anomaly and shear (intensity evolution); any additional derived indices must be declared and recorded in manifests.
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

- **ClimateState dependencies (must be explicit).**
  - Frequency: seasonal `ENSO34` (required) at minimum; optionally add other indices only if they measurably improve OOS skill and are recorded in manifests.
  - Severity/footprint scaling: ingredient feature views derived from the shared ERA5 cache (CAPE/CIN/shear/freezing level) are the primary conditioning inputs; their aggregation window and normalization must be declared.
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

- **ClimateState dependencies (must be explicit).**
  - Frequency: `ENSO34` and (where used) blocking-index summary statistics for the simulated year/season.
  - Severity/footprint scaling: precipitation extremes and antecedent soil-water index summaries; aggregation window must be declared.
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

- **ClimateState dependencies (must be explicit).**
  - Frequency: indices and/or seasonal climate summaries used for ignition rates must be declared (default: `ENSO34` if used).
  - Severity/footprint scaling: FWI component summaries and soil-moisture deficit summaries; aggregation window must be declared.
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

- **ClimateState dependencies (must be explicit).**
  - Frequency: `ENSO34` (required) for co-variation synchronization with other perils; additional indices only if justified.
  - Severity/footprint scaling: joint (SPI, Tmax anomaly) state is the primary conditioning target and must be recorded per event window.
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

- **ClimateState dependencies (must be explicit).**
  - Frequency: `ClimateState` is consumed for synchronization; storm-surge frequency is inherited from TC module and must reference the same per-year `ClimateState` stream.
  - Severity/footprint scaling: scenario SLR draws + surge draw convolution; scenario identity and parameters must be recorded in manifests.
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

- `stochastic/integrate.py` — orchestrates per-peril stochastic catalog generators, drawing each simulated year from a **single shared `ClimateState` sample** and feeding that sample into every peril's frequency model and event generator. The shared sample is the mechanism by which physical inter-peril coherence is preserved. `integrate.py` must be a thin orchestrator: all climate-state sampling logic lives in `gucm/climate_state/sampler.py` so peril-level runs and integrated runs are guaranteed to use identical sampling semantics.
- `stochastic/aggregate_diagnostics.py` — computes joint-occurrence statistics: years with TC + hail > X-yr RP, years with drought + wildfire > Y-yr RP, ENSO-stratified per-peril counts.
- `stochastic/store.py` — single-file (peril-partitioned) sparse storage of the integrated catalog with a documented checksum.
- A 1k-year smoke run, a 10k-year short run, and a 100k-year full run, each producing a manifest and convergence diagnostics.

### Acceptance criteria

- Joint co-occurrence frequencies in the simulated 100k catalog reproduce the ERA5 historical analog co-occurrence within tolerance bands documented in the manifest.
- Catalog passes the sparse-safety CI test.
- 100-yr RP per peril changes by less than 5% (per cell, p95) when going from 10k to 100k years (catalog convergence criterion from Mitchell-Wallace et al. 2017).
- A documented seed reproduces the catalog bit-for-bit.
- A CI integration test asserts that the `ClimateState` stream used in the integrated multi-peril catalog is byte-for-byte identical to the stream produced when running a single peril in isolation for the same run parameters (guard against accidental duplication of climate sampling logic).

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
- theonlymuffinbot development quantitative evidence section filled in (commit count, defects resolved, tests added, methodological contributions, wall-clock time, API cost).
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
v0.0.1  Active development branch — Phases 0–2 scaffold present (shared gucm/,
        six peril skeletons, run_pipeline.py, offline CI). Package version 0.0.1.
v0.1.0  Phase 0 complete — repository scaffolding green in CI. (historical plan tag;
        folded into the v0.0.1 baseline.)
v0.2.0  Phase 1 complete — shared infrastructure usable; ERA5 cache populated.
        (historical plan tag; folded into the v0.0.1 baseline.)
v0.3.0  Phase 2 complete — six peril skeletons orchestratable in --dry-run.
        (historical plan tag; folded into the v0.0.1 baseline.)
v0.4.x  Phase 3 in progress — one minor version per peril completed at smoke length.
v0.5.0  Phase 4 complete — multi-peril stochastic catalog smoke run.
v0.6.0  Phase 5 complete — UQ outer loop integrated.
v0.7.0  Phase 6 complete — validation reports merged.
v1.0.0  Phase 7 complete — manuscript Results populated; release tagged; Zenodo DOI archived.
```

The plan is not a deadline — it is a dependency map. Phase boundaries are quality gates, not calendar gates.

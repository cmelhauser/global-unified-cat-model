# AGENTS.md — Global Unified Catastrophe Model

Operating guide for **humans and the AI collaborator theonlymuffinbot** working in this repository. Read this in full before editing science docs or adding code.

**Development branch:** do all new work on **`v0.0.1`** (package version `0.0.1`). See [`CONTRIBUTING.md`](CONTRIBUTING.md).

---

## What this repo is

- **Purpose.** Scientific design and (incrementally) implementation of the **Global Unified Catastrophe Hazard Module (GUCM-H)** — an open, auditable, reproducible NWP-reanalysis-driven multi-peril hazard generator aligned with (re)insurance and climate-risk use cases.
- **Core design idea.** **ERA5** (and **ERA5-Land**) as a **shared physical backbone** across perils, so multi-peril stochastic catalogs preserve **physically coherent inter-peril dependence** rather than independent peril-specific draws stitched together at portfolio time.
- **Architecture.** Four layers — (1) NWP feature extraction / climate conditioning; (2) constrained stochastic event generation; (3) parametric / first-order footprints; (4) **governed ML** only where baseline, out-of-sample validation, pre-specified tolerance, out-of-support detection, and fallback are all explicit.
- **Current code baseline.** Phase 0–2 scaffolding is present: shared `gucm/` library, six peril skeletons under `perils/`, registry-driven `run_pipeline.py`, and offline CI. Phase 3+ science pipelines are the next build-out.
- **Companion proof-of-concept models.** The CONUS hail model and US hurricane model in `github.com/cmelhauser/us-hail-cat-model` and `github.com/cmelhauser/us-hurricane-cat-model` establish the 15-stage pipeline pattern, sparse-event architecture, and theonlymuffinbot collaboration workflow that the GUCM-H extends to global scope. **Their patterns are the template** — do not reinvent them in this repo.

---

## Hard scope decisions (don't relitigate without owner sign-off)

1. **Earthquake / tsunami / volcanic eruption are out of scope.** They are not driven by atmospheric state and cannot share the ERA5 conditioning backbone. The earthquake literature review in `docs/Literature_and_methodology_review.md` Section 3 is preserved for completeness only — it is **not** a backlog item. If a portfolio user needs seismic hazard, the integration point is at the exposure/loss aggregation stage with an external module (GEM OpenQuake, USGS NSHM, ESRM20).
2. **The GUCM-H is purely a hazard module — no exposure, no vulnerability, no financial loss.** Exposure inventories (OED portfolios, GEM building inventory, OSM-derived inventories), vulnerability functions (HAZUS-MH curves, FCHLPM curves, GEM Vulnerability, JRC flood damage curves, fragility surfaces, MDR curves), and financial analytics (deductibles, limits, treaty structures, EP curves, CAT-bond pricing) are **out of scope**. The companion CONUS hail and US hurricane pipelines reserved a stage 14 slot for placeholder vulnerability scaffolding; the **GUCM-H pipeline does not have that stage** — stage 14 is repurposed for governed Layer-4 ML training. Any commit that introduces a `14_build_vulnerability.py`, an MDR or fragility curve, a `damage_ratio` or `insured_loss` field, or imports a vulnerability-related package fails CI. The composition pattern with external exposure / vulnerability / financial layers is documented as future work in the manuscript Discussion.
3. **0.05° grid is the v1.0 output resolution.** Any change in grid resolution is a version bump and a full rerun. Constants live in a single registry and are imported, never redefined inline.
4. **Sparse `(rows, cols, vals)` representation everywhere.** Dense `(n_events, n_rows, n_cols)` arrays are **never** materialized in stochastic simulation loops. CI enforces this.
5. **Open data only.** Every primary input (ERA5, HURDAT2, IBTrACS, MTBS, GFED, Fathom, GloFAS, MODIS, ASOS) must be publicly available without paywall or restriction.

---

## Canonical reading order

1. [`README.md`](README.md) — scope, limitations, repository layout.
2. **`AGENTS.md`** — this file.
3. [`docs/pnas_unified_multipleril_article.md`](docs/pnas_unified_multipleril_article.md) — full hazard-module design (PNAS-style draft).
4. [`docs/Literature_and_methodology_review.md`](docs/Literature_and_methodology_review.md) — literature review and methodology plan.
5. [`docs/implementation_plan.md`](docs/implementation_plan.md) — phase-by-phase build-out roadmap and per-phase acceptance criteria.

---

## Non-negotiable principles when editing or extending

These are governance rules, not style preferences. Violating them requires explicit owner sign-off and a CHANGELOG entry.

### Quality bar (mandatory)

- **Production-quality engineering.** Code and tests must be deterministic (seeded), readable, documented with meaningful docstrings, and gated by CI (lint/format/type/tests). Unit and contract tests must run offline; integration tests that touch real data are opt-in and must not pull datasets into git.
- **PhD-quality scientific standards.** Any scientific method change must be explicit about assumptions, provide citations for hazard-science claims, include a pre-specified validation design, and describe uncertainty treatment. Manifests are not optional; they are the audit trail.

### Science governance

- **Physics before statistics before ML.** For every peril and every hazard component, the modeling hierarchy is: simplest physically credible parametric/reduced-form model → statistical EVT methods where observations support them → ML only where a specific, narrow task has been validated against a physical or statistical baseline.
- **Every ML component has a documented baseline and a fallback.** No ML model ships unless: (i) a physical/statistical baseline is implemented and evaluated; (ii) it is validated on out-of-sample data with a pre-specified error tolerance; (iii) an out-of-support detector exists; (iv) a fallback rule routes out-of-support queries back to the baseline.
- **HURDAT2 / IBTrACS / MTBS / GFED / radar climatologies are *hazard inputs*; ASOS, gauges, and station observations are *validation only*.** Do not fit the hazard surface to validation observations directly.
- **Climate non-stationarity is a structural feature, not a caveat.** All event-frequency models are conditioned on the Layer 1 ERA5 climate state. SSP scenario perturbations adjust per-peril parameters using documented IPCC AR6 projection signals.

### Engineering governance

- **Sparse event representation `(rows, cols, vals)` end-to-end.** Avoid any dense-global materialization at catalog scale. CI tests fail if any dense array exceeding a configured memory threshold is constructed in the stochastic loop.
- **A single constants registry — `gucm/_config.py`.** All grid dimensions, physical constants, intensity-metric units, RP-year tuples, EVT thresholds, and inter-peril interface specs are defined once and imported. Never hard-code grid dimensions or thresholds in stage scripts.
- **Registry-driven pipeline orchestration.** The set of perils and their stable IDs/metrics are defined in `gucm/perils/registry.py`. The pipeline runner iterates this registry; it never hard-codes peril lists.
- **Shared `ClimateState` stream is mandatory.** Every stochastic-catalog stage consumes a per-year `ClimateState` draw produced from the shared ERA5/ERA5-Land backbone, recorded in manifests. This is the mechanism that preserves inter-peril dependence.
- **Shared ERA5 feature cache with versioned checksums.** Every peril module operates on identical NWP inputs for a given run. A cache mismatch aborts the run; it does not silently downgrade.
- **Provenance manifests at every pipeline stage.** What data entered, what quality flags were applied, what assumptions were active. The manifest is the audit trail and is not optional.
- **Output contracts are enforced.** Sparse event outputs (`event_peaks.npz`), Stage 11/13 manifests, and Stage 15 RP GeoTIFF metadata have explicit contracts in `docs/implementation_plan.md`; CI tests fail format drift.
- **Reproducibility is enforced in CI, not documented aspirationally.** Constants-registry import, sparse-schema compliance, ERA5 cache validation, and ML-governance metadata presence are checked on every commit.

### Documentation governance

- **Distinguish design intent from validated implementation.** When a method is not yet built, say so. When a result is a placeholder pending pipeline completion, say so.
- **Cite sources for hazard-science claims.** Every method assertion in the manuscript and the methodology review must trace back to a citation. Adding a method without a citation is a review-blocking issue.
- **Cross-references under `docs/` stay consistent.** Filenames don't change without updating every link.
- **Earthquake exclusion stays explicit.** Do not let editors quietly remove the earthquake exclusion language from the README, manuscript, or methodology review. It must be visible to readers in all three places.

### Security governance

- Treat external links and downloads as untrusted. Do not load untrusted serialized artifacts (e.g., pickle, joblib) from unknown sources.
- Do not commit large binary datasets (`.tif`, `.npy`, `.npz`, `.nc`, `.grib2`, `.parquet`, `.pkl`, `.csv`). Document acquisition separately.
- Secrets — including Copernicus CDS API keys — never enter the repository. Use environment variables and document the variable names in `docs/reproduce.md` (when added).

---

## How theonlymuffinbot should work in this repo

The GUCM-H is being built in a human–AI collaboration pattern: human scientific direction for all methodological decisions; **theonlymuffinbot** as the AI collaborator pseudonym for all AI work on this project. theonlymuffinbot's job is **mechanical implementation, literature synthesis, documentation editing, code review, test authoring, and cross-peril consistency checking** under explicit human scientific direction. The human owns all methodological decisions.

### Default workflow

1. **Read scope before editing.** README → this file → relevant `docs/` section → `docs/implementation_plan.md`. Skipping this step is the most common cause of out-of-scope work.
2. **Stay inside the four-layer architecture.** New ML components belong in Layer 4 with full governance metadata; new parametric models belong in Layer 3; environmental conditioning belongs in Layer 1. If a proposed change does not fit the layer model, surface that to the owner before implementing.
3. **Reuse companion-model patterns.** The 15-stage pipeline structure (`01_download_*` → `15_render_figures.py`), the `_config.py` / `_logging.py` / `_io.py` shared modules, and the sparse `event_peaks.npz` schema all come from the hail and hurricane repositories. Adapt; don't reinvent.
4. **Update tests and docs in the same change.** A method change without a documentation update or a test update is incomplete.
5. **Flag scope ambiguity early.** If a request appears to drift toward earthquake, exposure, vulnerability, or financial loss modeling, stop and confirm scope before continuing.

### Cross-peril consistency checks (run these mentally before opening a PR)

- Are all grid constants imported from `gucm/_config.py`? (No inline `NROWS = 520` style declarations.)
- Are intensity metrics in the schema units (m/s, mm, m, FRP, SPI, mm SLR) for the relevant peril?
- Is every new ML component tagged with the five governance fields (baseline, validation design, error tolerance, out-of-support detector, fallback)?
- Does the change preserve sparse `(rows, cols, vals)` representation, or does it introduce a dense intermediate?
- If it touches ERA5 ingestion, does it use the shared feature cache with the documented coordinate convention and unit conversion?

### Things to avoid

- **Silent scope expansion.** Adding earthquake, exposure, vulnerability, or loss modeling because it "seems related" is out of scope; stop and confirm.
- **Inventing citations.** If a claim needs a reference and one isn't readily available, flag it for the owner — do not fabricate.
- **Mock-driven tests for hazard-science claims.** Integration tests for hazard outputs run on real (small) data slices, not on mocks. The companion hurricane model's agent operating notes capture the prior reasoning here.
- **Removing limitations language.** The README, manuscript, and methodology review explicitly surface limitations (earthquake exclusion, ERA5 resolution, pre-satellite era, ML extrapolation). These stay visible.

---

## Quick reference — where to look for what

| If you need… | Look here |
|---|---|
| The high-level scientific argument | `docs/pnas_unified_multipleril_article.md` |
| Methodological provenance for a peril | `docs/Literature_and_methodology_review.md` Section 2 / 4 |
| Earthquake review (out of scope, kept for completeness) | `docs/Literature_and_methodology_review.md` Section 3 |
| Phase-by-phase build sequence | `docs/implementation_plan.md` |
| Companion CONUS hail / hurricane patterns | `github.com/cmelhauser/us-hail-cat-model`, `github.com/cmelhauser/us-hurricane-cat-model` |
| Branching and PR workflow (`v0.0.1`) | `CONTRIBUTING.md` |
| Limitations to surface to consumers | `README.md` (Limitations section) |
| AI collaborator pseudonym | **theonlymuffinbot** (all AI work on this project) |

# Global Unified Catastrophe Model (GUCM)
## Implementation Plan (Hybrid, Modular, CLIMADA-first)

This implementation plan is based on `Implementation_plan.md` from the source research folder and aligns with the GUCM methodology: a modular hazard–exposure–vulnerability–financial architecture, with **selective** (constrained) ML components added only after a validated baseline exists.

### Goals

- Produce a **working end-to-end baseline** catastrophe workflow for one peril (start with **tropical cyclone**) with clear validation checkpoints.
- Keep the system **modular and auditable**: hazard, exposure, vulnerability/impact functions, uncertainty, and (later) financial terms remain separable.
- Establish a repository structure that can scale to multi-peril, multi-region, and climate conditioning without refactoring core interfaces.

### Non-goals (initially)

- Building a full “vendor-grade” financial terms engine (policy/treaty netting) in v0.
- Supporting every peril in the literature review from day one.
- End-to-end black-box ML hazard generation.

---

## Repository layout (template-friendly)

- `docs/`
  - research notes, architecture decisions, validation notes
- `scripts/`
  - runnable workflows (event set → footprints → impact)
- `tests/`
  - unit + integration tests as modules appear

Recommended additions as implementation begins (not required for the template itself):

- `data/` (gitignored): raw inputs, processed datasets, cached intermediates
- `notebooks/` (optional): exploratory work
- `src/` (or `gucm/`): python package code (hazard/exposure/vulnerability modules)

---

## Phase 0 — Baseline setup and conventions

### Deliverables

- Python environment spec (e.g., `pyproject.toml`/`requirements.txt`) with a pinned CLIMADA version.
- Reproducibility conventions: seeds, deterministic run modes where possible, output versioning.
- A minimal “run pipeline” entry point under `scripts/` (even if it is a thin wrapper initially).

### Decisions to lock early

- Exposure schema: OED-compatible columns (at least lat/lon/value + class/occupancy hooks).
- Output artifacts: event loss table format, exceedance curve format, run metadata.
- Folder conventions for cached hazard footprints and centroids.

---

## Phase 1 — Install and verify CLIMADA

### Steps

- Create a fresh Python environment.
- Install CLIMADA and verify core imports.
- Run a known CLIMADA tutorial workflow to confirm the toolchain works.

### Acceptance criteria

- A small CLIMADA tutorial run completes without errors.
- Outputs saved locally with run metadata (timestamp, CLIMADA version, inputs summary).

---

## Phase 2 — Choose the first peril: Tropical Cyclone (TC)

TC is the recommended first peril because CLIMADA has mature hazard support and a well-documented end-to-end pattern: exposure → hazard → impact function → impact engine.

### Steps

- Define the first target region (e.g., US Gulf/Atlantic, Caribbean, or global coarse pass).
- Decide track source for baseline:
  - historical tracks (hindcast / replay), or
  - synthetic catalog (if available via CLIMADA workflow).

### Acceptance criteria

- You can generate a TC hazard object and compute at least one portfolio impact run end-to-end.

---

## Phase 3 — Build the exposure layer

### Steps

- Create or import exposure data with:
  - `latitude`, `longitude`
  - `value` (or replacement value proxy)
  - `impf_...` mapping fields required by CLIMADA impact functions
- If portfolio size is large, evaluate point vs raster exposure representations.

### Acceptance criteria

- Exposure dataset validates (no missing required fields; reasonable coordinate bounds).
- Exposure can be loaded and linked to impact functions without manual patching.

---

## Phase 4 — Build the hazard layer (TC)

### Steps

- Generate or ingest TC tracks.
- Create centroids aligned with exposure to keep computation tractable.
- Compute hazard intensity footprints (wind field baseline).

### Acceptance criteria

- Hazard computation completes in a reasonable time for a toy portfolio.
- Hazard intensities are plausible (sanity checks on max wind, spatial pattern, track alignment).

---

## Phase 5 — Add the impact function (baseline vulnerability)

### Steps

- Start with a CLIMADA-provided TC impact function (interpretable baseline).
- Map exposure classes to impact function IDs.

### Acceptance criteria

- Impact function is applied consistently across exposures.
- You can generate event losses and annual average impact without errors.

---

## Phase 6 — Compute the impact and persist outputs

### Steps

- Run the impact engine with exposure + hazard + impact function set.
- Persist:
  - event loss table
  - annual average loss / impact summary
  - exceedance curve
  - optional location-level impact matrix (if needed)

### Acceptance criteria

- Outputs are reproducible from the same inputs and seed.
- Outputs include run metadata sufficient to rerun and compare across revisions.

---

## Phase 7 — Validate the baseline (must happen before ML)

### Validation types (layered)

- **Event reconstruction**: compare modeled intensity/footprints against known events where possible.
- **Distributional checks**: sanity-check tail behavior and return period losses for the chosen portfolio.
- **Sensitivity checks**: identify which assumptions dominate loss variance (even if coarse initially).

### Acceptance criteria

- You can explain the loss drivers (hazard intensity vs vulnerability vs exposure).
- A small set of “known-bad” configuration changes produce expected directional effects (e.g., increasing vulnerability increases losses).

---

## Phase 8 — Add uncertainty & sensitivity analysis

### Steps

- Implement uncertainty categories at minimum:
  - hazard variability (catalog stochasticity)
  - vulnerability uncertainty (secondary uncertainty or parameter bands)
  - exposure uncertainty (where applicable)
- Add a first-pass sensitivity workflow (e.g., one-at-a-time or Morris-style screening).

### Acceptance criteria

- You can produce confidence intervals (or ranges) for at least one headline metric (AAL, 100-year OEP).
- You can rank top uncertainty contributors for the baseline.

---

## Phase 9 — Add the hybrid ML layer (one narrow task only)

Only after the baseline is validated should ML be introduced, and then only for constrained tasks with explicit benchmarks and fallback logic.

### Recommended first ML insertion points

- Local storm surge surrogate/emulator based on track/environment features (benchmark vs hydrodynamic truth data).
- Residual correction for vulnerability (claims-calibrated adjustment on top of interpretable baseline).
- Local downscaling/refinement where a high-fidelity reference exists.

### Governance rules (operational)

- Every ML component must have:
  - a baseline comparator
  - out-of-sample validation (out-of-time / out-of-region)
  - clear failure-mode detection (out-of-support checks)
  - fallback to non-ML baseline

### Acceptance criteria

- ML improves a catastrophe-relevant metric (not just generic RMSE), e.g., event ranking, tail loss calibration, spatial bias correction.
- ML behavior is stable under distribution shift tests (as far as data allows).

---

## Phase 10 — Climate conditioning / non-stationarity support

### Steps

- Introduce scenario-conditioning as perturbations to:
  - event frequency
  - intensity evolution conditioning variables
  - or hazard footprint modifiers
- Keep present-climate calibration and scenario logic separated in outputs.

### Acceptance criteria

- You can run “present climate” and “scenario-conditioned” catalogs through the same pipeline and compare deltas transparently.

---

## Phase 11 — Expand to additional perils (repeatable pattern)

After TC is stable, expand in a sequence that preserves modularity:

- Flood (layered: envelope → local refinement → surrogate emulation where justified)
- Severe convective storm/hail (ingredient proxies + calibration)
- Wildfire (staged conditioning + ignition/spread potential)
- Earthquake (OpenQuake integration or compatible hazard module, then shared exposure/vulnerability interfaces)

Acceptance criterion for each new peril:

- Same top-level interface: hazard object + shared exposure + impact function mapping → event loss table.

---

## Suggested build order (from the source plan)

1. Tropical cyclone baseline in CLIMADA.
2. Exposure standardization using OED-compatible fields.
3. Vulnerability calibration (where data allows).
4. Uncertainty and sensitivity analysis.
5. Add one surrogate ML module.
6. Expand to flood and compound hazards.

---

## Most important implementation rule

Keep the model modular: **physical hazard first**, **standardized exposure second**, **interpretable vulnerability third**, and **ML only as a validated helper layer**.


# Global Unified Catastrophe Model (GUCM)
## Implementation Plan (Hybrid, Modular, CLIMADA-first)

This implementation plan is based on the original source research folder implementation plan and aligns with the GUCM methodology: a modular hazard–exposure–vulnerability–financial architecture, with **selective** (constrained) ML components added only after a validated baseline exists.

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

---

## Detailed step-by-step CLIMADA guide (TC baseline + uncertainty workflow)

This section is a more operational “do-this-next” guide that complements the phase
roadmap above. It is aligned with CLIMADA’s tropical cyclone and uncertainty
workflows.[1][2][3]

### 1) Define the first use case

Start with one peril, one portfolio, and one benchmark region. Tropical cyclone
is the best first peril because CLIMADA has mature track-to-hazard tooling,
established impact-function workflows, and documented uncertainty analysis
around cyclone risk.[2][3][4]

Choose a small but meaningful portfolio, such as a city, coastal county, or
national subset, so you can validate the entire chain before scaling up.[5][1]

### 2) Set up the environment

Create a clean Python environment and install CLIMADA plus its dependencies. The
important thing is to keep the environment reproducible, because later you will
be versioning hazard inputs, impact functions, uncertainty settings, and
possibly surrogate models.[3][6][7]

A good implementation practice is to freeze the package versions once the
baseline run works, so later model changes are traceable rather than accidental.[8][3]

### 3) Prepare exposure data

Your exposure layer should contain at minimum latitude, longitude, value, and an
impact-function identifier such as `impf_TC` for tropical cyclone.[6][1]

If you are using a built environment portfolio, the exposure values should
reflect replacement value or another clearly defined financial basis, and the
schema should remain compatible with OED-style organization for location and
account data.[7][9]

Before any hazard calculation, validate the exposure file for missing
coordinates, duplicate records, impossible values, and inconsistent units.[3][7]

### 4) Define centroids carefully

In CLIMADA, centroids are the geographic points where hazard intensity is
evaluated, and they must align with the exposure points for efficient
computation.[1][2]

The documentation explicitly notes that computing wind speeds in many locations
for many tracks is costly, so centroids should be defined only where exposures
exist or where the hazard truly needs to be resolved.[10][1]

For a first run, the safest strategy is to create centroids directly from the
exposure coordinates so each exposure point maps cleanly to the nearest hazard
centroid.[10][1]

### 5) Load or generate tropical cyclone tracks

The next step is to obtain tropical cyclone tracks, typically from IBTrACS or
another curated historical track source, and load them into CLIMADA’s `TCTracks`
structure.[11][2]

This is the event-generation backbone of the model: tracks define where events
move, when they occur, and how they can be converted into wind intensity fields
at centroids.[12][2]

For a hybrid model, this is also the point where you can later inject
scenario-conditioned perturbations or stochastic track resampling, but the first
implementation should remain historical and transparent.[13][3]

### 6) Build the hazard object

Create a `TropCyclone` hazard from the track set and the centroid set. CLIMADA’s
documentation shows that `TropCyclone` inherits from the generic hazard class
and computes wind gusts at each centroid from track information.[2][10]

Use the default hazard-generation method first, because the purpose of the
baseline is to verify the full hazard pipeline, not to maximize sophistication
too early.[11][1]

Once the hazard object is created, run the internal checks to confirm that the
intensity matrix, event metadata, and centroid mapping are consistent.[1][10]

### 7) Build the impact function set

Define an impact function that maps tropical cyclone wind intensity to damage
ratio. CLIMADA commonly uses an impact function set, and its documentation
emphasizes that the `impf_TC` field in exposure tells the engine which TC impact
function to apply.[14][6]

For the first implementation, use a simple monotonic wind-damage curve that
rises from no damage at low winds to full damage at extreme winds, with
parameters chosen to be physically reasonable and easy to inspect.[4][15]

If you have regional damage data, calibrate separate impact functions by
geography instead of using a single global curve, because the literature shows
that regional calibration materially improves tropical cyclone loss estimates.[4]

### 8) Run the impact calculation

At this stage, you combine exposure, hazard, and impact functions in CLIMADA’s
impact engine.[16][1]

This is the core loss-generation step: CLIMADA matches exposure points to
centroids, applies the hazard intensity at those centroids, transforms intensity
to damage ratio through the impact function, and computes event-level and
aggregate loss outputs.[16][1]

If the exposure points were used to define the centroids, the mapping is
straightforward and computationally efficient because it becomes close to a
one-to-one correspondence.[1]

### 9) Inspect the outputs

Do not stop at a single annual average loss number. Inspect event-level losses,
location-level losses, the hazard footprint, and the exceedance curve.[3][16]

This is where you check whether the model is behaving physically: strongest
storms should create the largest losses, losses should concentrate in exposed
areas, and the tail of the loss distribution should be plausible relative to
the portfolio and region.[8][3]

If the model produces strange results, the most common causes are exposure
misalignment, centroid mismatch, a poorly calibrated impact function, or a
track set that does not match the intended basin.[4][1]

### 10) Validate against benchmark events

After the baseline works, compare output against observed storms or a reference
dataset. CLIMADA’s literature and uncertainty workflow emphasize that model
validation should be part of the workflow, not a separate afterthought.[17][3]

For tropical cyclone, check whether the model reproduces known loss rankings,
spatial damage patterns, and approximate severity for major historical events.[3][4]

If regional data are available, validate region by region rather than only
globally, because one universal impact curve can mask large biases across
basins.[4]

### 11) Add uncertainty analysis

Once the deterministic pipeline is stable, use CLIMADA’s uncertainty and
sensitivity tooling to sample uncertain inputs such as hazard intensity,
vulnerability parameters, or exposure value.[18][3]

The CLIMADA unsequa workflow is designed for exactly this purpose: define
uncertain inputs, generate samples, compute outputs, analyze distributions, and
then compute sensitivity indices.[19][3]

This repository provides a first-pass TC implementation in `scripts/05_uncertainty.py`
(backed by `gucm/uncertainty.py`): portfolio value scaling and uncertain TC
sigmoid `v_half` via `CalcImpact`, with Morris/Sobol-style sampling paired to sample count.
End-to-end exposure→hazard→impact→validation for TC is additionally wired as `scripts/run_pipeline.py`
via `gucm/pipeline_baseline.py` and the `gucm.hazard.registry` indirection for hazard construction.

This step is essential because a scientifically defensible catastrophe model
must report not just point estimates but the range of plausible outcomes and the
drivers of that range.[20][3]

### 12) Insert the hybrid ML layer

Only after the physical baseline and uncertainty workflow are working should you
introduce ML. The literature is clear that ML is best used as a surrogate,
emulator, or residual corrector, not as an unconstrained replacement for the
whole hazard chain.[21][22]

The most defensible early use cases are local surge refinement, flood-depth
correction, or vulnerability residual calibration, because those are narrow
enough to benchmark and broad enough to yield computational savings.[23][24]

Keep the ML model simple first, such as gradient-boosted trees or a small
feed-forward network, and require it to outperform a transparent baseline before
it is used operationally.[25][21]

### 13) Add climate conditioning

If you want future-risk capability, do not rebuild the whole model from scratch.
Instead, condition the event generation or hazard intensity on climate or
scenario variables and then rerun the same architecture.[26][13]

This is consistent with the climate-risk literature, which increasingly treats
changing extremes as a scenario and conditioning problem rather than a static
extrapolation problem.[27][13]

The core idea is that the architecture stays the same while the event
distribution or hazard parameters are perturbed for different climate states.[13][3]

### 14) Expand to other perils

After tropical cyclone is validated, the same workflow can be extended to flood,
convective storm, wildfire, or other hazards.[28][27]

The pattern remains the same: define the event generator, build the hazard
footprint, map to exposure, apply vulnerability, compute loss, then validate and
quantify uncertainty.[29][3]

The main difference by peril is which physical proxy or surrogate is most
appropriate in the hazard layer.[21][28]

### 15) Operationalize the workflow

Once the model works end to end, create a repeatable runbook. That runbook
should describe input data requirements, preprocessing steps, quality checks,
versioning rules, model calibration steps, validation tests, and the criteria
for accepting a new release.[7][8]

At that point, the model is no longer just a research prototype; it becomes a
controlled scientific workflow that can be rerun, audited, and improved
systematically.[8][3]

### Practical implementation order

1. Install CLIMADA and verify imports.[15][6]
2. Load exposure data and validate it.[9][1]
3. Create exposure-aligned centroids.[10][1]
4. Load tropical cyclone tracks.[2][11]
5. Build the TropCyclone hazard.[2][10]
6. Define the impact function set.[14][4]
7. Run the impact engine.[16][1]
8. Validate outputs against benchmarks.[3][4]
9. Add uncertainty analysis.[17][3]
10. Insert one ML surrogate at a time.[23][21]
11. Add climate conditioning.[26][13]
12. Scale to additional perils.[27][29]

### Guiding principle

Do not optimize for sophistication first. Optimize for a chain that is
scientifically defensible, traceable, and stable, then use ML only where it is
demonstrably helpful. That is the implementation pattern most consistent with
CLIMADA and the hybrid weather-and-climate modelling literature.[29][17][21][3]

### Sources

[1] END-TO-END IMPACT CALCULATION - CLIMADA! https://climada-python.readthedocs.io/en/latest/user-guide/climada_engine_Impact.html  
[2] Hazard: Tropical cyclones - CLIMADA! - Read the Docs https://climada-python.readthedocs.io/en/latest/user-guide/climada_hazard_TropCyclone.html  
[3] an implementation in CLIMADA v.3.1.0 https://gmd.copernicus.org/articles/15/7177/2022/gmd-15-7177-2022.pdf  
[4] Regional tropical cyclone impact functions for globally consistent risk assessments https://nhess.copernicus.org/articles/21/393/2021/nhess-21-393-2021.pdf  
[5] Risk & Uncertainty Assessment of a region facing hurricanes https://ethz.ch/content/dam/ethz/special-interest/usys/iac/iac-dam/documents/edu/courses/climate_risk/FS2020/climada_exercise2/CLIMADA_FS2020.pdf  
[6] CLIMADA overview - Read the Docs https://climada-python.readthedocs.io/en/latest/user-guide/1_main_climada.html  
[7] The Open Data Transformation Framework - User guide https://oasislmf.github.io/OpenDataTransform/  
[8] Catastrophe Model Evaluation: Best Practice https://content.actuaries.asn.au/resources/resource-ce6yyqn64sx3-786882053-16075  
[9] OED - Open Exposure Data https://oasislmf.github.io/sections/OED.html  
[10] Hazard: Tropical cyclones — climada 2.1.1 documentation https://climada-python.readthedocs.io/en/v2.1.1/tutorial/climada_hazard_TropCyclone.html  
[11] climada.hazard package - Read the Docs https://climada-python.readthedocs.io/en/v1.2.5/climada/climada.hazard.html  
[12] a global weather and climate risk assessment platform https://gmd.copernicus.org/preprints/gmd-2018-338/gmd-2018-338-manuscript-version4.pdf  
[13] Chapter 11: Weather and Climate Extreme Events in a ... https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-11/  
[14] Impact Functions — CLIMADA 6.1.0 documentation https://climada-python.readthedocs.io/en/stable/user-guide/climada_entity_ImpactFuncSet.html  
[15] 10 minutes CLIMADA https://climada-python.readthedocs.io/en/latest/user-guide/0_10min_climada.html  
[16] END-TO-END IMPACT CALCULATION - CLIMADA! https://climada-python.readthedocs.io/en/stable/tutorial/climada_engine_Impact.html  
[17] an implementation in CLIMADA v.3.1.0 - GMD https://gmd.copernicus.org/articles/15/7177/2022/  
[18] an implementation in CLIMADA v.3.1.0 https://gmd.copernicus.org/preprints/gmd-2021-437/gmd-2021-437.pdf  
[19] an implementation in CLIMADA v.3.1.0 https://www.research-collection.ethz.ch/entities/publication/d54f4077-5249-466a-beac-ba2c88f6002d  
[20] Sources, Nature, and Impact of Uncertainties on ... https://www.iitk.ac.in/nicee/wcee/article/13_1635.pdf  
[21] Machine learning for numerical weather and climate modelling https://gmd.copernicus.org/articles/16/6433/2023/  
[22] Surrogate modeling for the climate sciences dynamics with ... https://www.frontiersin.org/journals/applied-mathematics-and-statistics/articles/10.3389/fams.2023.1133226/full  
[23] Using surrogate modeling to predict storm surge on ... https://www.nature.com/articles/s44304-024-00032-9  
[24] Rapid prediction of peak storm surge from tropical cyclone ... https://vtechworks.lib.vt.edu/bitstream/10919/108051/2/VASG_C1PKNet__1st_revision_black_pdfa.pdf  
[25] Creating ML Surrogate For Computationally Expensive ... https://icme.stanford.edu/sites/g/files/sbiybj17116/files/media/file/icme_louyang_fmeng_1.pdf  
[26] Integrating climate model projections into environmental risk assessment: A probabilistic modeling approach https://academic.oup.com/ieam/article/20/2/367/7725138  
[27] Global multi-hazard risk assessment in a changing climate https://pmc.ncbi.nlm.nih.gov/articles/PMC11636830/  
[28] A novel integrated urban flood risk assessment approach based on one-two dimensional coupled hydrodynamic model and improved projection pursuit method. https://linkinghub.elsevier.com/retrieve/pii/S0301479724018966  
[29] a global weather and climate risk assessment platform https://gmd.copernicus.org/articles/12/3085/2019/  
[30] Cyclone generation Algorithm including a THERmodynamic module for Integrated National damage Assessment (CATHERINA 1.0) compatible with CMIP climate data https://gmd.copernicus.org/articles/15/8001/2022/gmd-15-8001-2022.pdf  
[31] Decreasing global tropical cyclone frequency in CMIP6 historical simulations https://pmc.ncbi.nlm.nih.gov/articles/PMC11225788/  
[32] Global expansion of tropical cyclone precipitation footprint https://pmc.ncbi.nlm.nih.gov/articles/PMC11156673/  
[33] Projected Future Changes in Tropical Cyclones Using the CMIP6 HighResMIP Multimodel Ensemble https://pmc.ncbi.nlm.nih.gov/articles/PMC7507130/  
[34] END-TO-END IMPACT CALCULATION - CLIMADA! https://climada-python.readthedocs.io/en/v2.1.1/tutorial/climada_engine_Impact.html  
[35] climada_hazard_emulator.ipynb https://github.com/CLIMADA-project/climada_petals/blob/main/doc/tutorial/climada_hazard_emulator.ipynb  
[36] Hazard: Tropical cyclones — climada 1.3.1-dev documentation https://climada-python.readthedocs.io/en/v1.3.1/tutorial/climada_hazard_TropCyclone.html  
[37] climada manual https://www.preventionweb.net/files/42020_42020climadamanual.pdf


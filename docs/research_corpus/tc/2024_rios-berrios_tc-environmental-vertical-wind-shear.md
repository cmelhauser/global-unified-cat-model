# Tropical-cyclone environmental vertical-wind-shear evidence

**Record type:** scientific-review evidence; research-only and unselected

**Peril:** tropical cyclone (TC)

**GUCM-H decision supported:** accepted [GF1](../../decisions/0007-gf1-global-variable-governance.md)
all-peril variable and physical-hypothesis governance. This card supplies a
source-agnostic TC environmental-conditioning boundary; it does not select a TC
source, feature, method, target, or validation route.

## Citation and access

Rios-Berrios, R., P. M. Finocchio, J. J. Alland, X. Chen, M. S. Fischer,
S. N. Stevenson, and D. Tao (2024), “A Review of the Interactions between
Tropical Cyclones and Environmental Vertical Wind Shear,” *Journal of the
Atmospheric Sciences*, 81(4), 713–741,
[doi:10.1175/JAS-D-23-0022.1](https://doi.org/10.1175/JAS-D-23-0022.1).
The [NOAA Institutional Repository record](https://repository.library.noaa.gov/view/noaa/60689)
provides the citation and a downloadable PDF.

**Open-access / reuse status:** the paper is openly readable through the NOAA
repository. The repository records rights as “Other”; do not infer a
redistribution licence from access. This paper is scientific evidence, not a
primary gridded input or data-access approval.

## Scope and evidence

- **Spatial/temporal domain:** a review of TC–environmental vertical-wind-shear
  research across basins and observing/modeling eras; it does not prescribe a
  global analysis grid, event catalogue, or fixed temporal window.
- **Quantities discussed:** deep-layer vertical-wind shear, winds at other
  vertical levels, environmental dry air, sea-surface temperature, TC
  structure, and intensity. The paper does not introduce a GUCM-H dataset;
  public availability, terms, lineage, native support, and revisions of any
  underlying product remain product-specific and unresolved.
- **Physical evidence:** the review finds that TC structure and intensity are
  strongly modulated by environmental shear, but the response also depends on
  wind structure/direction at other levels, dry-air location, sea-surface
  temperature, and coupled inner-core processes. Therefore, a single global
  scalar shear relationship is not an adequate universal TC hypothesis.

## GF1-governed proposed use

This evidence supports documenting an **environmental-circulation hypothesis
family** for basin-, season-, and lifecycle-aware TC research. A later record
may test whether a declared, source-agnostic environmental-shear description is
appropriate as shared context, process conditioning, or a diagnostic for a
specific TC question.

It requires that any future hypothesis declare:

1. the TC process being considered (for example, occurrence, evolution, or a
   named intensity-change question), rather than treating all TC quantities as
   one endpoint;
2. storm-relative spatial support, basin/season or circulation-regime stratum,
   temporal anchor, and an explicitly pre-specified lag/window;
3. the roles of co-varying thermodynamic and ocean-state context, lifecycle
   state, and potential mediators or confounders; and
4. whether the analysis is retrospective/explanatory or intended to support an
   as-of reference time. Those are distinct claims.

The only candidate use here is physical-hypothesis and role evidence. It is
not evidence for a particular pressure-level pair, threshold, environmental
index, reanalysis, track archive, or model formulation.

## Validation, leakage, and uncertainty implications

- Preserve complete storms in a single development, validation, or final-test
  fold. Block by time, basin, lifecycle regime, and observing/agency era when
  those strata affect a claimed transfer result.
- Define the environmental reference time before examining held-out outcomes.
  Do not use future track/intensity, post-event fields, or an outcome-derived
  storm summary to construct an earlier conditioning claim.
- A global reanalysis can provide environmental context but cannot establish
  resolved inner-core maximum wind, wind radii, or final footprint truth.
  Reanalysis-derived fields and products sharing observations, forcing, or
  calibration cannot be called independent validation without an explicit
  lineage and non-overlap verdict.
- Report sensitivity to the environmental-support definition, vertical and
  temporal aggregation, basin/season/lifecycle grouping, observing-system era,
  source family, and source-native scale. Association does not by itself
  establish causation or a cross-peril dependence edge.

## Assumptions, limitations, and non-adoption boundary

The review discusses interacting environmental and inner-core mechanisms; it
does not identify a universally transferable response or resolve regional and
storm-scale representativeness. Its evidence does not make environmental shear
hazard truth, a final TC-wind target, an independent validator, or a substitute
for a separate track-to-wind footprint hypothesis.

No source, variable list, grid, cache, feature derivation, model, correlation
claim, or data retrieval is adopted by this card. GF1 governance is accepted,
but it remains source-agnostic and non-authorizing; GF2 governance is also
accepted, but no product, source role, terms conclusion, or retrieval is
accepted. [Decision 0010](../../decisions/0010-gf4dp01-h01-design-acceptance.md)
accepts a separate H01 ocean–atmosphere research design only, under a hard
pre-execution hold. Its three candidate design roles (OISST v2.1, ERA5 monthly
pressure levels, and MERRA-2 `M2IMNPASM_5.12.4`) are not globally selected or
accepted and do not advance TC source, model, or endpoint work. The owner must
approve the [H01 execution manifest](../../GF4_DP_01_EXECUTION_MANIFEST.md)
before any terms, credential, access, request, checksum, retention, or
retrieval action; no H01 data analysis or result is authorized. GF5 and a
compatible TC-local decision package remain required before implementation.

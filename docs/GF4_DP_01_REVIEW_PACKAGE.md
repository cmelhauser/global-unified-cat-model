# GF4-DP-01 H01 accepted study design — ocean–atmosphere context diagnostic

Status: study design accepted by Decision 0010; hard pre-execution hold; no
primary-data access, analysis, or scientific result is authorized (as of
2026-08-10; see the [manifest](GF4_DP_01_EXECUTION_MANIFEST.md) for the staged state)
Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Authority: [Decision 0009](decisions/0009-gf4dp01-package-preparation-authorization.md)
and [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
Prerequisites: Decisions 0004, 0005, 0007, 0008, 0009, and 0010 accepted; a
separate owner acceptance of the completed execution manifest is required
before any data-bearing execution

## Purpose and decision boundary

This package is the accepted design for one small, context-only, descriptive
global-to-regional study. It exercises accepted GF1/GF2/GF3 governance using
three H01-scoped candidate source families. It is not a tropical-cyclone model,
event catalogue, validation study, global source-selection shortcut, causal
test, predictive model, or generative dependence model.

Decision 0010 fixes the question, candidate H01-only roles, support, study
period, safeguards, and exclusions. It does **not** resolve individual terms,
credentials, access, requests, full lineage, crosswalk, retention, resource,
or review fields. The [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md)
must resolve those fields and receive separate owner approval before a
download, cache, analysis, numerical result, GF5, or peril-local work.

## Accepted GF3-H-ID and scope

**ID:** `GF3-H01-ocean-atmosphere-sst-wind-difference-context-v0.1`

**Question:** Within pre-registered tropical-cyclone-basin × climatological
season strata, how stable is the descriptive association between monthly OISST
v2.1 sea-surface-temperature anomalies and monthly mean-flow 200–850-hPa
vertical-wind-difference anomalies when the wind difference is represented by
an ERA5-final reference path and a MERRA-2 structural-sensitivity path?

**Physical interface:** basin-scale ocean–atmosphere background context. The
study asks whether two context fields co-vary stably at declared support; it
does not ask whether SST causes wind difference or whether either field predicts
a tropical cyclone.

| Field | Accepted design boundary |
|---|---|
| Period | 1982-01 through 2024-12 only, freezing the study before live/revised coverage after the package date. |
| Support | Source-native ocean-grid values summarized through a later versioned basin × ocean-mask ledger; no common production grid, coastal/land claim, or event-scale interpretation. |
| Time | Monthly calendar means in UTC. OISST daily values may be aggregated only after execution-manifest acceptance; reanalysis products retain provider monthly semantics. |
| Wind quantity | Vector difference `(U200 − U850, V200 − V850)`. Magnitude is a predeclared secondary diagnostic, not a storm-scale or inner-core shear proxy. |
| Association | Predeclared linear and rank diagnostics after development-only seasonal/anomaly/trend treatment; no global expected sign is assumed. |
| Null and comparator | No source-robust, seasonally adjusted association within a named stratum; ERA5 versus MERRA-2 is structural sensitivity, never independent validation. |
| Exclusions | No TC occurrence, track, intensity, wind footprint, coastal inundation, peril endpoint, causal effect, forecast, or joint-event claim. |
| Result class | `unsupported`, `exploratory`, or `replicated descriptive` only, as defined by accepted GF3 governance. |

## Accepted H01 source-design and access register

Every row has an accepted **H01-only design role**, not general source
selection or access authorization. The named terms decision-maker is
Christopher Melhauser only unless a later acceptance record names a delegate.
The execution manifest must record the terms conclusion before any retrieval.

| Candidate | Accepted H01 design collection/version and fields | H01-only role / prohibited role | Terms/access state |
|---|---|---|---|
| NOAA OISST | NOAA/NCEI *NOAA 0.25-degree Daily Optimum Interpolation Sea Surface Temperature, Version 2.1*, DOI [10.25921/RE9P-PT57](https://doi.org/10.25921/RE9P-PT57); daily SST, error, and sea-ice fields; 1982-01-01 through 2024-12-31 | Candidate SST context/diagnostic; not SST truth, a TC target, or independent validation | The owner recorded H01-only use, private five-year retention, no redistribution, and required attribution. Exact asset list, production-era treatment, attribution artifact, and manifest retention record remain required. |
| ERA5 pressure levels | Copernicus Climate Data Store `reanalysis-era5-pressure-levels-monthly-means`, DOI [10.24381/cds.6860a573](https://doi.org/10.24381/cds.6860a573); final monthly `u_component_of_wind` and `v_component_of_wind` at 200 and 850 hPa; 1982-01 through 2024-12 | Candidate reference context path; not local wind truth, a universal source, independent validation, or production backbone | The owner's existing CDS account is approved for H01-only use under reviewed current terms, private five-year retention, no redistribution, and required attribution. Exact licence artifact, request, final/ERA5T and `expver` rule, and manifest record remain required. |
| MERRA-2 pressure levels | NASA GES DISC `M2IMNPASM_5.12.4`, *MERRA-2 instM_3d_asm_Np*, Version 5.12.4, DOI [10.5067/2E096JV59PK7](https://doi.org/10.5067/2E096JV59PK7); monthly `U` and `V` at 200 and 850 hPa; 1982-01 through 2024-12 | Candidate structural-sensitivity path; not independent truth, independent validation, or a selected source | [Decision 0011](decisions/0011-gf4dp01-h01-earthdata-terms-review.md) permits only Christopher Melhauser's Earthdata account/terms review. Collection terms, account evidence, reprocessing, attribution, and retention conclusion remain unresolved. |

## Accepted design lineage and independence restrictions

```text
OISST v2.1 <- bias-adjusted satellite SST + ship/buoy/Argo observations + sea-ice inputs
ERA5 pressure-level winds <- ECMWF model + assimilated observations
MERRA-2 pressure-level winds <- GEOS model + assimilated observations
```

This is a provenance warning, not a complete lineage or independence claim.
The execution manifest must version every parent, transformation, mask, and
aggregation before access or analysis.

| Pair | Accepted design restriction | Required interpretation |
|---|---|---|
| OISST v2.1 ↔ ERA5 final | `unproven` | Neither direction is independent validation; audit shared observations, assimilation, transformations, and SST information before execution. |
| OISST v2.1 ↔ MERRA-2 | `unproven` | Same restriction; provider separation is not proof of independence. |
| ERA5 final ↔ MERRA-2 | `conditionally viable` for structural sensitivity only | Compare robustness of a context diagnostic; never call agreement or disagreement validation or truth. |

## Accepted design and pre-execution work

1. **Crosswalk and masks.** Before execution-manifest acceptance, attach a versioned H01 basin ×
   ocean-mask ledger: polygon/mask identity, source support, area weighting,
   sea-ice and missingness rules, boundaries, exclusions, and operator order.
   Named basins are reporting strata only; no tracks or event data are used.
2. **Development-only transforms.** Estimate seasonal cycle, anomaly baseline,
   trend treatment, quality/mask rules, OISST-to-month aggregation, and any
   crosswalk tuning from development blocks only. Retain raw, season-adjusted,
   trend-sensitive, and detrended diagnostics separately.
3. **Outer evaluation.** Use complete basin × time blocks. Proposed
   chronological/observing-era partitions are 1982–1996, 1997–2010, and
   2011–2024. Add whole-basin holdouts where effective support permits;
   otherwise document insufficiency and abstain.
4. **Inner split and purge.** Reserve inner development blocks for all tuning;
   apply a purge/embargo of at least three complete calendar months, or the
   largest declared lag/window, around every outer boundary. Random cell/day
   splits are prohibited.
5. **Uncertainty and multiplicity.** Predeclare diagnostic family, null,
   threshold sensitivity, field-significance/FDR family, spatial-temporal
   block bootstrap, effective-block threshold, OISST error/sea-ice and
   production-era sensitivity, ERA5-versus-MERRA sensitivity, and
   crosswalk/boundary perturbations. Do not use a tail result unless effective
   support makes it defensible.
6. **Stability and abstention.** If sign, magnitude, support, source
   sensitivity, or effective-block criteria are unstable, report
   `unsupported`/abstain rather than pool or extrapolate.

## Mandatory pre-execution reproducibility, retention, and resource controls

| Control | Required field before execution-manifest acceptance |
|---|---|
| Manifest | Exact sources, terms URLs/review dates, request payloads, variables/levels, masks, transformations, crosswalk version, checksums, code revision, environment lock, seed scope, and output hashes |
| Retention | Owner-approved raw and derived locations outside Git, access controls, retention/deletion schedule, and no credentials or raw assets in the repository |
| Sparse safety | Synthetic dry-run proving chunk/tile bounds and no dense global time × variable × region or event cube |
| Resources | Exact time chunk, spatial tile, peak memory, intermediate footprint, interruption/resume, and cleanup policy |
| Review | Independent reviewer verifies manifest, lineage, holdouts, and no-dense invariant before any result can inform GF5 |

## Design acceptance and execution hold

Decision 0010 accepts this H01 study design. Do not execute H01 while any of
these remain unresolved: exact
basin/mask ledger; source-version/request details; terms, credential, and
retention conclusions; full lineage; holdouts/purge; uncertainty/effective
support/abstention criteria; or the manifest, resource, environment-lock, and
reviewer plan.

When those fields are complete, the owner may reply to the separate
[execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md):

```text
GF4-DP-01-H01 execution manifest: accept exact manifest | revise <named fields> | decline
```

An eventual execution-manifest acceptance would authorize only the manifested,
non-production, descriptive study. It would not authorize GF5, a production
grid/cache, schema, peril model, data reuse, causal/predictive claims, or
peril-local D2--D7 work.

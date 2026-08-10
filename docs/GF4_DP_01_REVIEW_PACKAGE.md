# GF4-DP-01 proposed review package — H01 ocean–atmosphere context diagnostic

Status: proposed review package; preparation authorized by Decision 0009; no
primary-data access, analysis, or scientific result is authorized
Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Authority: [Decision 0009](decisions/0009-gf4dp01-package-preparation-authorization.md)
Prerequisites: Decisions 0004, 0005, 0007, and 0008 accepted; the data-bearing
study itself still needs a separate owner acceptance

## Purpose and decision boundary

This package proposes one small, context-only, descriptive global-to-regional
study. It exercises accepted GF1/GF2/GF3 governance using three candidate
source families. It is not a tropical-cyclone model, event catalogue,
validation study, source-selection shortcut, causal test, predictive model, or
generative dependence model.

Every source, terms outcome, lineage verdict, request, crosswalk, retention
location, and resource value below is proposed only. This document does not
authorize a download, credential, terms acceptance, cache, grid, schema, code,
numerical result, source role, GF5, or peril-local work.

## Proposed GF3-H-ID and scope

**ID:** `GF3-H01-ocean-atmosphere-sst-wind-difference-context-v0.1`

**Question:** Within pre-registered tropical-cyclone-basin × climatological
season strata, how stable is the descriptive association between monthly OISST
v2.1 sea-surface-temperature anomalies and monthly mean-flow 200–850-hPa
vertical-wind-difference anomalies when the wind difference is represented by
an ERA5-final reference path and a MERRA-2 structural-sensitivity path?

**Physical interface:** basin-scale ocean–atmosphere background context. The
proposal asks whether two context fields co-vary stably at declared support; it
does not ask whether SST causes wind difference or whether either field predicts
a tropical cyclone.

| Field | Proposed boundary |
|---|---|
| Period | 1982-01 through 2024-12 only, freezing the study before live/revised coverage after the package date. |
| Support | Source-native ocean-grid values summarized through a proposed versioned basin × ocean-mask ledger; no common production grid, coastal/land claim, or event-scale interpretation. |
| Time | Monthly calendar means in UTC. OISST daily values would be aggregated only after package acceptance; reanalysis products retain provider monthly semantics. |
| Wind quantity | Vector difference `(U200 − U850, V200 − V850)`. Magnitude is a predeclared secondary diagnostic, not a storm-scale or inner-core shear proxy. |
| Association | Predeclared linear and rank diagnostics after development-only seasonal/anomaly/trend treatment; no global expected sign is assumed. |
| Null and comparator | No source-robust, seasonally adjusted association within a named stratum; ERA5 versus MERRA-2 is structural sensitivity, never independent validation. |
| Exclusions | No TC occurrence, track, intensity, wind footprint, coastal inundation, peril endpoint, causal effect, forecast, or joint-event claim. |
| Result class | `unsupported`, `exploratory`, or `replicated descriptive` only, as defined by accepted GF3 governance. |

## Proposed exact source and access register

Every row is a proposed, unselected research lead. The named terms
decision-maker is Christopher Melhauser only unless a later acceptance record
names a delegate.

| Candidate | Proposed exact collection/version and fields | Proposed role / prohibited role | Terms/access state |
|---|---|---|---|
| NOAA OISST | NOAA/NCEI *NOAA 0.25-degree Daily Optimum Interpolation Sea Surface Temperature, Version 2.1*, DOI [10.25921/RE9P-PT57](https://doi.org/10.25921/RE9P-PT57); daily SST, error, and sea-ice fields; 1982-01-01 through 2024-12-31 | Candidate SST context/diagnostic; not SST truth, a TC target, or independent validation | Official [product record](https://www.ncei.noaa.gov/products/optimum-interpolation-sst) and [metadata/use constraints](https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ncdc%3AC01606) reviewed 2026-08-10. CDR agreement, production-era changes, attribution, derivative, and retention conclusion remain pending owner. |
| ERA5 pressure levels | Copernicus Climate Data Store `reanalysis-era5-pressure-levels-monthly-means`, DOI [10.24381/cds.6860a573](https://doi.org/10.24381/cds.6860a573); final monthly `u_component_of_wind` and `v_component_of_wind` at 200 and 850 hPa; 1982-01 through 2024-12 | Candidate reference context path; not local wind truth, a universal source, independent validation, or production backbone | Official [dataset](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels-monthly-means) displays CC BY. Exact request, final/ERA5T and `expver` rule, account terms, attribution, and retention conclusion remain pending owner. |
| MERRA-2 pressure levels | NASA GES DISC `M2IMNPASM_5.12.4`, *MERRA-2 instM_3d_asm_Np*, Version 5.12.4, DOI [10.5067/2E096JV59PK7](https://doi.org/10.5067/2E096JV59PK7); monthly `U` and `V` at 200 and 850 hPa; 1982-01 through 2024-12 | Candidate structural-sensitivity path; not independent truth, independent validation, or a selected source | Official [collection](https://disc.gsfc.nasa.gov/datasets/M2IMNPASM_5.12.4/summary) requires Earthdata access. Collection terms, account/EULA, reprocessing record, attribution, and retention conclusion remain pending owner. |

## Proposed lineage and independence register

```text
OISST v2.1 <- bias-adjusted satellite SST + ship/buoy/Argo observations + sea-ice inputs
ERA5 pressure-level winds <- ECMWF model + assimilated observations
MERRA-2 pressure-level winds <- GEOS model + assimilated observations
```

This is a provenance warning, not a complete lineage or independence claim.
The final package must version every parent, transformation, mask, and
aggregation before acceptance.

| Pair | Proposed verdict | Required interpretation |
|---|---|---|
| OISST v2.1 ↔ ERA5 final | `unproven` | Neither direction is independent validation; audit shared observations, assimilation, transformations, and SST information before execution. |
| OISST v2.1 ↔ MERRA-2 | `unproven` | Same restriction; provider separation is not proof of independence. |
| ERA5 final ↔ MERRA-2 | `conditionally viable` for structural sensitivity only | Compare robustness of a context diagnostic; never call agreement or disagreement validation or truth. |

## Proposed crosswalk, analysis, and uncertainty design

1. **Crosswalk and masks.** Before acceptance, attach a versioned H01 basin ×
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

## Proposed reproducibility, retention, and resource controls

| Control | Required field before acceptance |
|---|---|
| Manifest | Exact sources, terms URLs/review dates, request payloads, variables/levels, masks, transformations, crosswalk version, checksums, code revision, environment lock, seed scope, and output hashes |
| Retention | Owner-approved raw and derived locations outside Git, access controls, retention/deletion schedule, and no credentials or raw assets in the repository |
| Sparse safety | Synthetic dry-run proving chunk/tile bounds and no dense global time × variable × region or event cube |
| Resources | Exact time chunk, spatial tile, peak memory, intermediate footprint, interruption/resume, and cleanup policy |
| Review | Independent reviewer verifies manifest, lineage, holdouts, and no-dense invariant before any result can inform GF5 |

## Acceptance blockers and owner response

Do not accept or execute H01 while any of these remain unresolved: exact
basin/mask ledger; source-version/request details; terms, credential, and
retention conclusions; full lineage; holdouts/purge; uncertainty/effective
support/abstention criteria; or the manifest, resource, environment-lock, and
reviewer plan.

When those fields are complete, the owner may reply:

```text
GF4-DP-01-H01: accept exact package | revise <named fields> | decline
```

An eventual acceptance would authorize only the manifested, non-production,
descriptive study. It would not authorize GF5, a production grid/cache, schema,
peril model, data reuse, causal/predictive claims, or peril-local D2--D7 work.

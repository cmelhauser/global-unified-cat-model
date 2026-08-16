# GF4-DP-01 H01 execution manifest — required pre-execution template

Status: evidence-backed draft with an owner pre-execution review package; not
complete or owner-approved. Decision 0011 permits only the owner's Earthdata
account/terms review; no provider data access, retrieval, or analysis is
authorized
Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Authority: [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
Related design: [GF4-DP-01 H01 package](GF4_DP_01_REVIEW_PACKAGE.md)
Owner review: [H01 owner pre-execution review package](GF4_DP_01_H01_OWNER_REVIEW.md)

## Purpose and hard boundary

Decision 0010 accepts the H01 research design while holding its execution. This
manifest is the only documentation artifact that could support a later request
for data-bearing execution. Its supporting evidence has been prepared, but its
owner decisions and required execution controls remain incomplete. Completing
a draft does not authorize a provider account, terms acceptance, credentials,
request, download, cache, analysis, result, GF5, grid, schema, or peril work,
apart from the owner-only Earthdata account/terms action in Decision 0011.

Do not replace the placeholders below with assumptions. Cite the official
source/terms artifact, record the reviewer and date, and stop at any unresolved
or incompatible conclusion.

## Evidence basis and completion state

The following documentation-only records are available to support completion of
this manifest. They are evidence and proposed controls, not terms conclusions,
asset identifiers, execution authorization, or a substitute for the owner's
separate accept/revise/decline decision:

- [Candidate-source access audit](GF4_DP_01_H01_ACCESS_AUDIT.md): official
  public collection/access material for the three H01-scoped candidate roles;
  all project permitted-use, retention, derivative/distribution, account, and
  credential conclusions remain unresolved.
- [Lineage audit](GF4_DP_01_H01_LINEAGE_AUDIT.md): category-level provenance
  evidence and the required DAG/pairwise-restriction form. OISST-to-reanalysis
  pairs remain `unproven`; ERA5-to-MERRA-2 remains structural sensitivity only.
- [Pre-execution design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md): proposed
  crosswalk, support, blocked-evaluation, uncertainty, reproducibility, and
  independent-review controls. It deliberately leaves owner choices and exact
  execution values unresolved.
- [Owner pre-execution review package](GF4_DP_01_H01_OWNER_REVIEW.md): a
  consolidated ledger of the evidence-backed state and owner decisions still
  required. It does not complete a field or request an execution acceptance.

No completed evidence memo authorizes a data request. The owner must review
and approve the exact source, terms, access, retention, lineage, support,
reproducibility, and resource fields in this manifest before H01 can execute.

## 1. Exact source, access, and terms register

| H01 role | Candidate collection/release and still-required asset/request | Final-vintage/as-of rule | Terms URL/version/date and attribution | Permitted-use, retention, derivative/distribution conclusion | Owner-authorized terms decision | Status |
|---|---|---|---|---|---|---|
| OISST v2.1 SST context/diagnostic | NOAA/NCEI *NOAA 0.25-degree Daily OISST, Version 2.1* (DOI `10.25921/RE9P-PT57`); intended future scope is global daily `sst`, error, and sea-ice fields for 1982-01-01 through 2024-12-31, retained in provider-native NetCDF only. Exact assets, production branch, listing rule, and identifiers remain required. See the [access audit](GF4_DP_01_H01_ACCESS_AUDIT.md). | Frozen H01 study period only; exact v2.1/v2.1a/v2.1b applicability, official page snapshot, asset listing, and checksum/as-of rule remain required. | Official [metadata/use constraints](https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc%3AC01606/html) and [CDR use agreement](https://www.ncei.noaa.gov/pub/data/sds/cdr/CDRs/Sea_Surface_Temperature_Optimum_Interpolation/UseAgreement_01B-09.pdf) reviewed by owner 2026-08-11; exact attribution record remains required. | Owner decision 2026-08-11: H01-only use, private five-year retention, no redistribution, and required attribution. Exact asset/retention record remains required. | Christopher Melhauser. | Terms intent recorded; exact asset, production-state, attribution, retention evidence, and access record unresolved. |
| ERA5 final reference context | CDS `reanalysis-era5-pressure-levels-monthly-means` (DOI `10.24381/cds.6860a573`); intended future scope is global final monthly `u_component_of_wind`/`v_component_of_wind` at 200/850 hPa for 1982-01 through 2024-12, retained in provider-native GRIB only. Exact final-monthly request/payload and response assets remain required. See the [access audit](GF4_DP_01_H01_ACCESS_AUDIT.md). | Final-only design rule; record exact final/ERA5T/`expver` evidence, CDS page snapshot, as-of cutoff, request payload, and checksums before execution. | Official [dataset](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels-monthly-means) and [CDS Terms of Use](https://cds.climate.copernicus.eu/disclaimer-privacy) reviewed by owner 2026-08-11; exact current licence/attribution artifact remains required. | Owner decision 2026-08-11: H01-only use under the reviewed current terms, private five-year retention, no redistribution, and required attribution. | Christopher Melhauser, existing CDS account. | Terms intent and named holder recorded; exact licence/attribution evidence, final-vintage rule, request, response, checksum, and retention record unresolved. |
| MERRA-2 structural sensitivity | NASA GES DISC `M2IMNPASM_5.12.4`, *MERRA-2 instM_3d_asm_Np*, Version 5.12.4 (DOI `10.5067/2E096JV59PK7`); intended future scope is global monthly `U`/`V` at 200/850 hPa for 1982-01 through 2024-12, retained in provider-native NetCDF only. Exact assets/file semantics/reprocessing state remain required. See the [access audit](GF4_DP_01_H01_ACCESS_AUDIT.md). | Frozen H01 study period only; record collection/file-specification snapshot, reprocessing/service-change status, filename/date-stream rule, and checksums before execution. | Official [collection](https://disc.gsfc.nasa.gov/datasets/M2IMNPASM_5.12.4/summary), [NASA data-use policy](https://www.earthdata.nasa.gov/engage/open-data-services-software/data-use-policy), and [Earthdata Login documentation](https://urs.earthdata.nasa.gov/documentation/what_do_i_need_to_know) reviewed 2026-08-10; collection-specific terms, attribution, and account record remain required. | `unresolved` — retain the structural-sensitivity role. Accepted [Decision 0011](decisions/0011-gf4dp01-h01-earthdata-terms-review.md) permits Christopher Melhauser's account/terms review only; it does not determine use, retention, or distribution. | Christopher Melhauser; Earthdata account not yet created. | Account/terms, exact file/reprocessing, permitted use, retention, and access decision unresolved. |

## 2. Provenance and lineage

Attach a versioned DAG and pairwise register for every source, requested asset,
mask, transform, and comparator. The [lineage audit](GF4_DP_01_H01_LINEAGE_AUDIT.md)
supplies the evidence template only; it does not complete any arrow or alter the
following restrictions. Preserve these minimum design restrictions:

| Pair | Existing restriction | Required execution-manifest outcome |
|---|---|---|
| OISST ↔ ERA5 final | `unproven`; never independent validation | Versioned, time-bounded source-family overlap and transform evidence; otherwise preserve `unproven` and make no validation claim. |
| OISST ↔ MERRA-2 | `unproven`; never independent validation | Versioned prescribed-boundary/input and transform evidence; otherwise preserve `unproven` and make no validation claim. |
| ERA5 final ↔ MERRA-2 | structural sensitivity only; never independent truth | Confirm final/reprocessing, support, and shared-lineage caveats; retain sensitivity-only interpretation regardless of agreement. |

## 3. Support, design, and uncertainty lock

The [pre-execution design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md) supplies
proposed ledger fields, forward blocks, purge logic, transform/null boundaries,
UQ axes, and abstention controls. The items below remain unchecked until their
exact manifest values are supplied, independently reviewed, and accepted.

- [ ] Versioned basin × ocean-mask/crosswalk ledger, operator order, area
  weighting, sea-ice/missingness rule, and source-native support are attached.
- [ ] Exact development chronology, outer holdouts, inner split, purge/embargo,
  climate-regime treatment, and effective-block threshold are fixed.
- [ ] Seasonal/anomaly/trend policy, diagnostic family, null/comparator,
  multiplicity control, resampling, production-era sensitivity, and abstention
rule are fixed.
- [ ] The result boundary remains descriptive/context-only and excludes peril
  endpoints, prediction, causation, validation, and generation.

### Owner-recorded pre-registration values

The following are recorded in the [owner review package](GF4_DP_01_H01_OWNER_REVIEW.md)
and must be copied into the exact ledger/method records before execution:

- reporting scope: six core basins plus separate South Atlantic and
  Mediterranean; other named local seas/sub-basins require documented geometry
  and support or are named unsupported/excluded;
- source-native support only; no regridding, imputation, or pooling; 90% valid
  fractional-ocean-area threshold for every region × source path × month;
- UTC `DJF`, `MAM`, `JJA`, and `SON` strata; E1 1982--1996 development, T1
  1997--2010, T2 2011--2024, and a minimum three-month purge/embargo;
- raw, development-only season-adjusted, and development-only linearly
  detrended transform family; same-month Pearson primary, Spearman robustness,
  and magnitude secondary diagnostic;
- FDR `q=0.05`; complete 12-month calendar-year block resampling; at least 12
  eligible season-years and 10 effective blocks; `0.20` temporal and `0.15`
  source/crosswalk correlation tolerances; and
- fractional-overlap baseline plus centroid and full-cell-containment
  crosswalk sensitivities.

Those choices do not replace the still-required exact WGS84 basin/ocean-mask
ledger, quality/sea-ice field semantics, method identifiers, and independent
review.

## 4. Reproducibility, retention, and resource lock

The [pre-execution design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md) also
specifies the required manifest evidence for requests/checksums, out-of-Git
retention, environment locking, resource bounds, synthetic controls, and
independent review. A dated [development environment lock](ENVIRONMENT_LOCK.md)
now exists, but it does not create the remaining H01-specific records or
complete the checks below.

- [ ] Manifest/request payloads, checksums, code revision, environment lock,
  deterministic seed scope, and output hashes are specified.
- [ ] Owner-approved raw and derived retention locations outside Git, access
  controls, deletion schedule, and no-credential repository policy are set.
- [ ] Chunk/tile dimensions, peak memory, intermediate footprint,
  interruption/resume, and cleanup policy are bounded.
- [x] A synthetic sparse-safety rehearsal passed without a dense global cube:
  [GF4-A rehearsal record](GF4_A_SYNTHETIC_REHEARSAL.md). This is a process
  control only and supplies no H01 data-bearing authority.
- [ ] An independent reproducibility reviewer is named and accepts the review
  plan.

### Owner-recorded operational values

- Approved retention location: `/Volumes/WD/gucm-h01/`; Christopher Melhauser
  only; encrypted volume and local-account permissions; retain raw and derived
  artifacts for five years after independent review; no distribution outside
  the approved location.
- Proposed execution envelope: 250 GiB external-storage cap, one worker,
  2 GiB memory ceiling, one UTC day at a time for OISST, one monthly slice at a
  time for ERA5/MERRA-2, and a 10 GiB intermediate-footprint ceiling. Any
  breach is a stop, not an automatic enlargement.
- Environment policy: at each manifest revision, resolve the then-current
  latest compatible Micromamba, Python, and required libraries; verify the
  synthetic rehearsal; then pin the dated, platform-specific lock immutably.
  The current macOS ARM64 reference is [ENVIRONMENT_LOCK.md](ENVIRONMENT_LOCK.md).
  An upgrade requires a new reviewed manifest revision.
- The synthetic-only [GF4-A rehearsal](GF4_A_SYNTHETIC_REHEARSAL.md) passed
  under Decision 0006. It validates only process controls; its H01-manifest
  binding, code revision/seed scope, and independent reviewer remain pending.

## 5. Owner execution decision

Only after every required field is complete and independently reviewed may the
owner reply:

```text
GF4-DP-01-H01 execution manifest: accept exact manifest | revise <named fields> | decline
```

An eventual acceptance authorizes only the manifested, non-production,
context-only H01 study. It does not authorize GF5, a production grid/cache,
schema, peril model, data reuse, causal/predictive claims, or peril-local
D2--D7 work.

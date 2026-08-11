# GF4-DP-01 H01 execution manifest — required pre-execution template

Status: evidence-backed draft; not complete or owner-approved; no provider
access, retrieval, or analysis is authorized
Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Authority: [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
Related design: [GF4-DP-01 H01 package](GF4_DP_01_REVIEW_PACKAGE.md)

## Purpose and hard boundary

Decision 0010 accepts the H01 research design while holding its execution. This
manifest is the only documentation artifact that could support a later request
for data-bearing execution. Its supporting evidence has been prepared, but its
owner decisions and required execution controls remain incomplete. Completing
a draft does not authorize a provider account, terms acceptance, credentials,
request, download, cache, analysis, result, GF5, grid, schema, or peril work.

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

No completed evidence memo authorizes a data request. The owner must review
and approve the exact source, terms, access, retention, lineage, support,
reproducibility, and resource fields in this manifest before H01 can execute.

## 1. Exact source, access, and terms register

| H01 role | Candidate collection/release and still-required asset/request | Final-vintage/as-of rule | Terms URL/version/date and attribution | Permitted-use, retention, derivative/distribution conclusion | Owner-authorized terms decision | Status |
|---|---|---|---|---|---|---|
| OISST v2.1 SST context/diagnostic | NOAA/NCEI *NOAA 0.25-degree Daily OISST, Version 2.1* (DOI `10.25921/RE9P-PT57`); future manifest must name the exact daily `sst`, error, and sea-ice assets/variables, production branch, request/listing rule, and asset identifiers for 1982-01-01 through 2024-12-31. See the [access audit](GF4_DP_01_H01_ACCESS_AUDIT.md). | Frozen H01 study period only; exact v2.1/v2.1a/v2.1b applicability, official page snapshot, asset listing, and checksum/as-of rule remain required. | Official [metadata/use constraints](https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc%3AC01606/html) and [CDR use agreement](https://www.ncei.noaa.gov/pub/data/sds/cdr/CDRs/Sea_Surface_Temperature_Optimum_Interpolation/UseAgreement_01B-09.pdf) reviewed 2026-08-10; exact attribution record remains required. | `unresolved` — public discoverability and the cited agreement are not a project use, retention, derivative, or distribution conclusion. | Not requested; Christopher Melhauser only unless a later owner record delegates. | Candidate identity audited; terms, asset, retention, and access decision unresolved. |
| ERA5 final reference context | CDS `reanalysis-era5-pressure-levels-monthly-means` (DOI `10.24381/cds.6860a573`); future manifest must name the exact final-monthly request/payload, `u_component_of_wind`/`v_component_of_wind`, 200/850-hPa fields, delivery options, and response assets for 1982-01 through 2024-12. See the [access audit](GF4_DP_01_H01_ACCESS_AUDIT.md). | Final-only design rule; record exact final/ERA5T/`expver` evidence, CDS page snapshot, as-of cutoff, request payload, and checksums before execution. | Official [dataset](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels-monthly-means) and [CDS Terms of Use](https://cds.climate.copernicus.eu/disclaimer-privacy) reviewed 2026-08-10; exact current terms version, named account holder, and attribution remain required. | `unresolved` — displayed licence text and catalogue access do not authorize account use, retention, derivative work, or redistribution for H01. | Not requested; Christopher Melhauser only unless a later owner record delegates. | Candidate identity audited; account/terms, final-vintage, request, retention, and access decision unresolved. |
| MERRA-2 structural sensitivity | NASA GES DISC `M2IMNPASM_5.12.4`, *MERRA-2 instM_3d_asm_Np*, Version 5.12.4 (DOI `10.5067/2E096JV59PK7`); future manifest must name exact monthly `U`/`V` 200/850-hPa assets, file semantics, reprocessing state, and asset identifiers for 1982-01 through 2024-12. See the [access audit](GF4_DP_01_H01_ACCESS_AUDIT.md). | Frozen H01 study period only; record collection/file-specification snapshot, reprocessing/service-change status, filename/date-stream rule, and checksums before execution. | Official [collection](https://disc.gsfc.nasa.gov/datasets/M2IMNPASM_5.12.4/summary), [NASA data-use policy](https://www.earthdata.nasa.gov/engage/open-data-services-software/data-use-policy), and [Earthdata Login documentation](https://urs.earthdata.nasa.gov/documentation/what_do_i_need_to_know) reviewed 2026-08-10; collection-specific terms, attribution, and account record remain required. | `unresolved` — NASA open-data material does not itself decide exact collection/account, retention, derivative, or distribution conditions for H01. | Not requested; Christopher Melhauser only unless a later owner record delegates. | Candidate identity audited; account/terms, exact file/reprocessing, retention, and access decision unresolved. |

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

## 4. Reproducibility, retention, and resource lock

The [pre-execution design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md) also
specifies the required manifest evidence for requests/checksums, out-of-Git
retention, environment locking, resource bounds, synthetic controls, and
independent review. It does not create any of those artifacts or complete the
checks below.

- [ ] Manifest/request payloads, checksums, code revision, environment lock,
  deterministic seed scope, and output hashes are specified.
- [ ] Owner-approved raw and derived retention locations outside Git, access
  controls, deletion schedule, and no-credential repository policy are set.
- [ ] Chunk/tile dimensions, peak memory, intermediate footprint,
  interruption/resume, and cleanup policy are bounded.
- [ ] A synthetic sparse-safety rehearsal passed without a dense global cube.
- [ ] An independent reproducibility reviewer is named and accepts the review
  plan.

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

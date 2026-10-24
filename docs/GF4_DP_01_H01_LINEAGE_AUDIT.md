# GF4-DP-01 H01 lineage audit — execution-manifest evidence template

Status: evidence template with current public-document findings; not a
completed or owner-approved execution manifest

Date: 2026-08-10
Update 2026-10-22: the owner accepted the H01 execution manifest on 2026-10-04;
Stage A and B are complete, Stage C (data) is in progress with OISST and MERRA-2
verified and ERA5 outstanding, Stage D is held; see the
[manifest](GF4_DP_01_EXECUTION_MANIFEST.md).
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Scope: `GF3-H01-ocean-atmosphere-sst-wind-difference-context-v0.1` only
Authority: [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md) and
the [H01 execution-manifest hold](GF4_DP_01_EXECUTION_MANIFEST.md)

## Purpose and non-authorizing boundary

This is a review-only evidence artifact for Section 2, “Provenance and
lineage,” of the H01 execution manifest. It records what public provider
documentation currently establishes, what it does not establish, and the
evidence that a later execution-manifest review would need.

It does **not** select OISST, ERA5, or MERRA-2; accept provider terms or
credentials; request, retrieve, cache, or analyse primary data; establish a
common grid or transform; or create a scientific result, validation claim, GF5
handoff, or peril work. The H01-scoped candidate roles accepted in Decision
0010 remain proposed roles within H01 only. This audit changes no source status
and grants no execution authority.

The exact pairwise restrictions in the accepted H01 design remain controlling:

| Exact H01 pair | Current verdict | Permitted H01 interpretation |
|---|---|---|
| OISST v2.1 SST context/diagnostic ↔ ERA5 final monthly pressure-level wind-difference path | `unproven` | Neither direction is independent validation. |
| OISST v2.1 SST context/diagnostic ↔ MERRA-2 `M2IMNPASM_5.12.4` wind-difference path | `unproven` (as of 2026-08-10; the owner confirmed `dependent` for OISST ↔ MERRA-2 over 1982-01 -- 2006-03 on 2026-10-02, manifest section 2) | Neither direction is independent validation. |
| ERA5 final monthly pressure-level wind-difference path ↔ MERRA-2 `M2IMNPASM_5.12.4` wind-difference path | structural-sensitivity only | Compare diagnostic sensitivity only; neither is truth or independent validation. |

Completing this audit can document and preserve those restrictions. It cannot
upgrade any H01 comparison to independent validation: H01 has no independent
truth target and is limited to a descriptive context diagnostic.

## Evidence reviewed

The local corpus cards are the project’s existing evidence summaries; public
provider pages below were checked on 2026-08-10 to refresh product-specific
facts. A public landing page is evidence, not a licence, access, retention, or
reuse conclusion.

| H01 candidate | Local project evidence | Current primary documentation reviewed |
|---|---|---|
| NOAA OISST v2.1 | [NOAA/NCEI OISST v2.1 card](research_corpus/shared/2026_noaa_oisst-v21.md) | [NOAA/NCEI OISST product record](https://www.ncei.noaa.gov/products/optimum-interpolation-sst); dataset DOI [10.25921/RE9P-PT57](https://doi.org/10.25921/RE9P-PT57) |
| ERA5 monthly pressure levels | [Hersbach et al. ERA5 card](research_corpus/shared/2020_hersbach_era5_global_reanalysis.md) | [Copernicus CDS: `reanalysis-era5-pressure-levels-monthly-means`](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels-monthly-means), DOI [10.24381/cds.6860a573](https://doi.org/10.24381/cds.6860a573) |
| MERRA-2 `M2IMNPASM_5.12.4` | [Gelaro et al. MERRA-2 card](research_corpus/shared/2017_gelaro_merra2.md) | [GES DISC collection summary](https://disc.gsfc.nasa.gov/datasets/M2IMNPASM_5.12.4/summary), DOI [10.5067/2E096JV59PK7](https://doi.org/10.5067/2E096JV59PK7); [GMAO system characteristics](https://gmao.gsfc.nasa.gov/gmao-products/merra-2/system-characteristics_merra-2/) |

The [accepted H01 design](GF4_DP_01_REVIEW_PACKAGE.md), [accepted GF2
governance](decisions/0008-gf2-global-source-role-governance.md), and
[execution-manifest template](GF4_DP_01_EXECUTION_MANIFEST.md) define the
project boundaries used below.

## Fixed identity register — fields that still require a later manifest

The following names identify the **candidate design** products. They are not
requests, selected production sources, or immutable asset identifiers. A later
manifest must pin each item in the final column before any owner execution
decision.

| H01 role | Candidate identity fixed by H01 design | Publicly documented product facts | Still-required versioned identity evidence |
|---|---|---|---|
| SST context/diagnostic | NOAA 0.25-degree Daily OISST, Version 2.1; daily SST, error, and sea-ice fields; H01 study period 1982-01 through 2024-12 | OISST v2.1 is a daily 0.25-degree gridded analysis available from 1981-09-01 onward; it is updated daily. The product page describes v2.1, v2.1a, and v2.1b production changes. | Exact official product/metadata snapshot and date; product-code branch for every H01 month; asset path/naming convention; variable, units, missing-value, error, and sea-ice semantics; daily-to-monthly operator; checksum/as-of rule after an authorized request. |
| Reference wind-context path | CDS `reanalysis-era5-pressure-levels-monthly-means`; final monthly `u_component_of_wind` and `v_component_of_wind` at 200 and 850 hPa; H01 period 1982-01 through 2024-12 | The CDS entry describes a global, regular 0.25-degree regridded monthly pressure-level subset with 37 pressure levels and U/V components. | Exact CDS request payload and API/dataset version; `product_type`, format, requested grid, pressure levels, calendar/time semantics, and all `expver`/final-vintage treatment; source-document snapshot; immutable response/asset identifiers and checksums after an authorized request. |
| Structural-sensitivity wind path | GES DISC `M2IMNPASM_5.12.4`, *MERRA-2 instM_3d_asm_Np*; monthly `U` and `V` at 200 and 850 hPa; H01 period 1982-01 through 2024-12 | The collection is version 5.12.4, delivered at 0.5-degree latitude by 0.625-degree longitude with 42 pressure levels and one-month temporal resolution. Its long name includes “Monthly mean, Instantaneous.” | Exact file-specification and README versions; collection landing-page and reprocessing-record snapshot; filename/date-stream rules; `U`/`V` sampling and monthly-aggregation semantics; pressure-level/missing-value treatment; immutable asset identifiers and checksums after an authorized request. |

## Known upstream categories and required DAG expansion

The provider descriptions support only the category-level lineage below. A
category is not evidence that a specific upstream asset overlaps, or does not
overlap, another product. Every eventual arrow needs a publisher, exact release
or observation stream, applicable dates, processing version, and source URL or
archived citation.

| Candidate | Known upstream/processing categories from the reviewed evidence | What must not be inferred | Required later DAG nodes and arrows |
|---|---|---|---|
| OISST v2.1 | In-situ ship and buoy SST; satellite SST; Argo SST; gridded sea-ice concentration; outlier/QC preparation; ship/satellite bias adjustment against buoys; marginal-ice proxy SST; optimum interpolation; daily gridded output. NOAA documents additions and processing/input changes within v2.1. | That a particular satellite, buoy, ship, Argo, or sea-ice record was or was not shared with either reanalysis; that an interpolated OISST grid cell is a direct local observation; or that every date in 1982–2024 uses one unchanged production path. | For every H01 month: OISST branch (`v2.1`, `v2.1a`, or `v2.1b` where applicable), input-feed and processing documentation, error/quality/sea-ice semantics, anomaly baseline if provider anomalies are considered, and every H01 aggregation/mask/crosswalk transform. |
| ERA5 monthly pressure levels | ECMWF numerical-weather-prediction/reanalysis system; forecast background/analysis cycle; assimilated observations; production of hourly estimates; pre-calculated monthly means; provider regridding from the full ERA5 data set to the CDS regular latitude–longitude subset. | That the monthly 0.25-degree delivery is the native model support; that ERA5T and final are interchangeable without an explicit record; that provider separation from OISST or MERRA-2 proves observation independence; or that monthly means retain a 10-member uncertainty product. | Exact ERA5 system/version and observation-use documentation applicable to the H01 period; final/ERA5T and `expver` ledger; native-to-delivery regridding description; variable/pressure-level metadata; monthly aggregation semantics; all H01 difference, masking, and regional-summary transforms. |
| MERRA-2 `M2IMNPASM_5.12.4` | GEOS 5.12.4 model; 3D-Var/FGAT analysis system; assimilated conventional and satellite observations; prescribed observed SST and sea ice; observation-corrected precipitation for land; aerosol emissions/assimilation; model-native cubed-sphere support delivered on a regular 0.5-degree × 0.625-degree grid and interpolated to pressure levels. | That MERRA-2 used OISST specifically; that its prescribed SST/sea-ice observations are independent of OISST inputs; that a distinct producer makes its winds independent of ERA5; or that `instM` has the same temporal semantics as ERA5 monthly means without the file specification. | Official observation-data list and system documentation version applicable to each H01 period; exact SST/sea-ice boundary-condition sources and versions; collection file specification/README; pressure-level interpolation and missing/below-surface semantics; reprocessing/service-change ledger; all H01 difference, masking, and regional-summary transforms. |

### Required versioned DAG form

Use this structure in the execution manifest; replace every angle-bracketed
field with auditable evidence or leave the pairwise restriction in force and
stop. The arrows intentionally describe provenance categories, not data that
has been accessed.

```text
OISST input stream <platform/feed/version/date range>
  + in-situ QC/bias adjustment <version>
  + satellite processing/bias adjustment <version>
  + Argo use <version>
  + sea-ice input/proxy rule <version>
  -> OISST v2.1 production branch <branch/date range>
  -> H01 SST asset <identifier/checksum after authorized request>
  -> H01 daily-to-monthly transform <version>
  -> H01 basin × ocean-mask summary <crosswalk version>

ERA5 observation/forecast/assimilation lineage <system/version/date range>
  -> ERA5 final pressure-level source <final/expver evidence>
  -> CDS monthly pressure-level delivery <request/asset identifier>
  -> H01 U200/V200/U850/V850 difference transform <version>
  -> H01 basin × ocean-mask summary <crosswalk version>

MERRA-2 observation/GEOS/3D-Var lineage <system/version/date range>
  + prescribed SST/sea-ice source <source/version/date range>
  -> M2IMNPASM 5.12.4 <reprocessing/filename evidence>
  -> H01 U200/V200/U850/V850 difference transform <version>
  -> H01 basin × ocean-mask summary <crosswalk version>
```

No DAG arrow may be filled by an inference from a common provider, different
grid, citation, or product title. The ledger must retain the reviewer, review
date, source URL, exact cited version/page/section, applicability dates, and
unresolved status for each arrow.

## Pairwise lineage and independence register

### OISST v2.1 ↔ ERA5 final monthly pressure-level winds

**Current verdict: `unproven`; never independent validation within H01.**

OISST is a bias-adjusted, interpolated SST analysis built from multiple
observation families; ERA5 is an atmosphere reanalysis that blends a model
background with observations. The reviewed documentation does not provide a
time-bounded, component-level mapping of OISST inputs against the observations,
boundary information, and transformations influencing the requested ERA5 wind
fields. Different variables, providers, grids, and filenames do not establish
non-overlap. More fundamentally, H01 has no independent wind or SST truth
target: it describes association between context fields, so either direction is
not a validation design.

| Required evidence before an execution-manifest decision | Required disposition if absent or inconclusive |
|---|---|
| OISST production-history and input-source evidence for every H01 period, including v2.1a/v2.1b applicability, satellite/in-situ/Argo/sea-ice feed identities, QC/bias-adjustment releases, and error/quality semantics. | Preserve `unproven`; do not describe OISST as independent validation or truth for ERA5 winds. |
| ERA5 final/ERA5T and `expver` record; exact monthly pressure-level request; system/observation-use documentation applicable to the H01 period; and native-to-CDS delivery/regridding evidence. | Preserve `unproven`; do not infer independence from an ECMWF/NOAA separation. |
| A pairwise source-family overlap matrix that names known shared, potentially shared, and demonstrably non-overlapping observation or boundary paths, with applicability dates and citations. | Preserve `unproven`; no negative-overlap claim may be made from missing documentation. |
| Versioned H01 transforms: daily-to-monthly aggregation, anomaly/season/trend handling, masks, sea-ice rule, basin crosswalk, and regional summaries. | Preserve `unproven`; do not call regridded or transformed outputs independent. |

Even a complete negative-overlap ledger would not create an H01 validation
claim. It would only make the provenance statement more precise; an independent
validation claim would require a separately accepted design with an independent
truth target and appropriate holdouts.

### OISST v2.1 ↔ MERRA-2 `M2IMNPASM_5.12.4`

**Current verdict: `unproven`; never independent validation within H01** (as of 2026-08-10; the owner confirmed `dependent` for OISST ↔ MERRA-2 over 1982-01 -- 2006-03 on 2026-10-02, manifest section 2).

GMAO documents that MERRA-2 prescribes SST and sea ice from observations,
while NOAA documents that OISST incorporates satellite, ship, buoy, Argo, and
sea-ice information. The public pages reviewed here do not identify the exact
MERRA-2 SST/sea-ice source releases or determine whether they overlap with the
OISST parent streams for each H01 date. Therefore the potential route is real
enough to prohibit an independence inference, but it is not evidence that
MERRA-2 used OISST specifically. As with ERA5, H01's two context quantities are
not a truth-and-estimate pair.

| Required evidence before an execution-manifest decision | Required disposition if absent or inconclusive |
|---|---|
| Exact MERRA-2 SST and sea-ice prescribed-boundary data sources, versions, applicability periods, processing path, and any reprocessing changes, from GMAO documentation. | Preserve `unproven`; do not state that MERRA-2 is independent of OISST or that it used OISST. |
| The same OISST input/production-branch ledger required above, including date-bounded satellite, in-situ, Argo, and sea-ice provenance. | Preserve `unproven`; do not treat distinct SST analysis names as non-overlap evidence. |
| Exact `M2IMNPASM_5.12.4` file specification, README, reprocessing/service-change record, U/V pressure-level semantics, and request/asset identity. | Preserve `unproven`; no validation or truth statement is permitted. |
| A documented pairwise overlap matrix plus all H01 transforms, masks, and summaries. | Preserve `unproven`; transformed products cannot repair unresolved parent lineage. |

The only admissible H01 conclusion is a context association with documented
lineage limitations. It cannot validate MERRA-2 winds with OISST, validate
OISST with MERRA-2, or imply a causal SST-to-wind relationship.

### ERA5 final monthly pressure-level winds ↔ MERRA-2 `M2IMNPASM_5.12.4` winds

**Current verdict: structural-sensitivity only; never independent truth or
validation within H01.**

Both products are globally complete atmospheric reanalyses created by
model/assimilation systems. They may have different models, grids, assimilation
systems, observation choices, and boundary-condition paths, but those
differences alone do not prove that their errors or information sources are
independent. The documentation also makes clear that their delivered supports
and monthly semantics differ. H01 may compare how its descriptive context
diagnostic changes across these two paths; agreement or disagreement cannot be
called verification.

| Required evidence before an execution-manifest decision | Required disposition if absent or inconclusive |
|---|---|
| ERA5 and MERRA-2 system/version, observation-use, and boundary-condition ledgers applicable to 1982–2024, with source-family overlap and observing-era changes recorded. | Retain the comparison as structural sensitivity only; do not call either a validator, truth, or independent replicate. |
| Exact final/`expver` evidence and request semantics for ERA5; exact collection/file/reprocessing semantics for MERRA-2; and immutable asset/checksum rules after authorized requests. | Retain structural-sensitivity only; do not pool fields or silently mix vintages. |
| Exact pressure-level, unit, temporal aggregation, grid/delivery-support, missing/below-surface, mask, vector-difference, and basin-summary records for both paths. | Retain structural-sensitivity only; abstain from a cross-source conclusion if comparability cannot be documented. |
| Predeclared source-sensitivity interpretation, source-specific uncertainty reporting, effective-support requirement, and abstention rule from the H01 design. | Retain structural-sensitivity only; report instability as `unsupported`, never as evidence of truth. |

No amount of agreement within this H01 design converts a reanalysis comparison
into independent validation. A different study would need an independently
admitted target and a separately accepted non-overlap/holdout protocol.

## Source-native support, quality, and vintage risks

These are audit prompts, not a choice of a common grid, resampling method, or
quality threshold. The H01 design requires source-native basin × ocean
summaries and a later versioned crosswalk; it forbids a production grid.

| Candidate | Source-native support / semantic risks | Quality / uncertainty risks | Vintage / lifecycle risks to pin |
|---|---|---|---|
| OISST v2.1 | The product is a daily 0.25-degree gridded SST analysis whose gaps are interpolated. Its marine, coastal, marginal-ice, land/mask, error, and sea-ice semantics must be retained before any basin/ocean summary. Monthly H01 values would be a new declared aggregation, not a source-native monthly reanalysis field. | The product page describes bias adjustment, interpolation, error fields, proxy SST in the marginal ice zone, changes in observation availability, and platform/processing changes. Nominal grid spacing is not resolved local-ocean skill. | OISST v2.1 replaced v2 in 2020; the provider notes v2.1 changes from 2016 onward, a v2.1a satellite-input change from 2021-10, and a v2.1b ship-bias change from 2023-04. Pin product branch, publication/as-of date, and checksum/asset identity for every later authorized request. |
| ERA5 monthly pressure levels | The CDS product is a regular 0.25-degree regridded subset of full ERA5, with 37 pressure levels and monthly resolution. It is not proof of native support, a local-wind observation, or a common support with OISST/MERRA-2. The manifest must identify the precise monthly product semantics and treatment at/near 850 hPa, masks, and all subsequent vector and spatial operations. | The provider links reanalysis uncertainty to an evolving observing system and states that pre-calculated monthly means do not include ensemble mean/spread. A monthly wind difference cannot be interpreted as storm-scale or inner-core shear. | ERA5T can differ from final after flaw detection. The final-only design therefore needs an explicit as-of/final/`expver` ledger, source documentation snapshot, request identity, and checksum rule; no preliminary/final mixture may be assumed harmless. |
| MERRA-2 `M2IMNPASM_5.12.4` | The delivery is 0.5-degree latitude × 0.625-degree longitude with 42 pressure levels; system documentation distinguishes native cubed-sphere support from delivered fields. The collection name’s “Monthly mean, Instantaneous” requires an exact file-specification interpretation before comparison with ERA5. Pressure-level availability, below-surface/missing semantics, masks, and vector/spatial operations remain manifest fields. | MERRA-2 is a model/3D-Var assimilation product with no ensemble in the production system; observing-system changes, prescribed boundaries, model structure, and delivery interpolation are structural uncertainty sources. It is not local wind truth. | The collection explicitly warns that reprocessed filenames differ from originals and links a reprocessing/service-change record. Pin collection DOI/version, documentation and file-specification version, reprocessing status, filename/date-stream rule, source-page snapshot, and checksum/asset identity for later authorized requests. |

## Execution-manifest completion checklist

The later manifest may cite this audit, but may not replace the following
evidence with this audit or with a general provider page.

- [ ] A versioned, time-bounded DAG has a cited source and reviewer/date for
  every parent, transformation, mask, and aggregation arrow.
- [ ] OISST production branch and inputs, ERA5 final/`expver` status, and
  MERRA-2 collection/file/reprocessing status are all fixed for 1982-01 through
  2024-12.
- [ ] Exact request/asset identifiers, source documentation snapshots,
  final-vintage/as-of rules, and checksum rules are present. Those fields do
  not themselves authorize a request.
- [ ] Each pair has the restriction stated in this audit and a documented
  source-family overlap matrix. Missing evidence preserves the conservative
  restriction rather than being treated as absence of overlap.
- [ ] Crosswalk, mask, sea-ice/missingness, daily-to-monthly, anomaly/trend,
  vector-difference, and regional-summary transforms are versioned before any
  execution decision.
- [ ] The independent reviewer confirms that the draft uses only descriptive,
  source-sensitivity language; it contains no validation, truth, causation,
  prediction, source-selection, or data-access claim.

Until every required field is complete, independently reviewed, and accepted by
the owner through the separate execution manifest, the H01 hard pre-execution
hold remains in full effect.

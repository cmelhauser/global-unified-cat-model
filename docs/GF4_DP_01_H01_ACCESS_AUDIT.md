# GF4-DP-01 H01 candidate-source access audit

- Status: evidence-only, pre-execution access/terms audit; **as of this
  2026-08-10 evidence snapshot, no provider terms were accepted and no data
  was accessed**. Later [Decision 0011](decisions/0011-gf4dp01-h01-earthdata-terms-review.md)
  permits only the owner's Earthdata account/terms review; it does not change
  this audit or authorize a data action. The owner's later H01-only OISST and
  ERA5 terms, named-holder, and retention decisions (2026-08-11) are recorded
  in [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) section 1, not
  here; the `unresolved` cells below are the 2026-08-10 snapshot.
- Date: 2026-08-10
- Owner: Christopher Melhauser
- AI contributor: theonlymuffinbot
- Authority: [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
- Related design: [GF4-DP-01 H01 package](GF4_DP_01_REVIEW_PACKAGE.md)
- Required next artifact: [H01 execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md)

## Scope and non-actions

This audit records only what the official provider materials made visible on
2026-08-10 for the three **H01-only candidate roles**. It narrows neither the
accepted H01 design nor the execution hold in Decision 0010. A collection
landing page, DOI, access endpoint, or provider statement is evidence; it is
not a project licence acceptance, an owner terms conclusion, or a right to
retrieve or retain an asset.

No account was created, no account was used, no login or licence/terms control
was activated, and no provider request, subset, API job, data asset, checksum,
cache, analysis, or scientific result was created or retrieved for this audit.
Viewing public landing pages and terms documents did not create a terms
acceptance. The exact asset sets below consequently remain `unresolved`.

**Definitive boundary:** do not use this document to submit a request,
enumerate/download/stream an asset, or store a provider response. Decision 0011
separately permits Christopher Melhauser alone to register/sign in and accept
the Earthdata account terms for the stated recordkeeping purpose. Everything
else still requires a completed execution manifest and a separate explicit
owner acceptance of that exact manifest.

## How to read the findings

`Collection semantics` describe a provider's named collection, not an immutable
H01 input file list. `Access/authentication` describes what the provider says
about a future request, not permission for one. A `permitted-use`, `retention`,
or `derivative/distribution` conclusion is deliberately `unresolved` unless
Christopher Melhauser later reviews the then-current official terms for the
exact asset and records a decision in the execution manifest.

The date range in the accepted H01 design is fixed at 1982-01 through
2024-12. It is a scope constraint, not proof that a historical collection has
not been revised. No future manifest may substitute a later collection,
production variant, reprocessing, source endpoint, or generated request output
without documenting and independently reviewing the difference.

## Official-source register

| H01-only candidate role | Exact collection identity and semantics established by official material | H01-relevant coverage and fields | Official access / terms material reviewed 2026-08-10 | Project conclusion |
|---|---|---|---|---|
| SST context/diagnostic | [NOAA 0.25-degree Daily OISST, Version 2.1 metadata record](https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ncdc%3AC01606), NCEI identifier `gov.noaa.ncdc:C01606`, DOI `10.25921/RE9P-PT57`; daily NetCDF-4 distribution. | Global 0.25-degree daily OISST; public product information says v2.1 is available from 1981-09-01 and is updated daily. H01 would use only daily SST assets within 1982-01-01 through 2024-12-31, then aggregate after execution approval. | [OISST product page](https://www.ncei.noaa.gov/products/optimum-interpolation-sst), [NCEI metadata/use constraints](https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc%3AC01606/html), and [CDR use agreement](https://www.ncei.noaa.gov/pub/data/sds/cdr/CDRs/Sea_Surface_Temperature_Optimum_Interpolation/UseAgreement_01B-09.pdf). | Candidate role only. Exact file set, production-variant treatment, attribution record, and project use/retention/derivative conclusion: `unresolved`. |
| Final reference context path | [CDS ERA5 monthly averaged data on pressure levels](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels-monthly-means), dataset ID `reanalysis-era5-pressure-levels-monthly-means`, DOI `10.24381/cds.6860a573`; a regridded regular-latitude/longitude subset of ERA5, not an H01-specific static file release. | Global 0.25-degree reanalysis grid, 37 pressure levels, monthly temporal resolution, with `u_component_of_wind` and `v_component_of_wind` among the listed variables. H01 would request only 200 and 850 hPa for 1982-01 through 2024-12. | [Dataset download view](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels-monthly-means?tab=download) and [CDS Terms of Use](https://cds.climate.copernicus.eu/disclaimer-privacy). The catalogue displays a CC-BY licence label; the terms page says downloads require prior registration and use is governed by the attributed licence. | Candidate role only. Exact licence version, named-holder/account conclusion, final-vintage/`expver` rule, request payload, output bytes, attribution, and project use/retention/derivative conclusion: `unresolved`. |
| Structural-sensitivity path | [GES DISC MERRA-2 `M2IMNPASM_5.12.4` collection](https://disc.gsfc.nasa.gov/datasets/M2IMNPASM_5.12.4/summary), DOI `10.5067/2E096JV59PK7`; `instM_3d_asm_Np` is provider-labelled 3-D, monthly-mean, instantaneous, pressure-level assimilation data. | Global 0.5-degree × 0.625-degree grid, 42 pressure levels, monthly NetCDF, with `U` and `V`; the collection page currently reports 1980-01-01 through 2026-06-30 coverage. H01 would use only 200 and 850 hPa for 1982-01 through 2024-12. | [Collection summary](https://disc.gsfc.nasa.gov/datasets/M2IMNPASM_5.12.4/summary), [NASA data-use and citation guidance](https://www.earthdata.nasa.gov/engage/open-data-services-software/data-use-policy), and [Earthdata Login documentation](https://urs.earthdata.nasa.gov/documentation/what_do_i_need_to_know). | Candidate role only. Exact collection/granule revision and reprocessing record, Earthdata account/terms conclusion, access path, attribution record, and project use/retention/derivative conclusion: `unresolved`. |

## 1. NOAA OISST v2.1

### Collection and asset semantics

NCEI identifies the collection as **NOAA 0.25-degree Daily Optimum
Interpolation Sea Surface Temperature (OISST), Version 2.1**, with DOI
`10.25921/RE9P-PT57` and NCEI identifier `gov.noaa.ncdc:C01606`. Its metadata
lists NetCDF-4 as a distribution format and NCEI as distributor. The product
page calls this a daily 0.25-degree global CDR, reports availability from
1981-09-01 to present, and says it is updated daily. These facts establish a
daily source collection; they do **not** identify a frozen H01 asset list.

The product page also records material production history within the H01
period: v2.1 replaced v2 in 2020, a satellite-input switch was implemented for
forward production from 2021-10-01 under the label `OISST v2.1a`, and a
ship-bias production change was implemented from 2023-04 under the label
`OISST v2.1b`. The execution manifest must therefore capture the exact provider
filenames, collection path, metadata/production state, and any provider
revision or replacement notice for every H01 day. It must not silently treat
the v2.1 label as evidence that all daily assets are homogeneous.

### Access, terms, and attribution evidence

NCEI's product and metadata records publish direct-download, THREDDS, ERDDAP,
and cloud access routes; the product page labels user registration as optional.
The CDR use agreement says that CDR data sets are non-proprietary, publicly
available, and have no restrictions on their use, while separately excluding
the production software from that statement. The metadata also requires the
specified data citation, disclaims warranties, and assigns the user
responsibility to determine usability.

For a later approved execution, use the prescribed NCEI dataset citation for
Huang *et al.* (2020), name OISST Version 2.1, identify the subset used, cite
DOI `10.25921/RE9P-PT57`, and include the actual access date. This is an
attribution requirement to preserve in the manifest; it is not an accepted
project terms decision.

### Required future request and immutable-asset record

Before any approved retrieval, the manifest must specify exactly one official
NCEI distribution route and enumerate the daily assets whose calendar dates
fall in the fixed H01 interval. For every retrieved asset it must record:

- collection ID, DOI, version/production label, URL, provider filename, and
  provider retrieval timestamp;
- date coverage, variables retained, HTTP `Last-Modified`, `Content-Length`,
  and `ETag` when supplied; an `ETag` is not a substitute for a content hash;
- an independently calculated SHA-256 of the received bytes; and
- the citation string, access date, and the approved retention/deletion
  location outside Git.

The official materials audited here do not prove an NCEI-maintained immutable
manifest or provider checksum for the exact H01 slice. Until the owner accepts
the then-current terms and the manifest records that evidence, permitted use,
retention, derivative use, and distribution remain `unresolved`.

## 2. CDS ERA5 monthly pressure levels

### Collection and asset semantics

The official CDS catalogue describes
`reanalysis-era5-pressure-levels-monthly-means` as global, monthly, pressure-
level ERA5 data from 1940 to present on a 0.25-degree regular grid for the
reanalysis (37 levels from 1000 to 1 hPa). It lists the U and V wind components
needed by the accepted H01 design. The catalogue says the presented dataset is
a regridded subset of the full ERA5 data set and lists GRIB as the file format.
Accordingly, the H01 input is a **future request-defined output**, not a
pre-identified immutable static asset family.

The provider states that an early release called ERA5T can differ from final
ERA5 two to three months later when serious flaws are detected. The fixed H01
period avoids live coverage, but it does not establish the exact final-vintage
representation or rule for an approved request. The manifest must capture the
provider's final/ERA5T indication, any `expver` handling if exposed by the
requested artifact, the catalogue update date, and the exact request/response
record; no one may infer them from this audit.

### Access, terms, and attribution evidence

The dataset catalogue displays a CC-BY licence label. CDS Terms of Use say
that downloads require prior registration, that any licence accepted with
registration applies only to its named holder, and that CDS content may be used
only under the licence attributed to it as updated by licensors. The terms also
reserve the right to modify terms and to discontinue content or access. No
registration, named-holder licence, or data-request terms were accepted for
this project.

The catalogue offers a citation-and-attribution section and identifies DOI
`10.24381/cds.6860a573`. The exact attribution text and licence version
presented to the later authorized account must be copied verbatim into the
execution manifest with review date and owner decision. Until then, attribution
compliance and the project conclusions for permitted use, retention, derivative
work, and distribution are `unresolved`.

### Required future request and immutable-asset record

An approved request must be captured before submission as canonical JSON (or
the provider's exact equivalent), including dataset ID; product type; U/V;
200/850-hPa levels; each H01 year/month; spatial selection; output format/grid;
and all final-vintage/`expver` choices. Record the rendered provider form,
terms/licence version, account holder, approval timestamp, request/job IDs,
submission/completion timestamps, and any provider processing messages.

For each returned byte stream, record the provider output name, MIME type,
source URL or request ID, byte size, response headers, and SHA-256. Store the
received bytes only in the owner-approved external retention location. Since
the product is request-defined and its catalogue continues to update, the
project's immutable reference must be the documented request plus a retained,
hash-verified snapshot of the received bytes—not an assertion that a later CDS
re-run is identical.

## 3. NASA GES DISC MERRA-2 `M2IMNPASM_5.12.4`

### Collection and asset semantics

GES DISC identifies `M2IMNPASM_5.12.4` as **MERRA-2
`instM_3d_asm_Np`: 3d, Monthly mean, Instantaneous, Pressure-Level,
Assimilation, Assimilated Meteorological Fields V5.12.4**. Its current
collection page lists monthly NetCDF files, global 0.5-degree × 0.625-degree
coverage, 42 pressure levels, and the `U` and `V` variables. The provider's
“instantaneous” descriptor is a collection semantic, not permission to recast
the data as an event-scale or storm-scale quantity; H01 remains a monthly
mean-flow diagnostic only.

The collection page reports 1980-01-01 to 2026-06-30 current temporal
coverage, so the H01 window is within its stated coverage. It also directs
users to its MERRA-2 reprocessing/service-change record and warns that a
reprocessed data filename differs from the original. Consequently the version
number and DOI alone do not create a frozen H01 granule list. The execution
manifest must record each selected provider granule and the contemporaneous
reprocessing/service-change evidence before retrieval.

### Access, terms, and attribution evidence

The collection offers archive, search, OPeNDAP, and subset/get-data routes.
Earthdata Login documentation says an Earthdata Login is needed to download
Earth-science data from DAACs; its account terms concern profile sharing with
DAAC applications. NASA's data-use guidance states that NASA ESDIS provides
open access to NASA-sponsored data, advises users to validate source and
associated use permissions, and says content with a marked restriction or
licence must be used under that restriction or licence. These provider-level
materials do not replace an owner review of the exact MERRA-2 collection,
access path, current terms, and project retention plan.

For a later approved execution, preserve GES DISC's stated dataset citation:
Global Modeling and Assimilation Office (GMAO), 2015; collection short name,
long name, version 5.12.4; GES DISC; actual data-access date; DOI
`10.5067/2E096JV59PK7`. Add the exact collection-page citation text and access
date captured at the authorized retrieval. No Earthdata account, terms
acceptance, or collection-specific licence conclusion is created by this audit;
permitted use, retention, derivative use, and distribution remain `unresolved`.

### Required future request and immutable-asset record

Before any approved retrieval, freeze the exact collection page and
reprocessing/service-change record with their access date, then enumerate the
official monthly granules for 1982-01 through 2024-12. The manifest must retain
the collection short name, DOI, version, granule IDs/filenames, temporal index,
U/V and 200/850-hPa selection method, access route, account/terms decision,
and source URL or provider request identifier.

For every received granule or authorized subset result, record provider
filename/revision, byte size, response headers, retrieval timestamp, and
SHA-256. Preserve a hash-verified external snapshot only under the
owner-approved retention schedule. If a provider reprocessing or filename
substitution appears after the source ledger is frozen, stop and obtain a new
manifest review rather than silently replacing the asset.

## Cross-source execution blockers

The following fields are intentionally not completed here and must remain
`unresolved` in the execution manifest until the named owner makes a specific
decision.

| Required decision or record | OISST v2.1 | ERA5 monthly pressure levels | MERRA-2 `M2IMNPASM_5.12.4` |
|---|---|---|---|
| Exact authorized asset/request set | `unresolved` | `unresolved` | `unresolved` |
| Provider terms/licence version and review date | `unresolved` | `unresolved` | `unresolved` |
| Named-holder/account or credential decision | `not applicable from public pages; confirm` | `unresolved` | `unresolved` |
| Permitted-use conclusion for H01 | `unresolved` | `unresolved` | `unresolved` |
| Retention/deletion conclusion | `unresolved` | `unresolved` | `unresolved` |
| Derivative/distribution conclusion | `unresolved` | `unresolved` | `unresolved` |
| Exact attribution text and access date | `unresolved` | `unresolved` | `unresolved` |
| Provider and local checksum/immutable-snapshot record | `unresolved` | `unresolved` | `unresolved` |
| Independent review of access, lineage, and sparse/resource plan | `unresolved` | `unresolved` | `unresolved` |

## Required owner action and stop condition

This audit is supporting evidence for, not a replacement of, the H01 execution
manifest. The owner must complete the manifest with exact current provider
terms and asset/request facts, decide each `unresolved` item, and obtain the
required independent review. Only then may the owner issue the exact response
defined in that manifest:

```text
GF4-DP-01-H01 execution manifest: accept exact manifest | revise <named fields> | decline
```

Until that response expressly accepts a complete manifest, the project remains
at the hard pre-execution hold: no data, terms acceptance, credential, request,
cache, analysis, result, GF5 handoff, production grid/schema, or peril-local
work is authorized.

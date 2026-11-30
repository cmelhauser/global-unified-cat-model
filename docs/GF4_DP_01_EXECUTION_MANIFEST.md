# GF4-DP-01 H01 execution manifest — required pre-execution template

Status: **owner-accepted 2026-10-04** (section 5) after independent review.
**Stage A is complete:** its gate was recorded and reviewer-accepted on
2026-10-05, then revised as A.1 to A.5 (the last on 2026-10-26; end of this document). **Stage B
was authorized** (owner go-ahead 2026-10-05) **and is complete:** its gate
was recorded and reviewer-accepted on 2026-10-14 (end of this document). The
three assets and their records are verified, and ledger `1.0.0` is frozen
(SHA-256 `ed13a38b…99b3`). O1 to O6 are decided. **Stage C was authorized**
(owner go-ahead 2026-10-14) **and is complete:** its gate was recorded on
2026-10-29 and accepted by the owner on 2026-10-31 (end of this document). All
assets are verified, and ledger `1.1.0` is frozen (SHA-256 `ded2f169…a55b`). The
hard pre-execution hold stays in force for Stage D, which needs the owner's
separate go-ahead. **Stage C revision C.1 is open (2026-11-15):** the records,
ledgers and 78 OISST months deleted on 2026-11-04 are being rebuilt and
re-downloaded; ledger `1.0.0` is already rebuilt byte-identical.
**On 2026-11-30 the owner erased the WD drive** (end of this document): every
retained H01 file, record and ledger is gone, the retention location is withdrawn,
and all Stage B and Stage C data must be downloaded again before Stage D.
Date: 2026-08-10
Last revised: 2026-11-30 — owner erased the WD drive; retention location
withdrawn; all H01 data marked for future re-download; revision C.1 closed
unfinished. 2026-11-15 — Stage C revision C.1 (evidence rebuild after the 2026-11-04 deletion) opened; owner decisions for Stage D (2026-11-04) recorded. 2026-10-31 — owner accepted the Stage C gate. 2026-10-29 — Stage C gate recorded (all assets verified, ledger `1.1.0` frozen). 2026-10-26 — Stage A gate revision A.5 recorded (UTC log format and corrected comments; new source digest). 2026-10-22 — Stage C progress: OISST and MERRA-2 downloaded and verified 2026-10-21; ERA5 outstanding. 2026-10-18 — status text refreshed across the documents. 2026-10-15 — Stage A gate revision A.4 (the 0.2.0 version bump) recorded. 2026-10-14 — Stage C authorized and prepared; **Stage A gate revision A.3** recorded (the Stage C ledger). Earlier that day: **Stage B gate recorded and reviewer-accepted** (ERA5 record written, ledger `1.0.0` frozen). 2026-10-12 — owner decisions O2--O6 recorded (all of O1--O6 are now decided); Stage A gate revision A.2 (the start-time source check, O6) recorded; Stage B gate and Stage C plan drafted, not gates. 2026-10-11 — Stage B progress record, ledger identity
`1.0.0` (2026-10-11), and the O1 decision recorded. 2026-10-05 — Stage B
go-ahead recorded; Stage A gate revision
A.1 (the RONI HTML reader) recorded and reviewer-accepted, binding code
`1fb0163`; request records written to the retention location before
submission. Earlier the same day: **Stage A gate recorded and
reviewer-accepted**
(end of document). It binds code revision `61e0b7f`, lock `65d50807…1d05`,
and configuration digest `606a9c0d…dfef`, and lists owner decisions O1--O6
for before Stage D. 2026-10-04 — **owner accepted the exact manifest (section
5); Stage A authorized.** Earlier that day: RONI terms row confirmed; review round 2 outcome
`accept`; ready for the section 5 decision. 2026-10-03 — review round 2: R1 adopted (block-permutation
null); R2 option (b), a RONI regime sensitivity, with its specifics owner-confirmed
and the RONI terms row awaiting confirmation; R5 staged plan accepted. Earlier that
day: independent review round 1, disposition `revise`.
Owner decisions R1 (null and p-values), R2 (regime deviation), and R5 (staged
execution plan) are needed; R3, R4, and R6 were resolved in this revision. Also
that day: reviewer accepted the review plan (section 4); terms rows drafted and the owner's entries
recorded, including the Decision 0011 Earthdata evidence, which ends that
exception (section 1); storage cap raised to
1 TB on the WD drive; retention re-check failed, then passed after the owner
re-secured the volume (section 4); source-support rows, membership and weight rules,
and the reanalysis elevation guard recorded by delegation (section 3).
2026-10-02 — owner confirmed the seed scope, transform IDs, and
`dependent` verdict; coastline check of the divides completed, adding one
vertex to each; owner request to the reviewer on MERRA-2's dependent span.
2026-10-01 — basin/ocean-mask selection (owner choice 3)
recorded by owner delegation in section 3. Also drafted the same day: lineage
evidence for six arrows, a proposed `dependent` OISST ↔ MERRA-2 verdict for
1982-01 -- 2006-03 (section 2), proposed transform IDs, and a proposed
execution seed scope (section 4). Earlier: 2026-09-22 owner
statistical pre-registration recorded (section 3) and an execution seed scope
made mandatory (section 4);
2026-09-20 basin option-set pointer; 2026-09-15 SHA-256 and the
disclosed-conflict reviewer arrangement recorded; 2026-08-22 documentation-only
completion of the lineage DAG, basin/ocean-mask ledger scaffold,
request/checksum recording format, and rehearsal code-revision/seed-scope
binding. No provider, terms, data, or execution authority changed.
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Authority: [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
Related design: [GF4-DP-01 H01 package](GF4_DP_01_REVIEW_PACKAGE.md)
Owner review: [H01 owner pre-execution review package](GF4_DP_01_H01_OWNER_REVIEW.md)

## Purpose and hard boundary

Decision 0010 accepts the H01 research design while holding its execution. This
manifest is the only documentation artifact that could support a later request
for data-bearing execution. Its supporting evidence was prepared, its owner
decisions and execution controls were completed, and the owner accepted it on
2026-10-04 (section 5); execution is staged, and Stage D remains held. Completing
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

The status cells in this table are superseded by the 2026-10-03 terms rows
below it (review R4).

| H01 role | Candidate collection/release and still-required asset/request | Final-vintage/as-of rule | Terms URL/version/date and attribution | Permitted-use, retention, derivative/distribution conclusion | Owner-authorized terms decision | Status |
|---|---|---|---|---|---|---|
| OISST v2.1 SST context/diagnostic | NOAA/NCEI *NOAA 0.25-degree Daily OISST, Version 2.1* (DOI `10.25921/RE9P-PT57`); intended future scope is global daily `sst`, error, and sea-ice fields for 1982-01-01 through 2024-12-31, retained in provider-native NetCDF only. Exact assets, production branch, listing rule, and identifiers remain required. See the [access audit](GF4_DP_01_H01_ACCESS_AUDIT.md). | Frozen H01 study period only; exact v2.1/v2.1a/v2.1b applicability, official page snapshot, asset listing, and checksum/as-of rule remain required. | Official [metadata/use constraints](https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc%3AC01606/html) and [CDR use agreement](https://www.ncei.noaa.gov/pub/data/sds/cdr/CDRs/Sea_Surface_Temperature_Optimum_Interpolation/UseAgreement_01B-09.pdf) reviewed by owner 2026-08-11; exact attribution record remains required. | Owner decision 2026-08-11: H01-only use, private five-year retention, no redistribution, and required attribution. Exact asset/retention record remains required. | Christopher Melhauser. | Terms intent recorded; exact asset, production-state, attribution, retention evidence, and access record unresolved. |
| ERA5 final reference context | CDS `reanalysis-era5-pressure-levels-monthly-means` (DOI `10.24381/cds.6860a573`); intended future scope is global final monthly `u_component_of_wind`/`v_component_of_wind` at 200/850 hPa for 1982-01 through 2024-12, retained in provider-native GRIB only. Exact final-monthly request/payload and response assets remain required. See the [access audit](GF4_DP_01_H01_ACCESS_AUDIT.md). | Final-only design rule; record exact final/ERA5T/`expver` evidence, CDS page snapshot, as-of cutoff, request payload, and checksums before execution. | Official [dataset](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels-monthly-means) and [CDS Terms of Use](https://cds.climate.copernicus.eu/disclaimer-privacy) reviewed by owner 2026-08-11; exact current licence/attribution artifact remains required. | Owner decision 2026-08-11: H01-only use under the reviewed current terms, private five-year retention, no redistribution, and required attribution. | Christopher Melhauser, existing CDS account. | Terms intent and named holder recorded; exact licence/attribution evidence, final-vintage rule, request, response, checksum, and retention record unresolved. |
| MERRA-2 structural sensitivity | NASA GES DISC `M2IMNPASM_5.12.4`, *MERRA-2 instM_3d_asm_Np*, Version 5.12.4 (DOI `10.5067/2E096JV59PK7`); intended future scope is global monthly `U`/`V` at 200/850 hPa for 1982-01 through 2024-12, retained in provider-native NetCDF only. Exact assets/file semantics/reprocessing state remain required. See the [access audit](GF4_DP_01_H01_ACCESS_AUDIT.md). | Frozen H01 study period only; record collection/file-specification snapshot, reprocessing/service-change status, filename/date-stream rule, and checksums before execution. | Official [collection](https://disc.gsfc.nasa.gov/datasets/M2IMNPASM_5.12.4/summary), [NASA data-use policy](https://www.earthdata.nasa.gov/engage/open-data-services-software/data-use-policy), and [Earthdata Login documentation](https://urs.earthdata.nasa.gov/documentation/what_do_i_need_to_know) reviewed 2026-08-10. Earthdata account terms: [ESDIS Earthdata Login Guidelines, v1.2](https://www.earthdata.nasa.gov/data/earthdata-login/guidance), accepted by the owner 2026-10-03, no stated restrictions (Decision 0011 evidence). Attribution: see the draft row below. | Owner decision 2026-10-03: H01-only use, private five-year retention, no redistribution, attribution required. Retain the structural-sensitivity role. | Christopher Melhauser; Earthdata account created 2026-10-03. | Terms, account, and use/retention recorded 2026-10-03; exact files, reprocessing state, checksums, and access record follow an authorized request. |

### Draft terms rows (2026-10-03)

Drafted by the AI contributor on 2026-10-03, at the owner's request, from
public documentation pages read that day. No login, request, API call,
directory listing, or data file was used. Every **`<OWNER: …>`** field needs
Christopher Melhauser's own entry or confirmation. *To verify* marks a detail
not stated on an official page. Checksums, response identifiers, and access
dates follow an authorized request and are not drafted. The owner's entries of
2026-10-03 are marked inline, and no **`<OWNER: …>`** field remains for those three sources. The RONI row, added later that day under R2(b), was confirmed on 2026-10-04.

#### OISST v2.1

| Field | Draft |
|---|---|
| Collection | NOAA 0.25-degree Daily OISST, Version 2.1, NCEI, DOI `10.25921/RE9P-PT57` |
| Asset rule | Final daily files named `oisst-avhrr-v02r01.YYYYMMDD.nc`, as stated in the NCEI ISO metadata, for every day 1982-01-01 -- 2024-12-31: 15 706 files. A file without exactly that final name is rejected. The preliminary-file name is *to verify*; it is never accepted |
| Branch applicability | Sep 1981 -- Dec 2015: SST identical to v2.0, converted to NetCDF 4. v2.1 from 2016-01; v2.1a ACSPO satellite input from 2021-10-01 (2021-11 per Huang et al. 2023); v2.1b monthly ship bias from 2023-04-01. All are served under one DOI. **Owner 2026-10-03: accepted as one H01 product line.** |
| Vintage and as-of rule | Final only. Final files appear about two weeks after the day, so every H01 day has been final since about mid-January 2025. Record the retrieval date and per-file SHA-256 at request time |
| Terms | The NCEI ISO metadata states no named licence. It refers to the CDR Use Agreement ("no restrictions are placed upon their use"; US Open Data Policy M-13-13) and a liability disclaimer. The Use Agreement PDF dates from the v2 era (old DOI `10.7289/V5SQ8XB5`) but is still the one linked from the CDR page. Reviewed by the owner 2026-08-11. **Owner 2026-10-03: confirmed for v2.1.** |
| Attribution | Dataset: "Huang, Boyin; Liu, Chunying; Banzon, Viva F.; Freeman, Eric; Graham, Garrett; Hankins, William; Smith, Thomas M.; Zhang, Huai-Min. (2020): NOAA 0.25-degree Daily Optimum Interpolation Sea Surface Temperature (OISST), Version 2.1. [subset]. NOAA National Centers for Environmental Information. https://doi.org/10.25921/RE9P-PT57. Accessed [date]." Papers: Huang et al., J. Climate 34, 2923--2939, doi:10.1175/JCLI-D-20-0166.1. NCEI prints the year as 2020; the journal volume is 2021, so cite 2021. Also Reynolds et al. 2007, J. Climate 20, 5473--5496. **Owner 2026-10-03: wording confirmed.** |
| Use, retention, distribution | Recorded 2026-08-11: H01-only use, private five-year retention, no redistribution, attribution required. That is stricter than the Use Agreement requires |

#### ERA5

| Field | Draft |
|---|---|
| Collections | `reanalysis-era5-pressure-levels-monthly-means`, DOI `10.24381/cds.6860a573`, for winds. `reanalysis-era5-single-levels-monthly-means`, DOI `10.24381/cds.f17050d7`, for the invariant `land_sea_mask` and surface `geopotential` |
| Request payload 1 (winds), not submitted | `product_type: monthly_averaged_reanalysis`; `variable: [u_component_of_wind, v_component_of_wind]`; `pressure_level: [200, 850]`; `year: 1982..2024`; `month: 01..12`; `time: 00:00`; `data_format: grib`; no `area` or `grid` key, so the provider's global 0.25° grid. 516 months × 4 fields, roughly 4 GB as GRIB (estimate) |
| Request payload 2 (static fields), not submitted | `product_type: monthly_averaged_reanalysis`; `variable: [land_sea_mask, geopotential]`; `year: 1982`; `month: 01`; `time: 00:00`; `data_format: grib`. Both fields are documented as time-invariant, so one month suffices |
| Vintage and as-of rule | Every field must carry `expver` `0001` (final ERA5); any `0005` (ERA5T) field is rejected and re-requested. ERA5T is replaced 2--3 months after each month, so 2024-12 has been final since about March 2025. The CDS serves ERA5, not ERA5.1, for 2000--2006 |
| Terms | The CDS dataset pages state a **CC-BY 4.0** licence (CDS id `cc-by`, revision 1). This differs from the "CDS Terms of Use" link the owner reviewed 2026-08-11. **Owner 2026-10-03: CC-BY 4.0 licence reviewed.** The acceptance date in the CDS profile is not separately recorded |
| Attribution | Required: "Generated using or contains modified Copernicus Climate Change Service information [year]. Neither the European Commission nor ECMWF is responsible for any use that may be made of the Copernicus information or data it contains." Data citations: Hersbach, H., Bell, B., Berrisford, P., Biavati, G., Horányi, A., Muñoz Sabater, J., Nicolas, J., Peubey, C., Radu, R., Rozum, I., Schepers, D., Simmons, A., Soci, C., Dee, D., Thépaut, J-N. (2023), for both datasets with the DOIs above, (Accessed on [date]). Paper: Hersbach et al. 2020, QJRMS, doi:10.1002/qj.3803 |
| Named holder | Christopher Melhauser, existing CDS account (recorded 2026-08-11) |
| Use, retention, distribution | Recorded 2026-08-11: H01-only use, private five-year retention, no redistribution, attribution required. That is stricter than CC-BY 4.0 requires, so it is compatible |

#### MERRA-2

| Field | Draft |
|---|---|
| Collections | `M2IMNPASM` 5.12.4, `instM_3d_asm_Np`, DOI `10.5067/2E096JV59PK7`, for winds. `M2C0NXASM` 5.12.4, `const_2d_asm_Nx`, DOI `10.5067/ME5QX6Q5IGGU`, for `FROCEAN` and `PHIS`. Both from GES DISC |
| Asset rule | 516 monthly granules `MERRA2_<SVv>.instM_3d_asm_Np.YYYYMM.nc4` for 1982-01 -- 2024-12. `SVv` is `100` (1982--1991), `200` (1992--2000), `300` (2001--2010), or `400` (2011--2024). It is `401` for the reprocessed months 2019-04, 2020-09, and 2021-06 -- 2021-09, which are accepted as the current record. Plus the single time-invariant `M2C0NXASM` file, whose exact filename is *to verify* |
| Storage | Full `M2IMNPASM` granules are about 1.2 GB each (GES DISC), roughly 620 GB for 516 months. That exceeded the 250 GiB envelope. **Owner 2026-10-03: retain the full archived granules on the WD external drive ("Put it all on the WD external")**, with no provider-side subset, so the retained asset is the archived granule itself. The envelope change is recorded in section 4 |
| Vintage and as-of rule | Accept the highest available `SVv` per month at request time; record which months are `401`. Record the reprocessing-records PDF date (2026-04-23 at drafting) as the as-of state |
| Terms | GES DISC citation guidelines: data are "available free to the user community"; cite the data set; the GES DISC would appreciate a copy of publications. The NASA ESDS data-use policy page was unavailable to the drafter (*to verify*). **Decision 0011 evidence (owner statement, recorded 2026-10-03):** account holder Christopher Melhauser; account created 2026-10-03; terms [ESDIS Earthdata Login Guidelines, v1.2](https://www.earthdata.nasa.gov/data/earthdata-login/guidance), accepted 2026-10-03; stated restrictions: none. The page returned HTTP 403 to an automated fetch on 2026-10-03, so the URL and version are the owner's record and were not fetched independently. Checked against the H01 intent (H01-only use, private five-year retention, no redistribution): no conflict, so no `revise` is triggered. **This records the evidence, which ends the Decision 0011 exception.** Approving the "NASA GESDISC DATA ARCHIVE" application remains a data-access step, deferred until execution approval. Accessing the collection also requires approving the "NASA GESDISC DATA ARCHIVE" application; that is a data-access step and is not done until execution approval |
| Attribution | "Global Modeling and Assimilation Office (GMAO) (2015), MERRA-2 instM_3d_asm_Np: 3d,Monthly mean,Instantaneous,Pressure-Level,Assimilation,Assimilated Meteorological Fields V5.12.4, Greenbelt, MD, USA, Goddard Earth Sciences Data and Information Services Center (GES DISC), Accessed: [date], 10.5067/2E096JV59PK7". The same form applies for `const_2d_asm_Nx: 2d, constants V5.12.4`, DOI `10.5067/ME5QX6Q5IGGU`. Paper: Gelaro et al. 2017, J. Climate 30, 5419--5454 |
| Use, retention, distribution | **Owner 2026-10-03: H01-only use, private five-year retention, no redistribution, attribution required**, the same as OISST and ERA5. Checked against the Earthdata terms recorded the same day: no conflict |

#### RONI (regime label; added 2026-10-03 under R2(b))

| Field | Draft |
|---|---|
| Collection | NOAA CPC Relative Oceanic Niño Index (RONI) table, ERSST.v6-based, 1991--2020 base period, 1950 onward: <https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/roni/> |
| Asset rule | One copy of CPC's published RONI table, retrieved once at Stage B. Its exact data-file URL is *to verify* from the documentation page; no data file was opened in drafting. Hash it and freeze it; never re-fetch |
| Vintage and as-of rule | Values may change for up to two months after a month ends (CPC notice), so every H01 season through 2024-12 is settled. Record the retrieval date and SHA-256 |
| Terms | The NWS disclaimer, linked from every CPC page (<https://www.weather.gov/disclaimer>, read 2026-10-04): NWS information is "in the public domain, unless specifically noted otherwise". It may be used without charge for any lawful purpose, provided the user does not claim it as their own or imply NWS endorsement. The RONI page states no exception. **Owner 2026-10-04: terms and attribution confirmed.** |
| Attribution | Cite the NOAA CPC Relative Oceanic Niño Index (RONI), with the page URL and retrieval date, and ERSST v6: Huang et al. 2025, J. Climate 38(4), Part 1 doi:10.1175/JCLI-D-23-0707.1 and Part 2 doi:10.1175/JCLI-D-24-0185.1, as linked from the RONI page on 2026-10-04. Full author lists and titles are recorded at Stage B from the journal pages |
| Use, retention, distribution | The same as the other H01 sources: H01-only use, private five-year retention, no redistribution. **Owner 2026-10-04: confirmed.** |

## 2. Provenance and lineage

Attach a versioned DAG and pairwise register for every source, requested asset,
mask, transform, and comparator. The [lineage audit](GF4_DP_01_H01_LINEAGE_AUDIT.md)
supplies the evidence template only; it does not complete any arrow or alter the
following restrictions. Preserve these minimum design restrictions:

| Pair | Existing restriction | Required execution-manifest outcome |
|---|---|---|
| OISST ↔ ERA5 final | `unproven`; never independent validation | Versioned, time-bounded source-family overlap and transform evidence; otherwise preserve `unproven` and make no validation claim. |
| OISST ↔ MERRA-2 | `dependent` for 1982-01 -- 2006-03 and `unproven` from 2006-04, owner-confirmed 2026-10-02 and awaiting independent review (see the drafted evidence below); never independent validation | Versioned prescribed-boundary/input and transform evidence; otherwise preserve `unproven` and make no validation claim. |
| ERA5 final ↔ MERRA-2 | structural sensitivity only; never independent truth | Confirm final/reprocessing, support, and shared-lineage caveats; retain sensitivity-only interpretation regardless of agreement. |
| OISST ↔ RONI (regime label) | `unproven`; expected shared in-situ input families (ICOADS) via ERSST.v6; label only, never an association variable | Document ERSST.v6 inputs (`L-RONI-01`); flag the `ENP`/`SP` circularity, where the Niño 3.4 region lies inside those basins |

### Versioned lineage DAG — instantiated form

Instantiated from the required form in the
[lineage audit](GF4_DP_01_H01_LINEAGE_AUDIT.md). Every angle-bracketed field is
an unfilled evidence slot, not a value to be inferred: replace it with a cited
publisher, exact release/version, applicability dates, source URL, reviewer, and
review date, or leave the governing pairwise restriction in force and stop. No
arrow below describes data that has been accessed, and no arrow may be filled
from a shared provider, grid, citation, or product title.

```text
OISST input stream <platform/feed/version/date range>
  + in-situ QC/bias adjustment <version>
  + satellite processing/bias adjustment <version>
  + Argo use <version>
  + sea-ice input/proxy rule <version>
  -> OISST v2.1 production branch <branch/date range>
  -> H01 SST asset <identifier/checksum after authorized request>
  -> H01 daily-to-monthly transform <version>
  -> H01 basin x ocean-mask summary <crosswalk version>

ERA5 observation/forecast/assimilation lineage <system/version/date range>
  -> ERA5 final pressure-level source <final/expver evidence>
  -> CDS monthly pressure-level delivery <request/asset identifier>
  -> H01 U200/V200/U850/V850 difference transform <version>
  -> H01 basin x ocean-mask summary <crosswalk version>

MERRA-2 observation/GEOS/3D-Var lineage <system/version/date range>
  + prescribed SST/sea-ice source <source/version/date range>
  -> M2IMNPASM 5.12.4 <reprocessing/filename evidence>
  -> H01 U200/V200/U850/V850 difference transform <version>
  -> H01 basin x ocean-mask summary <crosswalk version>
```

#### Arrow evidence register

One row per arrow above. An arrow is complete only when its publisher, exact
cited version/page/section, applicability dates, reviewer, and review date are
all recorded. Any row that is not reviewed holds the pairwise restriction in
force. `evidence drafted` and `owner-confirmed` rows are not complete until reviewed.

| Arrow ID | Arrow | Required evidence | Reviewer / date | Status |
|---|---|---|---|---|
| `L-OI-01` | OISST input stream -> production branch | Platform/feed inventory, in-situ and satellite bias-adjustment versions, Argo use, sea-ice input/proxy rule, applicability dates | AI contributor, drafted 2026-10-01; reviewer `pending` | `evidence drafted` (see below) |
| `L-OI-02` | OISST production branch -> H01 SST asset | Exact v2.1/v2.1a/v2.1b branch, asset listing rule, identifiers, checksums after an authorized request | `unresolved` | `unresolved` — requires authorized request |
| `L-OI-03` | H01 SST asset -> daily-to-monthly transform | Transform ID/version, valid-coverage rule, no-imputation confirmation | AI contributor, drafted 2026-10-01; reviewer `pending` | `owner-confirmed 2026-10-02` — `H01-T-OISST-D2M-v1`; review pending |
| `L-OI-04` | Daily-to-monthly transform -> basin x ocean-mask summary | Ledger ID and crosswalk version from section 3 | `unresolved` | `unresolved` — basin IDs selected 2026-10-01; blocked on the ledger digest |
| `L-E5-01` | ERA5 assimilation lineage -> final pressure-level source | System/version/date range and explicit final vs. ERA5T `expver` evidence | AI contributor, drafted 2026-10-01; reviewer `pending` | `evidence drafted` (see below) |
| `L-E5-02` | Final source -> CDS monthly delivery | Exact request payload, response asset identifiers, as-of cutoff, checksums | `unresolved` | `unresolved` — requires authorized request |
| `L-E5-03` | CDS delivery -> U/V difference transform | Transform ID/version, level-pairing rule, component-vs-magnitude role | AI contributor, drafted 2026-10-01; reviewer `pending` | `owner-confirmed 2026-10-02` — `H01-T-SHEAR-v1`; ERA5 below-ground rule recorded 2026-10-03 (elevation guard, section 3); review pending |
| `L-E5-04` | Difference transform -> basin x ocean-mask summary | Ledger ID and crosswalk version from section 3 | `unresolved` | `unresolved` — basin IDs selected 2026-10-01; blocked on the ledger digest |
| `L-M2-01` | MERRA-2 GEOS/3D-Var lineage -> M2IMNPASM 5.12.4 | System/version/date range, prescribed SST/sea-ice source and version, reprocessing/filename evidence | AI contributor, drafted 2026-10-01; reviewer `pending` | `evidence drafted` (see below); `dependent` OISST ↔ MERRA-2 for 1982-01 -- 2006-03, owner-confirmed 2026-10-02 |
| `L-M2-02` | M2IMNPASM 5.12.4 -> U/V difference transform | Transform ID/version and level-pairing rule | AI contributor, drafted 2026-10-01; reviewer `pending` | `owner-confirmed 2026-10-02` — `H01-T-SHEAR-v1`; review pending |
| `L-M2-03` | Difference transform -> basin x ocean-mask summary | Ledger ID and crosswalk version from section 3 | `unresolved` | `unresolved` — basin IDs selected 2026-10-01; blocked on the ledger digest |
| `L-RONI-01` | ERSST.v6 inputs -> CPC RONI | ERSST.v6 version, in-situ and satellite inputs, base period, and filter (Huang et al. 2025) | `unresolved` | `unresolved` — added 2026-10-03 under R2(b) |
| `L-RONI-02` | CPC RONI table -> H01 RONI asset | Data-file URL, retrieval date, SHA-256 | `unresolved` | `unresolved` — Stage B |
| `L-RONI-03` | H01 RONI asset -> season-year phase labels | Label rule ID `H01-T-RONI-PHASE-v1`: CPC five-consecutive-season classification, ±0.5 °C | `unresolved` | `unresolved` — Stage B |

The prescribed-SST arrow `L-M2-01` is the specific evidence path that could
change the OISST-to-MERRA-2 verdict. Until it is filled with a cited boundary
source and applicability dates, that pair stays `unproven` and no agreement
between the two may be described as independent validation. The evidence
drafted below does exactly that for 1982-01 -- 2006-03.

#### Arrow evidence drafted 2026-10-01

Drafted by the AI contributor on 2026-10-01 from public provider documentation
and peer-reviewed papers only, the same documentary method the
[lineage audit](GF4_DP_01_H01_LINEAGE_AUDIT.md) used on 2026-08-10. There was
no login, terms acceptance, request, data-file access, or directory listing.
No arrow is complete: each still needs the independent reviewer's disposition
and date. Where sources conflict, both are cited and the conflict is left for
the reviewer.

Sources, with the short codes used below:
- **[OI-P]** NCEI OISST product page:
  <https://www.ncei.noaa.gov/products/optimum-interpolation-sst>
- **[OI-M]** NCEI ISO metadata for DOI `10.25921/RE9P-PT57`, last modified
  2026-04-13:
  <https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ncdc%3AC01606>
- **[OI-ATBD]** C-ATBD CDRP-ATBD-0303 Rev. 2, 2013. It describes v2.0:
  <https://www.ncei.noaa.gov/pub/data/sds/cdr/CDRs/Sea_Surface_Temperature_Optimum_Interpolation/AlgorithmDescription_01B-09.pdf>
- **[H21]** Huang et al. 2021, J. Climate 34, 2923--2939,
  doi:10.1175/JCLI-D-20-0166.1:
  <https://repository.library.noaa.gov/view/noaa/33412/noaa_33412_DS1.pdf>
- **[B16]** Banzon et al. 2016, ESSD 8, 165--176:
  <https://essd.copernicus.org/articles/8/165/2016/essd-8-165-2016.pdf>
- **[H23]** Huang et al. 2023, JTECH, doi:10.1175/JTECH-D-22-0081.1:
  <https://repository.library.noaa.gov/view/noaa/48933/noaa_48933_DS1.pdf>
- **[E5-KB]** Copernicus Knowledge Base "ERA5: data documentation", last
  modified 2026-09-08:
  <https://confluence.ecmwf.int/display/CKB/ERA5%3A+data+documentation>
- **[E5-CDS]** CDS dataset page, DOI `10.24381/cds.6860a573`:
  <https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels-monthly-means>
- **[E5-GCR]** WMO LC-GCR "ECMWF: ERA5", last modified 2025-12-16:
  <https://confluence.ecmwf.int/display/GCR/ECMWF:+ERA5>
- **[TM859]** Simmons et al. 2020, ECMWF Tech Memo 859, doi:10.21957/rcxqfmg0
- **[ERA26]** Hirahara et al. 2016, ERA Report Series 26
- **[M2-FS]** Bosilovich, Lucchesi & Suarez 2016, GMAO Office Note 9:
  <https://gmao.gsfc.nasa.gov/pubs/docs/Bosilovich785.pdf>
- **[M2-TM43]** Bosilovich et al. 2015, NASA/TM-2015-104606 Vol. 43:
  <https://gmao.gsfc.nasa.gov/pubs/docs/Bosilovich803.pdf>
- **[G17]** Gelaro et al. 2017, J. Climate 30, 5419--5454. Author manuscript:
  <https://pmc.ncbi.nlm.nih.gov/articles/PMC6999672/>
- **[M2-GD]** GES DISC M2IMNPASM landing page:
  <https://disc.gsfc.nasa.gov/datasets/M2IMNPASM_5.12.4/summary>
- **[M2-REC]** GES DISC "Records of MERRA-2 Data Reprocessing and Service
  Changes", dated 2026-04-23:
  <https://docserver.gesdisc.eosdis.nasa.gov/public/project/MERRA/Records_MERRA-2_Data_Reprocessing_and_Service_Changes.pdf>

**`L-OI-01` — OISST input stream -> production branch.**
- **Branches.**
  - v2.1 replaced v2.0 in April 2020: 1 April per [OI-P], 20 March per [OI-M].
  - For September 1981 -- December 2015, v2.1 SST is v2.0 SST converted to
    NetCDF 4, not reprocessed ([OI-P]; [H21] section 6 and Table 1). No source
    states that `err` and `ice` are also identical.
  - v2.1 differs from 1 January 2016 in five ways ([H21] Table 2): MetOp-B
    replaces NOAA-19; a freezing-point ice proxy; a ship bias of 0.01 °C
    instead of 0.14 °C; ICOADS-D R3.0.2 instead of GTS receipts; and Argo
    above 5 m.
  - Forward-only sub-branches ([OI-P]):
    - **v2.1a**: NOAA ACSPO L3S satellite input from 2021-10-01 ([H23]: from
      November 2021);
    - **v2.1b**: a monthly time-dependent ship bias from 2023-04-01.
- **Satellite input** ([B16] Table 2; [OI-M] lineage; [H21] Table 1).
  Pathfinder AVHRR, one satellite at a time:

  | Satellite | Dates |
  |---|---|
  | NOAA-7 | 1981-08-24 to 1985-01-03 |
  | NOAA-9 | 1985-01-04 to 1988-11-07 |
  | NOAA-11 | 1988-11-08 to 1994-09-13 |
  | NOAA-9 | 1994-09-14 to 1995-01-21 |
  | NOAA-14 | 1995-01-22 to 2000-10-11 |
  | NOAA-16 | 2000-10-12 to 2002-12-31 |
  | NOAA-17 | 2003-01-01 to 2005-06-04 |
  | NOAA-18 | 2005-06-05 to 2006-12-31 |

  From 2007-01, Navy AVHRR MCSST with two satellites at a time: NOAA-17 and
  NOAA-18, then MetOp-A from 2009, then NOAA-19 from 2011-08-16. From
  2016-01, MetOp-A and MetOp-B (v2.1).
- **In situ.** ICOADS R2.4 for 1981-09 to 2006-12; [H21] Table 1 says R2.5,
  which conflicts with its own text and with [B16] and [OI-M]. NCEP GTS
  receipts for 2007--2015; ICOADS-D R3.0.2 plus Argo from 2016-01.
- **Bias adjustment** ([OI-ATBD] section 3.4; [H21] section 2).
  - Buoys are the unadjusted reference.
  - Ship bias: 0.14 °C to 2015, 0.01 °C for 2016-01 to 2023-03, then
    monthly.
  - Satellite bias: corrected by 130 EOT modes on a 2° grid against in situ
    data over ±7 days, separately for day and night and for each satellite.
- **Sea ice** ([OI-ATBD] section 3.3; [OI-M]).
  - Concentration source: NASA GSFC (NSIDC) for 1981--2004; NCEP Grumbine
    analysis from 2005.
  - No concentration data for 1997-12-04 to 1998-01-14, which falls inside
    `T1`.
  - Proxy rule: a regression (applied where ice > 0.5) through 2015; a
    salinity-based freezing point (where ice > 35%) from 2016.
  - [OI-ATBD] section 2.1 says the ice field "should not be used for other
    purposes such as monitoring or modeling". `D1` uses it only as an
    exclusion mask; the reviewer should confirm that is consistent.
- **Production states** ([OI-M]). Preliminary data at 1-day latency, final
  after about two weeks. H01's frozen period ends 2024-12, so it is
  final-only.
- **Error field** ([OI-ATBD] section 3.4.4). A total analysis error standard
  deviation in °C, combining random/sampling and bias error. `D-e1` records
  it as a diagnostic only.

**`L-E5-01` — ERA5 assimilation lineage -> final pressure-level source.**
- **System** ([E5-KB]). IFS CY41R2 4D-Var with 12-hour windows; 137 model
  levels; a 31 km HRES run with a 10-member EDA.
- **Production splices** ([E5-KB] "Production experiments") are possible
  discontinuities:
  - inside `T1`: 2000-01-01, each 1 October 2000--2006, and 2008-01-01;
  - at the `T1`/`T2` boundary: 2010-01-01;
  - inside `T2`: 2015-01-01, 2019-03-01, 2021-09-01, 2022-01-01, and the Cray
    to ATOS move on 2022-10-23.
- **Final versus ERA5T** ([E5-KB]).
  - Final data are `expver` `0001`; ERA5T is `0005`.
  - ERA5T is replaced about 2--3 months after the month. The sources state
    this four slightly different ways.
  - Final differs from ERA5T for 2021-09 -- 2021-12 and for 2024-07 --
    2024-11, after snow-observation corrections. Since H01 ends 2024-12, a
    request must confirm `expver` `0001` for every month, including 2024-10
    -- 2024-12. How a mixed final/ERA5T monthly request is laid out under the
    current CDS netCDF converter is not documented.
- **ERA5.1** ([E5-KB]; [TM859] section 3). The CDS monthly dataset serves ERA5,
  not ERA5.1, for 2000--2006. The ERA5 lower-stratosphere cold bias of that
  period reaches the tropopause, and its radiosonde-fit difference is smallest
  in the 175--225 hPa layer; 850 hPa is unaffected. 200 hPa winds for
  2000--2006 inside `T1` carry this caveat.
- **SST and sea-ice boundary** ([E5-GCR] section 4; [ERA26] Table 4). SST is
  HadISST2.1.1.0 pentad until 2007-08, then OSTIA from 2007-09; sea ice is
  OSI SAF 409a, then OSI SAF operational. SST enters as a prescribed boundary;
  no source read states that in-situ SST is assimilated directly, because
  Hersbach et al. 2020 could not be reached.

**`L-M2-01` — MERRA-2 GEOS/3D-Var lineage -> M2IMNPASM 5.12.4.**
- **System** ([M2-FS] section 1; [G17] section 2). GEOS-5.12.4 with GSI
  3D-Var, a 6-hour cycle, and an incremental analysis update. Output on the
  0.5° × 0.625° grid.
- **Production streams** ([M2-FS] section 5.1; [G17] section 2):

  | Stream | Dates |
  |---|---|
  | `MERRA2_100` | 1980--1991 |
  | `MERRA2_200` | 1992--2000 |
  | `MERRA2_300` | 2001--2010 |
  | `MERRA2_400` | 2011 onward |

  The 2000/2001 splice falls inside `T1`; the 2010/2011 splice is at the
  `T1`/`T2` boundary.
- **Reprocessed months.** These carry `MERRA2_401` filenames ([M2-REC]):
  - 2019-04, M2IMNPASM and other monthly pressure-level collections, to
    redefine below-ground points;
  - 2020-09, all collections (archive date given as 2021-11-05, probably a
    typo);
  - 2021-06 -- 2021-09, all collections, after a buoy virtual-temperature
    error.

  An asset listing rule must accept `401`.
- **Prescribed SST and sea ice — the evidence path that changes a verdict**
  ([M2-TM43] section 8a and Table 8-2; [G17] Table 3).

  | Period | SST and sea-ice source |
  |---|---|
  | 1980--1981 | CMIP (Taylor et al. 2000) anomalies on the Reynolds climatology |
  | 1982-01-01 -- 2002-12-31 | NOAA daily 1/4° OISST, AVHRR-only (Reynolds et al. 2007) |
  | 2003-01-01 -- 2006-03-31 | NOAA daily 1/4° OISST, AVHRR+AMSR-E |
  | 2006-04-01 onward | OSTIA, with an abrupt switch and no blending |

  SST and sea ice always come from the same product. The OISST used is the
  original daily OI v2. That is inferred from the source path cited in
  [M2-TM43] section 8a(1); no document states the version label. Because
  OISST v2.1 SST equals v2.0 SST for 1981--2015 ([OI-P]), MERRA-2 for
  1982-01 -- 2002-12 is forced by the same SST field H01 uses on its OISST
  path.

**Pairwise verdict update.** Proposed 2026-10-01 and owner-confirmed
2026-10-02; it awaits independent review. Both changes are strictly more
restrictive than the previous `unproven`, so neither loosens any rule.

- **OISST ↔ MERRA-2.**
  - `dependent` for 1982-01 -- 2006-03: MERRA-2's lower boundary is OISST
    itself, AVHRR-only to 2002-12 and a sibling AVHRR+AMSR-E variant to
    2006-03. This is all of `E1` and `T1` through 2006-03.
  - `unproven` from 2006-04, when OSTIA is the boundary: shared in-situ and
    satellite source families, with no direct derivation shown.

  A boundary-lineage break at 2006-04 falls inside `T1` and must be listed
  with every `T1` OISST--MERRA-2 result. Agreement in a dependent period
  partly reflects the reanalysis being forced by the compared SST. It is
  never evidence of a physical association beyond that forcing.
- **OISST ↔ ERA5 final.** Stays `unproven`, now with documented partial
  overlap. ERA5's boundary is HadISST2 to 2007-08 and OSTIA from 2007-09, not
  OISST. HadISST2 shares in-situ and AVHRR radiometer families with OISST.
- **ERA5 ↔ MERRA-2.** Structural sensitivity only, now with a documented
  shared OSTIA boundary from 2007-09; MERRA-2 switched to OSTIA in 2006-04.

**Owner request to the independent reviewer (2026-10-02).** Assess how much
the MERRA-2 path still contributes in the dependent span: all of `E1` and `T1`
through 2006-03. Recommend whether those results should be reported, flagged,
or dropped as a predeclared sensitivity. Until the reviewer answers, nothing
about the MERRA-2 path changes.

**Context for `L-E5-03` and `L-M2-02`.**
- **Levels.** 200 and 850 hPa are archived standard levels in both products:
  ERA5 interpolates its 37 pressure levels from model levels in production;
  in M2IMNPASM, 850 hPa is level 7 and 200 hPa is level 23 ([E5-KB];
  [M2-FS] Table 4.1).
- **Grids.** ERA5 on the CDS is a 0.25° grid interpolated by the provider
  from its native TL639 grid, without smoothing. H01 treats the
  provider-delivered grid as native support for that path.
- **Monthly means.**
  - ERA5 `monthly_averaged_reanalysis` is the mean of hourly analyses from
    00 to 23 UTC.
  - M2IMNPASM is a monthly mean of instantaneous fields. Whether it averages
    all eight 3-hourly times is **not confirmed**.
  - The two paths may therefore sample the diurnal cycle differently, which
    is a source-support caveat.
- **Below-ground values.**
  - MERRA-2 marks them undefined, with fill `1e15` ([M2-FS] Table 2.2-1;
    reprocessed for 2019-04).
  - **ERA5 extrapolates them rather than masking them**: winds below ground
    are held at the lowest model level ([E5-KB] Guidelines).
  - So the ERA5 source-support row needs its own declared below-ground rule.
    Over open ocean, 850 hPa is above the surface in a monthly mean, so the
    question is limited to coastal cells.

#### Transform identifiers (owner-confirmed 2026-10-02)

Proposed by the AI contributor on 2026-10-01 for arrows `L-OI-03`, `L-E5-03`,
and `L-M2-02`, and confirmed by the owner on 2026-10-02. They await
independent review. The
identifiers name operations; no code implements them, and none runs before an
execution decision.

| Transform ID | Arrow | Definition | Validity and no-imputation rule |
|---|---|---|---|
| `H01-T-OISST-D2M-v1` | `L-OI-03` | Per native 0.25° cell and calendar month (UTC), the arithmetic mean of the daily `sst` values. The monthly error diagnostic (`D-e1`) is the arithmetic mean of the daily `err` values | A cell-month is valid only if every day of the month is present and no day shows ice (`D1`). Otherwise the cell-month is invalid and is never filled, interpolated, or partially averaged. OISST is an analysed field with values everywhere over open water, so a complete-month rule costs coverage only where ice or a missing file occurs, and it adds no tunable day-count threshold |
| `H01-T-SHEAR-v1` | `L-E5-03`, `L-M2-02` | Per native cell-month, on the provider-delivered grid: ΔU = U200 − U850 and ΔV = V200 − V850, both levels taken from the same monthly-mean record. The secondary magnitude diagnostic \|Δ\| = √(ΔU² + ΔV²) is computed per cell-month, before the basin summary | No vertical interpolation, regridding, or level substitution. A cell-month is invalid if either level of either component is missing or a fill value. MERRA-2 marks below-ground points as fill `1e15`. ERA5 extrapolates below-ground values instead of masking them, so both reanalysis paths apply the 1000 m elevation guard recorded in section 3 on 2026-10-03. The component differences are the primary diagnostics; the magnitude never replaces them |

The same `H01-T-SHEAR-v1` definition is applied separately to each reanalysis
on its own native grid. The two paths are never combined or regridded to each
other.

## 3. Support, design, and uncertainty lock

The [pre-execution design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md) supplies
proposed ledger fields, forward blocks, purge logic, transform/null boundaries,
UQ axes, and abstention controls. The items below remain unchecked until their
exact manifest values are supplied, independently reviewed, and accepted.

- [ ] Versioned basin × ocean-mask/crosswalk ledger, operator order, area
  weighting, sea-ice/missingness rule, and source-native support are attached.
  Scaffolded 2026-08-22 below with the owner-recorded values carried in. Basin
  names, geometry, CRS, ocean-mask semantics, sea-ice/error rule, and operator
  order were selected on 2026-10-01 by owner delegation (see below), and the
  divides passed a coastline check on 2026-10-02. The source-support rows and
  membership rules were recorded on 2026-10-03 by delegation. The *to verify*
  provider details, the frozen static water sets and the ledger digest, and
  independent review remain.
- [ ] Exact development chronology, outer holdouts, inner split, purge/embargo,
  climate-regime treatment, and effective-block threshold are fixed. The owner
  selected these on 2026-09-22 from the documentation-only
  [option set](GF4_DP_01_H01_PREREGISTRATION_OPTIONS.md); the exact values are
  recorded below. The box stays open until the independent reviewer accepts
  them.
- [ ] Seasonal/anomaly/trend policy, diagnostic family, null/comparator,
  multiplicity control, resampling, production-era sensitivity, and abstention
  rule are fixed. The owner selected the multiplicity family and procedure, the
  resampling method, and the abstention/result-class criteria on 2026-09-22;
  they are recorded below. The OISST sea-ice/error rule and production-era
  treatment were selected on 2026-10-01; the era structure itself is cited when
  lineage arrow `L-OI-01` is resolved. The box stays open until the
  independent reviewer accepts the whole set.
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
- FDR `q=0.05` (procedure fixed as Benjamini--Yekutieli by `P5-d`,
  2026-09-22); complete 12-month calendar-year block resampling (block unit
  fixed as the season-year by `P2-a`/`P4`, 2026-09-22); at least 12
  eligible season-years and 10 effective blocks; `0.20` temporal and `0.15`
  source/crosswalk correlation tolerances; and
- fractional-overlap baseline plus centroid and full-cell-containment
  crosswalk sensitivities.

Those choices do not replace the still-required exact basin/ocean-mask
ledger (CRS per owner choice 3), quality/sea-ice field semantics, method
identifiers, and independent review.

### Owner-recorded statistical pre-registration (2026-09-22)

Selected by the owner on 2026-09-22 from the
[pre-registration option set](GF4_DP_01_H01_PREREGISTRATION_OPTIONS.md),
which states the alternatives considered for each line. These values complete
the statistical lock as an owner decision only. They are not independently
reviewed, they authorize no execution, and the hard pre-execution hold is
unchanged.

| ID | Selected | Exact value |
|---|---|---|
| P1 | `P1-a` single forward inner split | Inner fit 1982-01 -- 1989-09; inner tune 1990-04 -- 1996-12; 1989-10 -- 1989-12 purged from fitting and 1990-01 -- 1990-03 embargoed from tuning |
| P2 | `P2-a` season-year blocks, `P2-c` complete season-years only | A `DJF` season-year is labelled by its January year and contains the preceding December; a season-year is eligible only with all three months. Eligible counts follow from the frozen calendar: `DJF` and `MAM` 13 per outer fold, `JJA` and `SON` 14 |
| P3 | `P3-a` no autocorrelation discount | Effective blocks = eligible complete season-years after abstention; the lag-1 autocorrelation of the season-year block means is reported beside it as a diagnostic and never modifies the count or the recorded floor of 10 |
| P4 | `P4` proposed resampling set (selected) | Non-overlapping season-year blocks; 10 000 replicates; 95% percentile interval computed on the Fisher `z` scale and back-transformed; generator PCG64 with a per-stratum seed recorded before execution |
| P5 | `P5-a` primary family, `P5-d` Benjamini--Yekutieli | Controlled family is basin x season x component x outer fold on the ERA5 reference path, season-adjusted transform, Pearson, baseline crosswalk: 8 x 4 x 2 x 2 = 128 tests at `q = 0.05` under Benjamini--Yekutieli. Every other axis -- MERRA-2, other transforms, Spearman, magnitude, crosswalk variants -- is reported unadjusted and labelled a predeclared sensitivity that can never upgrade a result class |
| P5 null | R1, owner-adopted 2026-10-03 | `H01-NULL-BLOCKPERM-v1`: within each stratum, the order of the wind series' complete season-year blocks is permuted relative to the SST series 10 000 times. Two-sided `p = (1 + #{\|r*\| ≥ \|r\|}) / (1 + 10 000)` on the same Pearson statistic and months as the primary estimate. These p-values enter Benjamini--Yekutieli. The `P4` bootstrap remains the interval method. The seed stream is in section 4 |
| P6 | R2 option (b), owner-chosen 2026-10-03; supersedes `P6-a` | A downgrade-only RONI regime sensitivity. Its specifics were drafted and **owner-confirmed 2026-10-03**; see the round-2 review. Leave-one-phase-out (El Niño, La Niña) re-estimates of each primary stratum: a sign flip, or a difference beyond `0.20`, downgrades `replicated descriptive` to `exploratory`; fewer than 8 remaining season-years is reported as not evaluable. Four sources; 14 lineage arrows |
| P7 | `P7` proposed stability set (selected) | Tolerances apply to raw correlation differences, with the Fisher `z` difference reported alongside; sign agreement and interval overlap are both required. Result classes: **unsupported** when coverage is below 90%, or fewer than 12 eligible season-years, or fewer than 10 effective blocks, or a required fold is not evaluable; **exploratory** when supported and surviving Benjamini--Yekutieli control in at least one fold but a tolerance is exceeded, a sign flips, or intervals do not overlap; **replicated descriptive** only when supported in both folds with matching sign, overlapping intervals, temporal difference at most `0.20`, source and crosswalk differences at most `0.15`, and Benjamini--Yekutieli control survived in both folds |

Selecting `P4` makes a deterministic seed scope mandatory before execution; see
section 4. No basin geometry, ocean mask, sea-ice rule, or operator-order
confirmation is selected by the table above: they were selected separately on
2026-10-01 (next subsection).

### Owner-recorded basin/ocean-mask selection (2026-10-01)

Owner choice 3 (support/crosswalk authority). On 2026-10-01 the owner asked the
AI contributor to choose from the
[basin ledger option set](GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md) ("Pick the best
for you") and adopted the result as the owner's choice. The selections and
their rationale are therefore the AI contributor's recommendations, recorded
as an owner determination by delegation. Accountability stays with the owner,
who may revise any line before manifest approval.

This sharpens the disclosed reviewer conflict. The named independent reviewer,
`theonlymuffinbot`, has now also picked the geometry under review. The
reviewer's disposition on this section should be read with that in mind, or
the owner may name a second reviewer for it. Nothing here is independently
reviewed, and nothing authorizes execution; the hard pre-execution hold is
unchanged.

| Sub-decision | Selected | Rationale |
|---|---|---|
| A basin authority | `A1`, repository-declared WGS84 polygons, with the geometry corrections below | No external licence or terms review enters the critical path; immutable and diffable; satisfies the design-lock rule that boundaries are not inferred from a source product or TC record |
| A1 latitude cap | 40° (MED excepted, to 46°N) | Keeps every basin in the band H01 asks about; makes sea ice nearly irrelevant, so `D1` costs little coverage |
| A1 marginal seas | All out: Red Sea, Persian Gulf, Black Sea (with the Sea of Azov), and Sea of Marmara | Each is semi-enclosed, with SST behaviour unlike its open basin, and the wind levels above it are land-dominated. Together the Red Sea and Persian Gulf are roughly 6% of the `NI` water area, and the Black Sea roughly 15% of `MED`, so including them would bias the basin summary |
| A1 NA/ENP divide | Land-path divide (corrected; see below) | A 90°W meridian would put the whole eastern tropical Pacific east of 90°W into `NA`, which is not a sliver |
| A1 South Pacific east of 120°W | Named unsupported region `SEP` | More transparent than silent exclusion: `SEP` appears in reports as unsupported and is never analysed |
| B conventions | Proposed set: EPSG:4326; longitude `[-180, 180)` with antimeridian splits; analytic spherical cell area `R² · Δλ · (sin φ₂ − sin φ₁)` with R = 6 371 008.8 m; WGS84 ellipsoidal area as a declared sensitivity; poles unreachable under the cap | Exact for rectilinear cells; a reviewer can recompute it from the formula alone |
| C ocean mask | `C3`: per-path native validity, plus a reported cross-path valid-area spread per basin × month | Keeps source-native support intact, adds no third-party mask, and makes the mask difference between paths visible |
| C3 spread abstention | None | An abstention tolerance would add a new pre-registered number and amend the `P7` unsupported criteria the owner recorded on 2026-09-22. The spread is reported with every stratum |
| D sea ice | `D1`: exclude a cell-month if the OISST ice field shows any ice on any day of that month | No tunable parameter; under the 40° cap the coverage cost is small. A stratum pushed below 90% coverage is abstained, never relaxed afterwards |
| D error field | `D-e1`: record the OISST error field per basin-month as a diagnostic; never weight or filter by it | Keeps the estimand simple; the error information is preserved for interpretation |
| D production era | Record the OISST v2.1 input-era structure from provider documentation, when lineage arrow `L-OI-01` is resolved. Apply no era adjustment. List every input-system change that falls inside an outer fold with that fold's results, as a stated limitation | The option set requires era treatment under every option; this carries it into the uncertainty statement without assuming stationarity |
| E operator order | Adopt design-lock steps 1--7 unchanged | Already written and reviewable; preserves source-native support |
| E transform placement | `E-a`: summarize to basin-month at step 5, then fit the transform at step 6 on the basin-month series | The analysis unit matches the transform unit; it fits the basin × season estimand and the no-dense-array constraint |

#### Selected basin geometry

These are WGS84 longitude/latitude bounds, closed on both edges. Water a basin
excludes belongs to no basin unless the table names it.

| Basin ID | Name | Latitude | Longitude and exclusions |
|---|---|---|---|
| `NA` | North Atlantic | 0°--40°N | East of the land-path divide. East limit 20°E for 0°--30°N, which is land everywhere north of the Gulf of Guinea and keeps the Gulf of Guinea in `NA`. East limit 6°W for 30°--40°N: the Gibraltar line, so no overlap with `MED` |
| `ENP` | Eastern North Pacific | 0°--40°N | 180° to the land-path divide |
| `WNP` | Western North Pacific | 0°--40°N | East of the NI/WNP divide, to 180°; includes the Gulf of Thailand and the South China, Yellow, and East China Seas |
| `NI` | North Indian | 0°--30°N | 40°E to the NI/WNP divide; includes the Andaman Sea and the Strait of Malacca. Excludes the Red Sea north of Bab-el-Mandeb (about 12.6°N, 43.4°E) and the Persian Gulf west of the Strait of Hormuz (about 26.5°N, 56.4°E); the Gulf of Aden and Gulf of Oman stay in |
| `SI` | South Indian | 0°--40°S | 20°E--135°E |
| `SP` | South Pacific | 0°--40°S | 135°E--120°W, split at the antimeridian into `SP` west (135°E--180°) and `SP` east (−180°--−120°) |
| `SA` | South Atlantic | 0°--40°S | 68°W--20°E; 68°W is inland throughout this range |
| `MED` | Mediterranean | 30°--46°N | 6°W--37°E, excluding 40°--46°N west of 0° (the Bay of Biscay) and all water north-east of the Dardanelles mouth (about 40.0°N, 26.2°E): the Sea of Marmara, Black Sea, and Sea of Azov. The 37°E limit keeps the Gulf of İskenderun |
| `SEP` | South-east Pacific | 0°--40°S | 120°W to the South American coast. **Named unsupported**: not in the reporting family, no ledger row |

Land-path divides. Each must lie wholly on land. A divide that crosses no
water sends every body of water to the same basin wherever its vertices sit on
land. Vertex placement can still move the area split of a source cell that
straddles a narrow isthmus, because the Panama and Kra isthmuses are narrower
than a MERRA-2 cell. Treat the Panama Canal and Lake Nicaragua as land: neither
is ocean in the source masks.

```text
NA/ENP (Pacific side west -> ENP):
(0.0N, 75.0W) -> (7.5N, 76.8W) -> (8.5N, 77.7W) -> (8.8N, 78.3W) ->
(9.2N, 78.9W) -> (9.2N, 79.7W) -> (8.4N, 81.0W) -> (9.0N, 82.8W) -> (9.9N, 83.7W) ->
(12.5N, 85.5W) -> (14.5N, 87.5W) -> (15.0N, 90.5W) -> (17.0N, 93.5W) ->
(18.5N, 97.0W) -> (20.0N, 99.0W) -> (40.0N, 99.0W)

NI/WNP (Andaman and Malacca side west -> NI):
(30.0N, 100.0E) -> (14.0N, 99.0E) -> (10.2N, 98.85E) -> (9.0N, 98.9E) ->
(7.0N, 100.3E) ->
(4.0N, 101.5E) -> (1.5N, 103.9E), then the Singapore Strait cut south along
104.0E to the equator
```

Coastline check, 2026-10-02 (AI contributor, with the owner's permission to
download the reference). The check used Natural Earth 1:10m land polygons,
version 5.1.1:
- file `ne_10m_land.zip`, SHA-256
  `e547d749445eaa0964aba76738090ec88f5e63c4585122170f98c67a7ea922dc`, public
  domain, from <https://naciscdn.org/naturalearth/10m/physical/>;
- held outside the repository and used only for verification. Natural Earth is
  not the boundary authority; `A1` remains the authority.

Method: every divide segment was sampled every 0.005° (about 0.55 km) and
tested point-in-polygon. Results:
- The 2026-10-01 vertices crossed water twice, so one vertex was added to each
  divide:
  - NA/ENP: about 0.005° of the Bay of Panama near 9.02°N, 79.09°W; vertex
    `(9.2N, 78.9W)` added;
  - NI/WNP: about 0.1° of Bandon Bay, Gulf of Thailand, near 9.2--9.3°N,
    99.25°E; vertex `(9.0N, 98.9E)` added.
- The revised divides above lie wholly on land: 10 130 and 5 705 samples, none
  off land.
- The closest approach to a coast, from a 1-in-25 subsample, is about 8 km
  for NA/ENP (near 9.20°N, 78.94°W) and about 4 km for NI/WNP (near 11.67°N,
  98.91°E).
- The other land claims also hold: 20°E for 0°--30°N, 68°W for 0°--40°S, and
  37°E for 30°--40°N have no samples off land.
- Adding these vertices is a ledger revision, not a new owner choice.

The strait cuts (Gibraltar, Bab-el-Mandeb, Hormuz, Dardanelles, Singapore) and the
open-water meridians (180°, 20°E, 135°E, 120°W) are conventions, not land
paths.

Corrections to the 2026-09-20 draft: the option set's draft boxes are not
adopted as written. Its stepped NA/ENP divide crossed water in several places:
- along 78°W at about 2--7°N, offshore of Colombia's Pacific coast;
- in the Gulf of Panama;
- in the Gulf of Fonseca;
- west of 97°W, where it put Tamaulipas and Texas Gulf of Mexico water into
  `ENP`.

The draft also had three other defects:
- its 0° east limit for `NA` left the northern Gulf of Guinea in no basin;
- its `NA` and `MED` boxes overlapped west of 0°, and the `MED` box took in the
  south-east Bay of Biscay;
- its 100°E `NI`/`WNP` meridian put the western strip of the Gulf of Thailand
  into `NI`.

The geometry above corrects each of these.

### Source-support rows and membership rules (2026-10-03)

On 2026-10-03 the owner delegated the remaining non-owner-only ledger
decisions to the AI contributor ("TheOnlyMuffinBot refers to AI so use your
best judgement"):
- the ERA5 below-ground rule;
- the source-support rows;
- the membership partial-cell rule.

They are recorded here as decisions by delegation. Accountability stays with
the owner, and the independent review is still required. Provider facts are
from the 2026-10-01 documentary evidence in section 2. Items marked
*to verify* must be confirmed against the provider documentation, or the first
authorized asset listing, before execution.

#### Source-support rows

| Field | `oisst-daily` | `era5-monthly-200/850` | `merra2-monthly-200/850` |
|---|---|---|---|
| Native grid | 0.25° regular latitude/longitude, cell centres offset by 0.125°; longitudes 0--360 | 0.25° regular latitude/longitude delivered by the CDS, interpolated by the provider from TL639; centres on whole quarter degrees; longitudes 0--360 | 0.5° latitude × 0.625° longitude (361 × 576); centres from −180°; longitudes −180 to 180 |
| Time and calendar | Daily analyses, Gregorian calendar, aggregated to UTC calendar months by `H01-T-OISST-D2M-v1` | Monthly mean of hourly analyses 00--23 UTC (`monthly_averaged_reanalysis`); final ERA5 `expver` `0001` only | Monthly mean of instantaneous fields (`instM`); whether all eight 3-hourly times are averaged is *to verify* |
| Variables and units | `sst` (°C); `err` (°C standard deviation); `ice` (concentration fraction) | `u`, `v` (m s⁻¹) at 200 and 850 hPa | `U`, `V` (m s⁻¹) at `lev` 200 and 850 hPa (levels 23 and 7) |
| Vertical pairing | Surface only | Both levels from the same monthly-mean record; standard archived pressure levels; no vertical interpolation by H01 | Both levels from the same monthly file; no vertical interpolation by H01 |
| Missing and quality semantics | Land is undefined. Ice-affected values are proxies, excluded by `D1`. `err` is a diagnostic only (`D-e1`). Fill and scale attributes are read from the files (*to verify*) | **No fill below ground: ERA5 extrapolates.** Handled by the elevation guard below | Below-ground points are fill `1e15`; any fill makes the cell-month invalid. Version-401 reprocessed months are accepted as the current record |
| Static water definition | A cell is water if `sst` is defined on at least one day of 1982-01-01 -- 2024-12-31. This comes from the data assets themselves, so no extra file is needed | A cell is water if the invariant `land_sea_mask` < 0.5 | A cell is water if the invariant `FROCEAN` ≥ 0.5 (collection `M2C0NXASM`, *to verify*) |
| Additional static asset | None | Invariant `land_sea_mask` and surface `geopotential` from the ERA5 single-levels product | `FROCEAN` and `PHIS` from the MERRA-2 constants collection |
| Coverage period | 1981-09 onward; H01 uses 1982-01-01 -- 2024-12-31 | 1940 onward; H01 uses 1982-01 -- 2024-12 | 1980 onward; H01 uses 1982-01 -- 2024-12 |

The two reanalysis static assets add to the asset lists in owner-only item 2,
the exact terms rows. They are invariant fields from the same providers under
the same terms, and they carry no time dimension.

#### Membership, weight, and denominator rules

1. **Cell footprint.** Each cell is the rectangle extending half a grid
   spacing either side of its centre. Longitudes are converted to
   `[-180, 180)`. A footprint straddling ±180° is split into two rectangles
   before any intersection.
2. **Elevation guard (reanalysis paths).** A cell is excluded from the
   static water set if its surface height exceeds 1000 m. That is surface
   geopotential `z` for ERA5, or `PHIS` for MERRA-2, divided by
   g₀ = 9.80665 m s⁻². The 850 hPa surface lies near 1200--1600 m in monthly
   means across the basins (standard atmosphere about 1460 m), so the guard
   keeps a margin of roughly 200 m or more. It is applied to
   both reanalyses so that the two paths use the same rule. Over open ocean it
   removes nothing. It exists for coastal cells near steep terrain, where ERA5
   would otherwise contribute extrapolated below-ground winds. MERRA-2 fill
   values remain invalid in addition.
3. **Inland and isolated water.** Within each basin polygon, a path's water
   cells are grouped into 8-connected components. A component whose
   polygon-intersected area is below 100 000 km² is dropped. This excludes
   inland lakes inside the basin polygons, the largest being Lake Victoria at
   about 69 000 km², along with any small water body a coarse mask cuts off
   from the sea. Each basin's main ocean component is millions of square
   kilometres, so the threshold cannot remove it.
   Dropped components are listed per path and basin in the support record.
4. **Baseline weight.** For a water cell, the weight is the analytic
   spherical area of its footprint intersected with the basin polygon; for any
   other cell it is zero. Every positive overlap counts in proportion to its
   area, so there is no minimum-overlap threshold.
5. **Crosswalk variants.**
   - Centroid: full footprint area if the cell centre lies inside the polygon.
     Edges are half-open for this test, latitude `[south, north)` and longitude
     `[west, east)`. A centre on a land-path divide goes to the basin east of
     it (R3, 2026-10-03).
   - Full containment: full footprint area if the whole footprint lies inside
     the polygon.

   Both use the same water set as the baseline.
6. **Validity and denominator.**
   - The coverage fraction for a basin × path × month is the summed weight of
     valid cells divided by the summed weight of all static water cells.
   - Below 0.90, the stratum abstains (`P7`).
   - An invalid cell (ice under `D1`, a fill value, or an incomplete month
     under `H01-T-OISST-D2M-v1`) stays in the denominator and leaves the
     numerator. It is never zero-filled or imputed.
7. **Stability.** The static water sets, components, and weights are computed
   once per path and frozen with the ledger digest. They are identical across
   outer folds.

Because the ERA5 below-ground rule is now the elevation guard, the
`L-E5-03` gap noted on 2026-10-01 is closed, pending review. The C3 cross-path
diagnostic still reports the valid-area spread between paths. Most of it now
traces to the three paths' different grids and water definitions, which is
why the spread is reported for every stratum.

### Basin x ocean-mask/crosswalk ledger — scaffold

Structured from the required ledger fields in the
[pre-execution design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md). Owner values
already recorded in the [owner review package](GF4_DP_01_H01_OWNER_REVIEW.md)
are carried in below, together with the 2026-10-01 selection above. No
external geometry or ocean-mask product and no common analysis grid is used:
the selected `A1` and `C3` options add no provenance/terms review.

| Field | Drafted content | Remaining requirement |
|---|---|---|
| Ledger identity | `H01-BASIN-MASK-LEDGER` semantic version, date, and SHA-256 digest to be assigned when the geometry and mask rows are filled | Assign on first complete draft; any geometry, mask, operator, or weight change is a new version requiring review |
| Basin identity and role | `NA`, `ENP`, `WNP`, `NI`, `SI`, `SP`, `SA`, `MED`; reporting stratum and candidate whole-basin holdout roles only; `SEP` named unsupported (selected 2026-10-01) | None beyond review. Boundary authority is the repository-declared table above, never a source product or TC record |
| Season definition | UTC `DJF`, `MAM`, `JJA`, `SON`; fixed before evaluation; no data-driven grouping | Record hemisphere/calendar convention explicitly per basin |
| Geometry reference | Repository-declared WGS84 polygons (`A1`), EPSG:4326, `[-180, 180)` with antimeridian splits, 40° cap (MED to 46°N), selected 2026-10-01; no external product, so no terms review | The immutable vertex table and its digest at the first complete ledger version. The divides passed the 2026-10-02 coastline check |
| Ocean-mask identity and role | `C3`: each path's native water definition (OISST defined `sst`, ERA5 `land_sea_mask` < 0.5, MERRA-2 `FROCEAN` ≥ 0.5); no external mask; cross-path valid-area spread reported per basin × month (selected 2026-10-01; definitions recorded 2026-10-03) | Confirm the *to verify* items in the source-support rows |
| Source-support identity | Three rows (`oisst-daily`, `era5-monthly-200/850`, `merra2-monthly-200/850`) recorded 2026-10-03 by delegation; source-native support only, no regridding, imputation, or pooling | Confirm the *to verify* items, and the two reanalysis static assets in the terms rows |
| Membership rule | Fractional-overlap baseline: weight = spherical area of footprint ∩ polygon for static water cells, no minimum-overlap threshold, antimeridian footprints split, inland and isolated water components under 100 000 km² dropped; centroid and full-containment variants on the same water set (recorded 2026-10-03 by delegation) | None beyond review; fixed across outer folds |
| Weight and denominator rule | Coverage = valid weight / static water weight per basin × path × month; invalid cells stay in the denominator and are never zero-filled; reanalysis elevation guard of 1000 m (recorded 2026-10-03 by delegation) | Compute and freeze the static water sets and weights with the ledger digest |
| Sea-ice and error rule | `D1` any-ice-any-day cell-month exclusion; `D-e1` error field recorded as a diagnostic only; production eras listed as a stated limitation with no adjustment (selected 2026-10-01) | Cite the OISST ice and error field definitions and the era structure (`L-OI-01`); unreviewed handling blocks execution |
| Coverage diagnostic | 90% valid fractional-ocean-area threshold per region x source path x month; a stratum below threshold is abstained, never pooled or imputed | Month-level valid area/count, weighted coverage fraction, and excluded-support reason fields |
| Operator order | Design-lock steps 1-7 adopted unchanged; transforms fitted after the basin-month summary (`E-a`) (selected 2026-10-01) | None beyond review; any reordering is a manifest revision |
| Crosswalk perturbation | Fractional-overlap baseline plus centroid and full-cell-containment sensitivities | Reporting rule for disagreement across the three variants |
| Review record | Independent reviewer: `theonlymuffinbot`, named by owner determination 2026-08-22; disclosed-conflict arrangement accepted by the owner 2026-09-15 | Per-section accept/revise/decline disposition and review date on the completed ledger; the owner's 2026-10-02 request on the MERRA-2 path's dependent-span contribution (section 2) |

#### Ledger row scaffold

One immutable row per basin ID x ocean-mask ID x source-support ID x
crosswalk-version combination that could enter a reported stratum. Basin IDs
follow the 2026-10-01 selection; `SEP` is unsupported and has no row.

| Ledger row ID | Basin ID | Ocean-mask ID | Source-support ID | Crosswalk version | Role | Status |
|---|---|---|---|---|---|---|
| `LR-01`..`LR-08` | `NA`, `ENP`, `WNP`, `NI`, `SI`, `SP`, `SA`, `MED` | `native-oisst` | `<oisst-daily>` | `<crosswalk-vN>` | Reporting / candidate holdout | `unresolved` |
| `LR-09`..`LR-16` | same eight | `native-era5` | `<era5-monthly-200/850>` | `<crosswalk-vN>` | Reporting / candidate holdout | `unresolved` |
| `LR-17`..`LR-24` | same eight | `native-merra2` | `<merra2-monthly-200/850>` | `<crosswalk-vN>` | Structural sensitivity only | `unresolved` |

Twenty-four rows are the minimum at one crosswalk version; each additional
predeclared crosswalk sensitivity multiplies the row count and must be
declared before inspection, not after.

## 4. Reproducibility, retention, and resource lock

The [pre-execution design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md) also
specifies the required manifest evidence for requests/checksums, out-of-Git
retention, environment locking, resource bounds, synthetic controls, and
independent review. A dated [development environment lock](ENVIRONMENT_LOCK.md)
now exists, but it does not create the remaining H01-specific records or
complete the checks below.

- [ ] Manifest/request payloads, checksums, code revision, environment lock,
  deterministic seed scope, and output hashes are specified. Partially drafted
  2026-08-22: the recording format, SHA-256 algorithm (owner-confirmed
  2026-09-15), code revision, and environment lock are specified below. The
  rehearsal's seed scope is recorded as none required, but the owner's
  2026-09-22 resampling selection makes an execution seed scope mandatory and
  it is not yet recorded; request payloads, asset checksums, and output hashes cannot exist
  until an authorized request occurs.
- [x] Owner-approved raw and derived retention locations outside Git, access
  controls, deletion schedule, and no-credential repository policy are set.
  Verified 2026-08-22: `/Volumes/WD/gucm-h01/` existed and was empty; the
  volume reported `FileVault: Yes` and `Owners: Enabled`; the directory was
  mode `700`, owner `melhauserc`. Deletion schedule is five years after
  independent review. No credential, token, raw asset, or derived artifact is
  present in Git; the owner's Earthdata token lives in the git-ignored `.env`
  and is never committed or read by an agent.
  **Re-check 2026-10-03 failed; box reopened.** The volume now reports
  `FileVault: No` and `Owners: Disabled`, `/Volumes/WD/gucm-h01/` does not
  exist, and the volume holds about 1 MB, which suggests it was reformatted.
  The owner then re-enabled encryption and ownership and recreated the
  directory. **Re-verified 2026-10-03 (about 19:55 UTC, read-only, by the AI
  contributor):** the volume reports `FileVault: Yes` and `Owners: Enabled`.
  `/Volumes/WD/gucm-h01/` exists and is empty, mode `700`, owner
  `melhauserc:staff`, with 2.0 TB free. The volume root stays `root:wheel`.
  Re-confirm at execution time.
- [ ] Chunk/tile dimensions, peak memory, intermediate footprint,
  interruption/resume, and cleanup policy are bounded. Drafted in the round-1
  review (2026-10-03); the measured peak memory is a Stage A record under R5.
- [x] A synthetic sparse-safety rehearsal passed without a dense global cube:
  [GF4-A rehearsal record](GF4_A_SYNTHETIC_REHEARSAL.md). This is a process
  control only and supplies no H01 data-bearing authority.
- [x] An independent reproducibility reviewer is named and accepts the review
  plan. Named 2026-08-22 by owner determination: `theonlymuffinbot`.
  Disclosure: the named reviewer is also the AI contributor credited with
  authoring this manifest, the [design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md),
  the [lineage audit](GF4_DP_01_H01_LINEAGE_AUDIT.md), and the
  [GF4-A rehearsal](GF4_A_SYNTHETIC_REHEARSAL.md) that the review covers. Readers
  should weigh the review accordingly. Scientific direction and accountability
  remain with Christopher Melhauser per
  [manuscript attribution](MANUSCRIPT_ATTRIBUTION.md). On 2026-09-15 the owner
  accepted this disclosed-conflict arrangement as sufficient independence for H01
  review; that does not substitute for the reviewer's own acceptance of the
  review plan. **Review plan accepted 2026-10-03:** the owner recorded "theonlymuffinbot
  accepts it", and the reviewer accepts the plan. The plan is the
  per-section accept/revise/decline disposition required by the ledger review
  record and the [design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md), covering:
  - the drafted lineage arrows and the `dependent` verdict;
  - the owner's 2026-10-02 MERRA-2 question;
  - the three content tensions in the
    [documentation review](DOCUMENTATION_REVIEW.md).

  Round 1 of the review was performed on 2026-10-03, with disposition `revise`
  (see the review section below section 4).

### Owner-recorded operational values

- Approved retention location: `/Volumes/WD/gucm-h01/`; Christopher Melhauser
  only; encrypted volume and local-account permissions; retain raw and derived
  artifacts for five years after independent review; no distribution outside
  the approved location.
- Storage envelope change, owner direction 2026-10-03: "Put it all on the WD
  external". The external-storage cap is raised from 250 GiB to 1 TB
  (10¹² bytes), so full MERRA-2 granules can be retained. The AI contributor
  set the figure from the owner's direction: expected need is about 650 GB,
  and the volume showed 2.0 TB free on 2026-10-03. The OISST share is still
  *to verify*. All other envelope terms below are unchanged, and a breach of
  the new cap is still a stop.
- Proposed execution envelope (original): 250 GiB external-storage cap, one worker,
  2 GiB memory ceiling, one UTC day at a time for OISST, one monthly slice at a
  time for ERA5/MERRA-2, and a 10 GiB intermediate-footprint ceiling. Any
  breach is a stop, not an automatic enlargement.
- Environment policy: at each manifest revision, resolve the then-current
  latest compatible Micromamba, Python, and required libraries; verify the
  synthetic rehearsal; then pin the dated, platform-specific lock immutably.
  The current macOS ARM64 reference is [ENVIRONMENT_LOCK.md](ENVIRONMENT_LOCK.md).
  An upgrade requires a new reviewed manifest revision.
- The synthetic-only [GF4-A rehearsal](GF4_A_SYNTHETIC_REHEARSAL.md) passed
  under Decision 0006. It validates only process controls. Its H01-manifest
  binding, code revision, and seed scope are recorded below as of 2026-08-24;
  the independent reviewer accepted the review plan on 2026-10-03 but has not yet
  performed the review, the configuration digest remains pending, and the
  execution per-stratum seeds (owner-confirmed 2026-10-02) await that review.

### Request-payload and checksum recording format

Integrity algorithm: **SHA-256**, matching the
[environment lock](ENVIRONMENT_LOCK.md). The design lock requires an *approved*
algorithm rather than an assumed one; the owner confirmed SHA-256 on 2026-09-15,
and the eventual execution decision carries that confirmation forward. This
settles the algorithm only: nothing below records or implies that a checksum
already exists, and no request or execution is authorized.

Every future request and every future asset gets one record, written to the
approved retention location outside Git. Raw assets, credentials, tokens, and
data-derived artifacts never enter the repository.

| Record field | Content | Rule |
|---|---|---|
| `record_id` | Stable ID, one per request or asset | Immutable once written |
| `h01_role` | OISST context/diagnostic, ERA5 final reference, or MERRA-2 structural sensitivity | Must match the section 1 register |
| `collection_id` / `doi` | Exact collection, release, and DOI | Candidate role is not access authority |
| `request_payload` | Verbatim request as submitted, including variables, levels, period, format, and any server-side selection | Recorded before submission; a changed payload is a new `record_id` |
| `payload_sha256` | SHA-256 of the canonicalized request payload | Binds the record to the exact request |
| `as_of_utc` | UTC timestamp of submission and of provider response | Supports the final-vintage/as-of rule |
| `vintage_evidence` | Final vs. ERA5T `expver`, OISST production branch, or MERRA-2 reprocessing state | An unresolved vintage blocks execution |
| `asset_id` / `filename` | Provider-native asset identifiers as delivered | No renaming before hashing |
| `asset_sha256` | SHA-256 of each delivered file, unmodified | Hash the provider-native bytes before any transform |
| `byte_size` | Exact size in bytes | Cross-check against the provider response |
| `retention_path` | Path under the approved retention location | Never a repository path |
| `verified_by` / `verified_at_utc` | Verifier identity and UTC verification time | Verification is a recorded act, not an assumption |
| `disposition` | `verified`, `mismatch`, or `unresolved` | A mismatch is a stop, not a retry-and-overwrite |

The same record shape applies to derived artifacts, with `derived_from` naming
the parent `record_id` values, plus the transform ID/version and the ledger
version that produced it. Output hashes are recorded on the same schedule.

### Code-revision, environment, and seed-scope binding

Evidence below is verified and reproducible now; it is a process-control record
only and carries no H01 data-bearing authority.

| Binding | Recorded value | Basis |
|---|---|---|
| Code revision | `5c9f1c610625c59500cc92a3a2b39645e7e438ef` | Repository `HEAD` at binding time (rebound 2026-08-24; superseded `b0be6485a7259cf871d833708e4f07a79dacfe3e` from 2026-08-11) |
| Rehearsal module | `scripts/gf4a_synthetic_rehearsal.py`, SHA-256 `d554d66b5f082550b7752207c5a650806a09572f917f12115abda6dd4c3b05da` | Hash of the exact module that produced the control digest; unchanged since 2026-08-11 |
| Rehearsal control digest | `c67c2b8a506fb19f35a82225ca4d54d43073e782ac8705e68eb97c624aaa3c2c` | Recomputed at code revision `5c9f1c610625c59500cc92a3a2b39645e7e438ef` on 2026-08-24 and byte-identical to the value first recorded on 2026-08-11 and reconfirmed during the 2026-08-22 [environment lock refresh](ENVIRONMENT_LOCK.md) |
| Environment lock | `environment/osx-arm64-explicit.lock`, SHA-256 `bb115841a9b867f6c0ddd28ddfaf8ffe427666b2a8cb38ab7ab28a14e0e08c74` | Immutable explicit lock; see [ENVIRONMENT_LOCK.md](ENVIRONMENT_LOCK.md). Rebound 2026-08-24 to the 2026-08-22 refreshed lock; superseded `0832f55e17a6922947dde46c28be5573c5c0f84a26a9ac6fbaa417cc42e272b0` from 2026-08-11 |
| Deterministic seed scope | **None required.** The rehearsal has no stochastic component: no random-number generator, seed, or sampling call exists anywhere in `scripts/` or `run_pipeline.py`. Its output is a pure function of its fixed synthetic declarations | Verified by source inspection, not assumed |
| Resource observations | 64 streamed tile bounds; 6,144-byte upper-bound arithmetic estimate against the declared 2 GiB ceiling; resume index 63; no array allocated, no checkpoint or cache written | Reproduced from the rehearsal result |

Any change to the module, the lock, or the code revision invalidates this
binding and requires a re-recorded digest set. A future H01 execution would add
its own seed scope only if a resampling or perturbation step introduces
stochasticity. That condition is now met: the owner's 2026-09-22 selection of
`P4` in section 3 fixes non-overlapping season-year block resampling with
10 000 replicates under a PCG64 generator, so a deterministic seed scope is
**required** before execution. The generator is recorded; the per-stratum seed
values are not, and they cannot be treated as an execution-time choice. The
crosswalk sensitivities remain the other path that would require one. The
rehearsal binding above is unaffected: it remains a pure function of its fixed
synthetic declarations with no stochastic component.

Correction recorded 2026-09-29: the 2026-08-24 seed-scope row above said no
seed existed in `scripts/`. An unused scaffold constant, `RNG_SEED = 42`, was
present in `scripts/_config.py` from 2026-08-09. Nothing imported it and no
generator or sampling call used it, so the rehearsal's no-stochastic-component
finding and its control digest are unaffected. The constant was removed on
2026-09-29 so that it cannot be mistaken for an H01 execution seed. On the
same date the module hash, control digest, and lock hash above were re-verified
unchanged.

### Execution seed scope (owner-confirmed 2026-10-02)

Proposed by the AI contributor on 2026-10-01, at the owner's request, to meet
the `P4` requirement that per-stratum seeds be recorded before execution.
Confirmed by the owner on 2026-10-02. **Independent review is still
required.** Until then, the "Deterministic seed scope" requirement above is met
by an owner record only.

| Element | Proposed value |
|---|---|
| Seed stratum | Basin × season × outer fold: 8 × 4 × 2 = 64 strata. Component, source path, transform, measure, and crosswalk variant are not part of the stratum |
| Derivation | `seed = int(SHA-256(label)[:32 hex], 16)` with `label` = `GUCM-H\|H01\|block-bootstrap\|v1\|<basin>\|<season>\|<fold>` (pipe-separated), UTF-8, with basin IDs from section 3, seasons `DJF`/`MAM`/`JJA`/`SON`, and folds `T1`/`T2` |
| Generator | `numpy.random.Generator(numpy.random.PCG64(numpy.random.SeedSequence(seed)))`, one fresh generator per stratum × source path × transform × measure × crosswalk result, always constructed from that stratum's seed |
| Draw | `integers(0, n, size=(10000, n))` over the stratum's ordered list of `n` eligible season-year blocks for that result, ordered by season-year |
| Common random numbers | Results in the same stratum reuse the same seed. Where their eligible block lists are identical, they get identical resamples, so paired comparisons (component, path, transform, crosswalk) share draws. Where abstention leaves the lists different, the draws differ, and that is reported |
| Why derived, not chosen | Each seed is a fixed function of its stratum label, so no seed can be picked or re-picked after the data are seen |
| Table digest | SHA-256 of the 64 lines `<basin>,<season>,<fold>,<seed-hex>\n` in the order below: `ff7ad931ba29da6b0d74cfc8aa32eb0c39c8147b5508e14b2c85fa33b4050be6` |
| Test vector | `NA`/`DJF`/`T1` seed `cb2f3a0bf0b563a88bf6f4e4887c3219`; the first `integers(0, 2**63)` draw is `1487729080904687205` under NumPy 2.5.2 from the bound lock |

Seed values (128-bit, hex):

| Basin | DJF T1 | DJF T2 | MAM T1 | MAM T2 | JJA T1 | JJA T2 | SON T1 | SON T2 |
|---|---|---|---|---|---|---|---|---|
| `NA` | `cb2f3a0bf0b563a88bf6f4e4887c3219` | `bd23a8edfa825a327e39bc3c9a253cfb` | `881e69733ae6140266eb8cecc37bf31e` | `3cafb44b03e7ff9bb6596cedb7504d39` | `aaffcf33403e2a38d0e8f7d2c0bcaf9a` | `515aa212cda5198a7f4ef285019b3eac` | `ce308925f18f4dccde5d360b1caf6973` | `2208785e199381d1674bd2af615fc6c5` |
| `ENP` | `95824898682a82fb11949e5914271f33` | `0e5a25fa14a0465600ef69a5fb8b1e8b` | `1f50ff13d99143c61b88e6eaec06741d` | `774d9c6c0a68f624cf9959d57d6ee0d5` | `da77cd0582e2b1f678236e444f13d3b3` | `957b91389b4bdeb8badb41ab040aea24` | `51808963a397f28bcad9940328508e56` | `ca2aefe397eb68b4640b476edee79201` |
| `WNP` | `720e5c95df31e93dc14e83bb13fc2285` | `8a1b1d2b7a91f7553083360f1629a29c` | `edb96e5485d735eb533ff0c238531ea9` | `17e294207181ed7b7e3abba9f482b65c` | `61a1301672975b136419b7d8ef2a9f9b` | `c63d034a0d5beb06983b6a9264ed5948` | `2b05d6564f541a32769b7525395325c9` | `cdad3180c36a1dc1a88a9de3970656a4` |
| `NI` | `3538bcafd79d5a7f89581df50ad75884` | `3e0cbcc5b7ebbbd130776d767cd25c83` | `18751bf53a24628e89d03c702694d5ed` | `526d616da91c7dd162da704fd353b655` | `139f9683be6de8ede23d84df6f48c2c4` | `c98bfe5c509bc08ffd7da040c0ff85cc` | `be39157910dc918c3571ebaae2f43e35` | `31c73c56825031e45fe3aaf40b88ae7b` |
| `SI` | `c120ed50bde642bfea256c18597e5be0` | `8d367f29f50cfba733f389f251a00c83` | `e112ba5a8f96ec159c379ad198c5d81e` | `74f8233a16f9149bc548b4841aca38ea` | `45839e637dad519f78044977e34c712a` | `a3ebfb1df4df81b4e4fe17d017a7e86c` | `c89d75cad3baa2a3531973ed93eb4e88` | `b961486209742f838b4a48da000b1cd5` |
| `SP` | `2a4cf07ed62f1a1fb1e10194fa7fec14` | `156ff6e06fface302faaff59a2b7df6c` | `892548dd256f7f6d487dae023cf6981b` | `6d7d909005cf5f3d564329fe2adfde3d` | `cc3b03311e0ee4aa521e318faf272486` | `0a8ba01c09a4ad44969c9fe749aadb8a` | `fb8707d085a40f5978dd5f29c25c4494` | `68b6e1bfd099d243896ecf8b76f9358b` |
| `SA` | `a270bf71b95b2c2c97e647897b4169f7` | `ecc09efd336b77572287832731007015` | `532c5df74629ec00223fd6afa8b781f6` | `30cca87bc0733e2389da4917a51601e9` | `20f4cf9c6307a9456b7b292fe9ce49fe` | `d96f95089244e0999d4d1c535ea50993` | `cbd873e14aeccc6684657e0c7ec37013` | `dd8970a043ae3636051153c376b1552b` |
| `MED` | `aab7a28402c75b776a37e1389a42c88a` | `01225064bccd21ae8d5cbec2f71cdf63` | `87e4b2db7d93e0326556110729c2fa4f` | `4cd5f82e47c2479274591e94a52944e6` | `e32c8ac386da66409948d84ee2779ee8` | `263b63ea8fc47788ecbe11eaca5a84ce` | `4f0e77023639443911e79cce207a6eeb` | `ee8b2bb6ff217b2331f707a6cbbcd8b4` |

#### Permutation-null seed stream (R1, 2026-10-03)

Uses the same derivation, generator, and stratum as the bootstrap stream, with
`block-permutation` in place of `block-bootstrap` in the label. Each stratum
gets one generator, which draws 10 000 permutations of its ordered eligible
season-year blocks with `permutation(n)`. None of the 64 seeds equals a
bootstrap seed. Table digest, computed the same way:
`ebdeac57acb9da59eab72ebe7fd9629adc54e20bf6e9dcc5020b72e2ac911373`. Test
vector: `NA`/`DJF`/`T1` seed `6bc52e6e12e40544b8ed9b9514ef9a21`, whose first
`integers(0, 2**63)` draw is `3678095313675885141` under NumPy 2.5.2.

| Basin | DJF T1 | DJF T2 | MAM T1 | MAM T2 | JJA T1 | JJA T2 | SON T1 | SON T2 |
|---|---|---|---|---|---|---|---|---|
| `NA` | `6bc52e6e12e40544b8ed9b9514ef9a21` | `c785853c0e7945996cd4add75e6da9b9` | `845a6e8352a03ff80a68e66c058e7e26` | `e497a5a3669c3adcbb8df5b2d8670369` | `889a0fcfe81585b5281d8a5570ebb0a1` | `e0e3bdb3130e9c4993377da4b9e6e887` | `3e6cb32873a3704f520b55f357117633` | `3b36f87bca480c1928f181f8fed0678f` |
| `ENP` | `76226ca4a0d56f10cac10693d86ec5f5` | `cbacb0fa7008619e905b9c3880a73b07` | `fb12ea0bf0aee1e456ea71c2f9c2bc30` | `84716e667cfd2507423c5b9bdd15fa04` | `99cd6c2758a8500a7a4d7fa9ed63b258` | `2afb76ba062b9268e260c8b73d6a58da` | `b6c2b14114c0c62a74d4f79f5d06caaa` | `329de9cbf40c7e4170da56a16dbc30da` |
| `WNP` | `f8b6dec3649a5f1fac0938840b8fd92b` | `3208a9eaba4b67f521a41ade109856eb` | `db41161af0b6a85fc0f13d3d1ca94a30` | `375e717fecd402842ac14c86054d529e` | `a582e86dbc8acd792d04edc30e749601` | `74bc83217f5bece1ab25d6c42f79fbd8` | `7768e2199ac3385be50656610c68981d` | `b149a406ff0fd2f5f853f6a4d003d6f3` |
| `NI` | `2600ff7cd1078ca53d01c3e2d92f2767` | `d246158d5b7fc4969533171b90e5ed04` | `5a12a633ccb025b69ca453eca38fbf30` | `76642e01b80764084315e3982e4d7756` | `047780d10bb1cbb8eeb316032c733169` | `27935746e3d77158e111193d8ff96e20` | `713fdf2b0698cfab4b9b39e6f6ad3133` | `27922a9d424957130aa7fec0b2fd8241` |
| `SI` | `83e4695ecdfec0e21a152bf2063fa06e` | `6a02d8ef7f4f8f5be909c6928e3f0754` | `11380cae4e5ce5f727ee5fcb0a6e4381` | `747055492957b27c4cdbaaa9bc953352` | `8a95d7fcef235bf3fb5e151a07e55c22` | `90d839e09ad1082f095edd12a0932565` | `bafcbe4bdbe770311e8e8a7d59520fdd` | `ef83cfdc5f95367a7dc5591e763db8c0` |
| `SP` | `ccedc25b8e069dcd43d8f31011ae6126` | `c9a479de558196aa761c9de18a7c0fb7` | `e58e3e6ccd57c25fca7f409054078410` | `efbee1f897c5077058d7f7483f953284` | `f935588b19a05ef0c53bef58753858b8` | `5284171efa3523356041ea6467f4d7d3` | `7bbb69b7bfd0625ef17d49495468d504` | `670a8b8dc06ff1e9a27556a944315891` |
| `SA` | `87c2628ec233033bc9a00f2a2f3bc00d` | `625ed5046f6ea34c17999227a9f12a1d` | `47cf40b6f861bcb98fff5e57556b39d4` | `0384a612eb63195df126442b32aab8a4` | `19b65b45e2f5624facf2e3aef190e2b2` | `f91a0b081142011da0d9258f2ab6f8c6` | `dacf09f4ccd00e34bb48c609008ef6de` | `0e00151055d4b203377b6952436aa680` |
| `MED` | `a49f2a8fab473b8258f9a4424a10cd2d` | `68f59dc3e3fa5359aed527fa4c9583a9` | `a68fe39ba2cc2d5083bcc226f3cb5ac8` | `245ed7e25ade0af2e6ecef28eb40fb5f` | `880ff1ddd29aa5a38ebeaf20a00fa37e` | `60ba8e8c693b3d121245fba2a3f4c3a5` | `0549d6d9c5b8f90ba0b37d06d9d5707a` | `ed76d29e0b3159080cdefb296b8cb3c4` |

Any change to the label format, the stratum definition, the generator, or the
draw shape is a new seed-scope version requiring review. It is never an
execution-time adjustment.

## Independent review — round 1 (2026-10-03)

Reviewer: `theonlymuffinbot`, named 2026-08-22. The review plan was accepted on
2026-10-03.

**Conflict disclosure.** The reviewer is the AI contributor that drafted most of
what is reviewed here: the design lock, lineage evidence, transforms, seeds,
geometry, support rows, and membership rules. The owner accepted this
arrangement on 2026-09-15. Read the dispositions with that in mind. This round
deliberately looked for the reviewer's own errors, and two of the findings
below are exactly that.

Method: the full manifest was read on 2026-10-03 against Decisions 0005, 0010,
and 0011, the [design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md), the
[GF3 dependence protocol](GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md), and the
current repository and environment.

**Overall disposition: `revise`.** The manifest is not yet ready for a section 5
decision.
- Two revisions need owner decisions: **R1** and **R2**.
- One needs a staged plan the owner must accept: **R5**.
- The reviewer can make the rest under the 2026-10-03 delegation: **R3**,
  **R4**, and **R6**. These were resolved in this revision.

### Per-section dispositions

| Section | Disposition | Notes |
|---|---|---|
| 1. Source, access, terms | **Accept** | All three terms rows are complete for a pre-request manifest, and the Decision 0011 evidence is recorded. The summary table's "unresolved" status cells are superseded by the 2026-10-03 rows (R4) |
| 2. Lineage DAG and arrows | **Accept** for the six drafted arrows as documentary evidence | Source conflicts are flagged, for example the v2.1a start date, the ICOADS release, and ERA5T latency. None changes a verdict. `L-OI-02` and `L-E5-02` are execution-time records (R6). `L-OI-04`, `L-E5-04`, and `L-M2-03` close at the ledger freeze (R6) |
| 2. Pairwise verdicts | **Accept** | OISST ↔ MERRA-2: `dependent` for 1982-01 -- 2006-03 and `unproven` after. OISST ↔ ERA5: `unproven`, with documented partial overlap. ERA5 ↔ MERRA-2: structural sensitivity only |
| 2. Transform IDs | **Accept with R4** | `H01-T-OISST-D2M-v1` and `H01-T-SHEAR-v1` are well defined; the elevation guard closes the ERA5 below-ground gap |
| 3. Geometry and coastline check | **Accept with R3** | The divides lie on land and the meridian claims hold. The centroid variant needed a boundary tie-break |
| 3. Source-support rows and membership | **Accept with R3 and R6** | The *to verify* items become execution-time checks |
| 3. P1, P2, P3, P4, P5, P7 | **Accept** | Checked against the design lock. The inner split applies the two-sided three-month boundary. The 13/13/14/14 eligible counts reproduce from the fold boundaries and the purge and embargo. Season-year blocks are fixed in advance, which is stricter than a development-selected block length. BY is valid under arbitrary dependence |
| 3. P5 null and p-values | **Revise: R1 (owner)** | The design lock requires a named null and a dependence-preserving calibration for the multiplicity family. The manifest names the BY procedure and a bootstrap *interval* (`P4`), but never states how the p-values entering BY are computed |
| 3. P6 climate regimes | **Revise: R2 (owner)** | See R2 |
| 4. Retention | **Accept** | Re-verified 2026-10-03 |
| 4. Seed scope | **Accept** | The derivation, table digest, and test vector reproduce. R1, if adopted, needs a second derived stream (specified in R1) |
| 4. Code, configuration digest, resources | **Revise: R5 (owner accepts the staged plan)** | No H01 analysis code exists. The bound code revision is the GF4-A rehearsal's. The locked environment has no NetCDF or GRIB reader. The resource bounds are drafted below |

### Owner decisions required

**R1 — null and p-value calibration for the 128-test BY family.** Proposed:
- **Null:** a season-year block permutation within each stratum. The order of
  the wind series' complete season-year blocks is permuted relative to the SST
  series 10 000 times. This keeps within-block dependence and the season
  structure, and breaks only the cross-series alignment the null says is absent.
- **p-value:** two-sided, `p = (1 + #{|r*| ≥ |r|}) / (1 + 10 000)` on the
  Pearson statistic of the season-adjusted series, computed on the same months
  as the primary estimate.
- **Seed:** a separate stream from the bootstrap. Use the same derivation with
  `block-permutation` in place of `block-bootstrap` in the label.
- **Null ID:** `H01-NULL-BLOCKPERM-v1`.

The block bootstrap (`P4`) stays the interval method. Permutation and bootstrap
answer different questions, so both are kept. **`<OWNER: adopt R1 as proposed |
name an alternative>`**

**R2 — climate regimes (`P6-a`) versus accepted GF3 governance.**
- Decision 0005 and [protocol step 5](GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md)
  call for association stability to be evaluated across climate regimes as well
  as time blocks. `P6-a` puts regimes out of scope.
- That is a deviation from accepted governance, so it should be an explicit
  owner decision in the manifest. It should not stand only as a pre-registration
  line.
- Options:
  - **(a) Recommended: a scoped, recorded deviation.** H01 does not evaluate
    regime stability. Every result label carries the qualifier
    "regime stability not evaluated". `T1` and `T2` each span several ENSO
    and PDO phases, but that is stated as context only, never as evidence of
    regime stability.
  - **(b)** Add a predeclared regime sensitivity, such as an ENSO-phase split,
    that can only downgrade a class. That adds an index source with its own
    lineage, which `P6-a` was chosen to avoid.
  - **(c)** Cap H01 at `exploratory`.

**`<OWNER: (a) | (b) | (c)>`**

**R5 — staged execution plan.** A section 5 acceptance should authorize these
stages in order. Each has a stop gate, and each records its bindings before the
next begins.

| Stage | Authorizes | Gate before the next stage |
|---|---|---|
| A — code, no data | Write the H01 analysis code. Test it on synthetic fixtures only, at 100% statement and branch coverage. Add NetCDF and GRIB readers through a new environment lock under the [lock protocol](ENVIRONMENT_LOCK.md). Compute the configuration digest: SHA-256 of a canonical JSON of every frozen value (basins, divides, seeds, thresholds, transforms, family, null) | The code revision, the new lock hash, and the configuration digest are recorded here, and the reviewer accepts them |
| B — static fields | **The owner** runs the two static-field requests (ERA5 `land_sea_mask` and `geopotential`; MERRA-2 `M2C0NXASM`) with his own credentials, using commands the AI prepares. The AI must never use a credential. Then: hash them; compute and freeze the static water sets, components, weights, and vertex table; assign the ledger version and digest | The ledger digest and the dropped-component list are recorded. Arrows `L-*-04/03` close. The *to verify* items for the static fields are confirmed |
| C — dynamic data | The owner runs the OISST, ERA5, and MERRA-2 retrievals into `/Volumes/WD/gucm-h01/`, recording every request and asset in the section 4 record format. Every ERA5 field must be `expver` `0001` | All checksums are recorded. `L-OI-02` and `L-E5-02` close. The remaining *to verify* items are confirmed. Retention is re-confirmed |
| D — analysis | Run the frozen code at the bound revision and configuration digest. Produce results, plus output hashes | Results go to the independent review of outputs before any report |

**`<OWNER: accept R5 as the execution plan | revise>`**

### Resolved in this revision (reviewer, under the 2026-10-03 delegation)

**R3 — centroid tie-break.** ERA5 and MERRA-2 cell centres can lie exactly on
shared basin edges: the equator, 30°N, 40°N, 20°E, 135°E, 180°, and 120°W, and
6°W for ERA5. Under "closed on both edges", such a cell would count in two
basins. For the centroid variant only, edges are now half-open:
- latitude in `[south, north)`;
- longitude in `[west, east)` in the `[-180, 180)` frame;
- a centre exactly on a land-path divide goes to the basin east of it.

The fractional baseline (shared edges have zero area) and the full-containment
variant are unaffected.

**R4 — clarifications.**
1. **Transform mapping.** The design lock's four transform IDs map onto the
   owner's three-member family:
   - Raw → raw;
   - Seasonally adjusted, *and* Trend sensitive → season-adjusted with the trend
     retained;
   - Detrended → season-adjusted plus a development-fitted linear detrend.

   The trend sensitivity is the season-adjusted versus detrended contrast,
   reported for every stratum.
2. **Spatial transfer.** No spatial-transfer check is eligible in H01: every
   estimand is basin-local, and no fitted object moves between basins. The
   design lock's "eligible spatial-transfer checks" condition is therefore met
   vacuously. The candidate whole-basin holdout role is unused in H01.
3. **Coverage and eligibility.** A month below 90% coverage is abstained.
   Under `P2-c`, a season-year with any abstained month is ineligible.
4. **Section 1 summary table.** Its status cells are superseded by the
   2026-10-03 terms rows beneath it.

**R6 — execution-time fields.** These are completed at the R5 stage named, not
before the section 5 decision, and each is a stop gate at that stage:
- request payload records, asset checksums, and `L-OI-02` / `L-E5-02`
  (Stage C);
- the static water sets, ledger version and digest, and `L-OI-04` / `L-E5-04` /
  `L-M2-03` (Stage B);
- the *to verify* provider details (Stages B and C);
- output hashes (Stage D).

### Answer to the owner's 2026-10-02 MERRA-2 question

- **Keep the MERRA-2 path,** with its dependent span flagged.
- In **E1** it only fits transforms, so its dependence affects no score.
- In **T1** (1997-01 -- 2010-12), it is OISST-forced through 2006-03 and
  OSTIA-forced after. Every T1 OISST--MERRA-2 result carries that flag.
- `P5` already makes MERRA-2 an unadjusted sensitivity that can never upgrade a
  class. In `P7`, the source-difference tolerance is a necessary condition, so
  it can only downgrade. Dependence therefore cannot inflate any result class.
- A T1 sub-split at 2006-04 would leave about 9 and 5 season-years, below the
  12-year floor, so it is not added.
- In **T2**, the path is OSTIA-forced and `unproven`, and it carries the most
  information. Dropping it would remove the only structural-sensitivity
  comparison.

### Draft resource bounds (section 4 item; accepted with R5)

**Reads**, all within the 2 GiB memory ceiling:
- **OISST:** one UTC day per read. `sst`, `err`, and `ice` on 1440 × 720 are
  about 12 MB as float32. The per-cell monthly accumulators (sum, count, ice
  flag, error sum) are about 25 MB.
- **ERA5:** one month per read. 4 fields × 1440 × 721 is about 17 MB.
- **MERRA-2:** read only `U` and `V` at the two levels from each granule (about
  3.3 MB), with the HDF5 chunk cache capped at 256 MiB.

**Footprint and recovery:**
- **Peak memory:** measured by the Stage A tests and recorded.
- **Intermediate footprint:** at most 10 GiB under `/Volumes/WD/gucm-h01/work/`.
- **Resume:** per-month outputs are written to a temporary file, then renamed
  atomically. A run resumes at the first month without a verified output record.
- **Cleanup:** `work/` is deleted once the basin-month records are hashed. Raw
  assets are kept five years after independent review.

## Independent review — round 2 (2026-10-03)

Owner decisions recorded 2026-10-03:
- **R1:** adopt as proposed.
- **R2:** option (b).
- **R5:** accepted.

The owner's reply was "R5 - A". The reviewer reads it as accepting the staged
plan. Either reading leaves Stage A as the only stage that can begin, and only
after a section 5 acceptance.

| Item | Disposition | Notes |
|---|---|---|
| R1 null and p-values | **Accept** | Recorded in the section 3 pre-registration table as `H01-NULL-BLOCKPERM-v1`, with its own derived seed stream in section 4. The 64 permutation seeds are distinct from the bootstrap seeds |
| R2 regime sensitivity, option (b) | **Accept** | The specifics below were drafted by the AI contributor and confirmed by the owner on 2026-10-03. The RONI terms row in section 1 was confirmed on 2026-10-04 |
| R5 staged plan | **Accept** | Stages A--D, with the gates in round 1, are the execution plan a section 5 acceptance would authorize |
| R3, R4, R6 | Accepted in round 1 | No change |

**R2(b) specifics (drafted 2026-10-03; owner-confirmed 2026-10-03).**
- **Index.** NOAA CPC **Relative Oceanic Niño Index (RONI)**: a 3-month
  running mean of ERSST.v6 Niño 3.4 anomalies (5°N--5°S, 120°--170°W),
  relative to the tropical mean, on a fixed 1991--2020 base period. Since NWS
  Public Information Statement 26-05, CPC uses RONI for official ENSO
  monitoring. It was preferred to ONI because the relative form removes the
  tropical-mean warming trend across 1982--2024, and its base period is fixed.
  Source pages read 2026-10-03:
  <https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/roni/> and
  <https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/oni/v6/>.
- **Phase label per season-year.** CPC's own classification: El Niño or La
  Niña when the ±0.5 °C threshold is met for at least five consecutive
  overlapping seasons, otherwise neutral. RONI's `DJF`, `MAM`, `JJA`, and `SON`
  values align directly with H01 seasons.
- **Check.** For each primary stratum (ERA5 path, season-adjusted transform,
  Pearson, baseline crosswalk) in each outer fold, re-estimate the
  association twice: once excluding El Niño season-years, and once excluding
  La Niña season-years.
- **Downgrade-only rule.** A `replicated descriptive` result becomes
  `exploratory` if either re-estimate changes sign or differs from the
  full-stratum estimate by more than the `0.20` temporal tolerance. The check
  never upgrades a result and never enters the BY family.
- **Not evaluable.** If fewer than 8 season-years remain after an exclusion,
  that check is reported as "regime stability not evaluable". This adds a
  qualifier and no downgrade.
- **Freezing and lineage.**
  - The RONI table is retrieved once at Stage B, hashed, and frozen. Values
    can change for up to two months after a month ends; H01 ends in 2024-12,
    so its values are settled.
  - New lineage arrows: `L-RONI-01` (ERSST.v6 inputs -> RONI), `L-RONI-02`
    (RONI table -> H01 asset), and `L-RONI-03` (asset -> phase labels).
  - New pair OISST ↔ RONI: `unproven`, with expected shared in-situ input
    families (ICOADS). RONI is a stratifying label only, never an association
    variable.
- **Circularity flag.** The Niño 3.4 region lies inside `ENP` and `SP`. For
  those two basins the label is partly derived from SST in the basin being
  correlated, so their regime checks carry a flag. The rule is downgrade-only,
  so the overlap can only make a downgrade more likely; it cannot inflate a
  class.
- **Scope.** This supersedes `P6-a`. H01 now has four sources and 14 lineage
  arrows. RONI is the GF3 protocol step 5 regime check, so no governance
  deviation needs recording.

**Round 2 outcome: `accept`.** The R2(b) specifics were confirmed on 2026-10-03
and the RONI terms row on 2026-10-04. The manifest is ready for the owner's
section 5 decision. That decision authorizes Stage A only. Every
later stage needs its gate recorded first.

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

### Recorded owner decision (2026-10-04)

> GF4-DP-01-H01 execution manifest: accept exact manifest

Given by Christopher Melhauser on 2026-10-04, recorded at about 20:21 UTC.

The accepted manifest is the text at commit
`0a47a022a834850c6eba1440a763ea3d79c11b37`, with file SHA-256
`40787248e393e96f2887cb63d88eedc92bddf41bc8d7f414ab3ee9f65ce01f6c`. It was the
version accepted by independent review round 2. This section and the status
lines that record the decision are the only edits since. Any later change to
another section is a manifest revision that needs review before it binds.

Under the accepted R5 staged plan, the acceptance lifts the hard
pre-execution hold **for Stage A only**:
- **Authorized:** writing the H01 analysis code and testing it on synthetic
  fixtures only, at 100% statement and branch coverage; preparing a new
  environment lock with NetCDF and GRIB readers under the lock protocol; and
  computing the configuration digest.
- **Still held:** every provider request, credential use, data retrieval,
  cache, and analysis. Stage B starts only after Stage A's gate is recorded
  here (code revision, lock hash, configuration digest, and reviewer
  acceptance) and the owner gives the go-ahead. Stages C and D follow the same
  rule.
- **Never authorized:** an AI agent using a credential. The owner runs every
  provider request himself.

### Stage A gate record (2026-10-05)

Stage A was authorized by the owner's 2026-10-04 section 5 acceptance: H01
analysis code tested on synthetic fixtures only, a new environment lock, and
the configuration digest. No provider data was requested, read, or cached, no
credential was used, and `.env` was never read. Every test builds its inputs
synthetically.

**Bindings.** Any change to a bound value is a new Stage A gate, not an
execution-time adjustment.

| Binding | Recorded value |
|---|---|
| Code revision | `61e0b7f835d72169e818cec59cb3b688d540e330` (`develop`). The H01 sources it holds are the 17 files of `runner.SOURCE_GLOBS`, whose `source_sha256` map has SHA-256 `42eb67c83c220db37c6d0c1a522aba4693e52799072f28ff50b76c852c00d707`. That map is part of every Stage D run identity, so a run cannot resume under different code |
| Environment lock | `environment/osx-arm64-explicit.lock`, SHA-256 `65d50807839b707b34f1de9019c5b08ec284b2673f68b6c093a6f30780cd1d05`, 128 packages. Python 3.12.14; NumPy 2.5.3; SciPy 1.18.1; shapely 2.1.2 (GEOS 3.14.1); netCDF4 1.7.4 (libnetcdf 4.10.1); ecCodes 2.49.0. See [ENVIRONMENT_LOCK.md](ENVIRONMENT_LOCK.md). This supersedes the section 4 rehearsal binding's 2026-08-22 lock for H01 execution |
| Configuration digest | `606a9c0d1fbd749044f4dff452873f77dfed3bca2da47d74fba525b7391dfdef`, the SHA-256 of `scripts/h01/config.py`'s canonical JSON. It covers every frozen value: basins, divides, exclusions, calendar, thresholds, seeds, transforms, family, null, measures, procedures, area models, asset rules, and DOIs |
| Vertex table | `56fc78d1513d4ab724a8d79f1bca405850f4773d332d728ccd49ffc3bad4d369`. The basin, divide, and exclusion vertices are pinned in tests |
| Seed tables | Both match the section 4 digests (`ff7ad931…0be6` bootstrap, `ebdeac57…1373` permutation), checked at every run start |
| GF4-A rehearsal | Module SHA-256 `d554d66b…05da` unchanged; control digest `c67c2b8a…3c2c` reproduced byte-identically under the new lock |
| Peak memory | Production grids (OISST 720 × 1440, ERA5 721 × 1440, MERRA-2 361 × 576), streaming one day or month at a time: about 166 MiB traced peak and 460--510 MiB process maximum resident set, against the 2 GiB ceiling. The probe is a test that fails above the ceiling |
| Tests and coverage | 1 421 tests pass. 100% statement and branch coverage: 3 511 statements and 966 branches over `scripts` and `run_pipeline`, plus 36/6 for the AWS adapter. Ruff and mypy are clean. CI passed on Python 3.10, 3.11, and 3.12 at the bound revision (run `37275064001`). The first gate commit (`8872f64`) failed on Python 3.10: the run identity read `eccodes.__version__`, which differs from the installed distribution when the pip bindings run over a system ecCodes. `61e0b7f` reads distribution metadata instead |

**Additional Stage A deliverables.**
- Three exclusion polygons, checked against the Natural Earth coastline: Red
  Sea, Persian Gulf, and Black Sea/Marmara/Azov. The Bay of Biscay exclusion
  was corrected to the manifest's "west of 0°".
- A Stage D runner (`runner.py`). It verifies every record and checksum, the
  frozen ledger, the approved retention location, and the source and
  configuration digests before any read.
- A ledger freezer for Stage B (`ledger.py`).

**Review history.** Every review was adversarial, and each finding was checked
by two independent skeptics before anyone fixed it.
- **Module reviews:** one per module, six in all. They found 1 critical and
  about 10 major defects, all fixed. The critical one: the ERA5 reader would
  have held about 16 GB in memory.
- **Integration reviews:** three rounds, with 13, 3, and 3 confirmed majors,
  all fixed.
- **Final review:** two rounds. Round 1 confirmed 9 findings, all downgraded
  to minor; round 2 confirmed 2 minor, with every candidate major refuted.
  It converged with no confirmed critical or major finding.

The local gate had been running under a stray `.venv`; that was found and fixed
on 2026-10-04 (see [ENVIRONMENT_LOCK.md](ENVIRONMENT_LOCK.md)).

**Reviewer disposition (`theonlymuffinbot`, 2026-10-05; disclosed conflict:
the reviewer wrote the specification and orchestrated the code): `accept`
Stage A.**

The Stage A deliverables are complete as bound above. Stage B may begin when
the owner gives the go-ahead.

Six items need the owner before Stage D. None blocks Stage B, and the code
keeps the conservative behaviour until each is decided:

| # | Decision | Code's current behaviour | Reviewer recommendation |
|---|---|---|---|
| O1 | When the OISST static water set is frozen. It needs every OISST day, so it cannot be frozen at Stage B as R5 says | Stage D recomputes OISST support from the verified Stage C days and records it | Amend R5: freeze the OISST support as a ledger revision at the Stage C gate, before Stage D |
| O2 | `P7` does not cover a supported stratum whose association survives BY in neither fold | Classed `unsupported`, with reason "no BY-surviving association" | Confirm |
| O3 | The detrended transform is season-adjusted first, then a linear trend is fitted, as the R4 mapping states. A joint fit would remove the small residual trend this sequence leaves in the month means | Sequential, per the manifest | Keep the sequential form; a joint fit would change the estimand |
| O4 | The `C3` cross-path spread statistic is undefined | Max−min across paths of the coverage fraction and of the valid area, per basin × variant × month; all per-path values are emitted | Confirm the coverage-fraction max−min as the reported spread |
| O5 | The WGS84 area sensitivity has no defined scope | Support records for all paths at the baseline crosswalk, and the 128 primaries re-estimated as unadjusted sensitivities | Confirm |
| O6 | Whether Stage D should also refuse to start unless the running sources match the gate-recorded source digest. A resume across a code change is already refused through the run identity | No start-time check | Add the start-time check before Stage D |

**Accepted by the reviewer as interpretations.** These are diagnostic or
engineering choices with no scientific consequence; the owner may revise any
of them.
- The ledger machine format `H01-LEDGER-STATIC-SUPPORT-v1`.
- Inputs must cover exactly the study period, and an empty water set is a
  stop.
- The lag-1 autocorrelation diagnostic uses consecutive season-year pairs
  only.
- The inner-split diagnostic definition.
- Excluded-support reasons are non-exclusive.
- A detrend fit with fewer than two development values is recorded as `NaN`
  rather than raising.
- The analysis-results record ID is to be registered before Stage D.
- The RONI `≥` threshold and the table format are *to verify* at Stage B.

### Stage B go-ahead (2026-10-05)

> Go ahead with Stage B

Given by Christopher Melhauser on 2026-10-05, after the Stage A gate was
recorded. This authorizes R5 Stage B only, and only these actions:
- **The owner** downloads, with his own accounts, the ERA5 static fields
  (`land_sea_mask`, `geopotential`), the MERRA-2 constants file, and the CPC
  RONI table, into `/Volumes/WD/gucm-h01/`. He uses commands and request
  payloads the AI prepares and records first.
- **The AI** hashes and verifies those files and confirms their *to verify*
  details. It then computes and freezes the reanalysis static support in the
  ledger file and records the Stage B gate.

Stages C and D stay held, and an AI never uses a credential.

### Stage A gate revision A.1 (2026-10-05)

**Why the code changed.** While preparing Stage B, the CPC RONI page turned
out to link no text file: the RONI data is published only as an HTML table,
and the span class on each value carries CPC's own episode classification.
Reading it needed bound code to change, which under this gate is a new Stage A
gate, not an execution-time adjustment. Revision A.1 added:
- `readers.read_roni_html`, which rewrites the table as the whitespace table
  that `read_roni_table` already validates;
- `readers.read_roni_html_classes`, CPC's labels, used only for the Stage B
  check and never feeding a result;
- a `read_roni` dispatcher that the runner now uses.

**Review.** An adversarial review used three lenses (HTML parsing, manifest
fidelity, and test adequacy) and two skeptics per finding:
- 10 findings were raised; the confirmed ones were fixed, with tests.
- The parser now closes cells whose optional end tags are omitted, rejects
  multi-column or multi-token cells, and handles character references and
  repeated or trailing header rows.
- One finding was refuted for the real page but hardened anyway: void
  elements such as `<br>` inside a tooltip no longer swallow the rest of the
  cell.

**Format check.** The reader was checked on a copy of the public page fetched
2026-10-05 for format design only. It is not the H01 asset, which the owner
downloads. On that copy, `H01-T-RONI-PHASE-v1` reproduced CPC's published
classes for all 920 seasons, 1950--2026:
- 74 values lie exactly on ±0.5, and CPC classifies them with `≥`;
- a strict `>` rule would disagree on 90 seasons.

This settles the `≥` *to verify* item, pending the same check on the owner's
downloaded asset.

| Binding | A.1 value (supersedes the Stage A row) |
|---|---|
| Code revision | `1fb01636db378de7170e0037dd3dbc4bb38a93e8`; H01 `source_sha256` map SHA-256 `27b45d3a4c34851e1e862b3eebdf0a28c8981664b02512120504c5d1dc92ee37` |
| Configuration digest | Unchanged: `606a9c0d1fbd749044f4dff452873f77dfed3bca2da47d74fba525b7391dfdef` |
| Environment lock, vertex table, seed tables | Unchanged |
| Tests and coverage | 1 474 tests pass. 100% statement and branch coverage, 3 636 statements and 1 022 branches (AWS 36/6). CI passed on Python 3.10--3.12 at the bound revision (run `37316834925`) |

**Reviewer disposition (`theonlymuffinbot`, 2026-10-05): `accept`
revision A.1.** Stage B continues on this revision.

### Stage B progress record (2026-10-11)

This records the Stage B facts established so far. It is not the Stage B gate:
the ERA5 asset record, the ledger freeze, and the gate wait on the owner
items listed at the end.

**Retained assets.** Every file is under `/Volumes/WD/gucm-h01/assets/stage-b/`,
mode 0400, and hashed before any transform.

| Asset | File | Bytes | SHA-256 | As of (UTC) | Record |
|---|---|---|---|---|---|
| ERA5 `z`, `lsm` | `era5/aa4c2d8a1831df56bb763f66c0294b95.grib` | 6 229 656 | `59317e948faa5063071658327793fc193b3ccdf59ebdd46822b680002c3bab1a` | Submission: owner to supply from the CDS. The file was written 2026-10-05T17:16:03Z | `era5-invariants-v1` **not yet written** |
| MERRA-2 constants | `merra2/MERRA2_101.const_2d_asm_Nx.00000000.nc4` | 1 230 995 | `64e8820c2ebb97b38b1d4fc6263c159b49a53fae840326e55459734f8661e953` | 2026-10-07T17:58:09Z / 17:58:13Z | `merra2-constants-v1`, verified |
| CPC RONI table | `roni/cpc-roni.html` | 97 820 | `c3a07a7f28a7d69acef4fe03eb91482b062d1a1d63f462c181b0f5d5d4f23ff8` | 2026-10-05T17:17:02Z / 17:17:08Z | `roni-table-v1`, verified |

***To verify* items now confirmed on the owner's assets.**
- **ERA5.** The file holds exactly two GRIB1 messages, `z` (129) and `lsm`
  (172):
  - both are `class ea`, `stream moda`, `type an`, `expver 0001`, surface,
    `dataDate 19820101`, with no ERA5T field;
  - the grid is regular 0.25°, 721 × 1440, with centres on whole quarter
    degrees and longitudes 0--359.75;
  - the content matches every key of `era5-invariants-request-v1`. That
    recorded payload is the authoritative form of the manifest's draft
    "Request payload 2".
- **MERRA-2.**
  - **Filename:** `MERRA2_101.const_2d_asm_Nx.00000000.nc4`, the only granule
    of `M2C0NXASM` 5.12.4. NASA CMR shows granule `G1277560809-GES_DISC`,
    revision 7 of 2025-04-01. Its listed size, 1.173968315124512 MB, is
    exactly the retained 1 230 995 bytes; no checksum is published. Here
    `101` is the constants file's own stream token; `config.MERRA2_STREAMS`
    covers the wind granules only.
  - **Fields:** `FROCEAN` (units `1`) and `PHIS` (`m+2 s-2`), with fill
    `1e15` and no fill points. The grid is 361 × 576 at 0.5° × 0.625°, with
    longitudes from −180°.
  - **Metadata:** the global attributes `RangeEndingDate 2020-12-31` and
    others are generation metadata of a time-invariant file, not a coverage
    limit for 2021--2024.
- **RONI.**
  - **Data file:** CPC publishes no separate data file. The data-file URL is
    the page itself,
    `https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/roni/`,
    and `cpc-roni.html` is the name the prepared `curl -o` command gave it
    before hashing.
  - **Coverage:** the table holds 920 seasons, DJF 1950 -- JAS 2026, and
    every 1982--2024 season is present and settled.
  - **Labels:** on this asset `H01-T-RONI-PHASE-v1` reproduces CPC's
    published episode classes for all 920 seasons. A strict `>` rule would
    disagree on 90 seasons; 74 values lie exactly on ±0.5. CPC's prose
    states strict `>`, but its published labels follow `≥`, and H01 follows
    the labels. This choice decides 11 of the 108 H01 season-year labels.

**Ledger preview.** The ledger was computed in memory only and not frozen.
For version `1.0.0` dated 2026-10-07, its bytes have SHA-256
`c28a5e98…488a`; the digest changes with the identity the owner assigns.

| Path | Grid | Static water cells | Support SHA-256 |
|---|---|---|---|
| ERA5 | 721 × 1440 | 686 235 | `493f18f5af64…` |
| MERRA-2 | 361 × 576 | 136 938 | `57d4599b2fb1…` |

- **Agreement:** the two paths' basin water areas agree within 1.0% for
  every basin and variant.
- **Rule 3:** every dropped component is below 100 000 km². The ledger
  lists them by centroid, area, and cell count; place names here are
  approximate.
  - On ERA5, the drops are inland or mask-isolated water. The largest are
    Tanganyika (39 cells) and Malawi (38).
  - On MERRA-2, only one component near Lake Maracaibo (3 cells) is dropped.
  - On ERA5, Lake Nicaragua joins the ENP main component through
    8-connectivity across the Rivas isthmus. It is retained as the rule
    requires; only a 3 km² split-cell sliver is dropped in NA.
- **Elevation guard (rule 2):**
  - It removes 157 ERA5 water cells, all inland lakes and none ocean or
    coastal. Within the basins these are Lake Victoria, Kivu, and parts of
    Tanganyika and Mweru in SI, and Qinghai in WNP. Lake Victoria is
    therefore absent from the dropped-component list: the guard removes it
    before rule 3.
  - It leaves every basin weight set byte-identical. The highest retained
    water cell is 531 m.
  - On MERRA-2 it removes nothing.

**Pre-freeze review (2026-10-07).** The review ran five independent lenses
(ERA5, MERRA-2, RONI, ledger, governance), with one or two refuting skeptics
per finding.
- **Blocking finding:** the draft ERA5 `as_of_utc` cited a download
  quarantine stamp of 17:16:04Z. That stamp is not reproducible; the
  retained file's stamp now reads 17:17:54Z, after the move. The ERA5 record
  will instead use the CDS job times read by the owner.
- **Other confirmed findings:** each is either recorded here or listed
  under "Owner items" below.
- **Ledger computation:** reproduced independently, with no defect.

**Deviations and process facts.**
- **ERA5 route:** ERA5 came through the CDS web form into `~/Downloads`. The
  AI hashed it there, moved it into the retention location, and re-hashed it;
  the two hashes are identical.
- **MERRA-2 attempts:**
  - Three owner attempts from 2026-10-05T17:16:52Z returned HTTP 500 and
    retained no bytes. The bearer value was empty because the AI-prepared
    command named `EARTHDATA_TOKEN`, while `.env` defines `EARTH_DATA_TOKEN`.
  - The successful request at 2026-10-07T17:58:09Z used the same payload.
  - A repeated request at 2026-10-07T18:01:46Z could not write: the retained
    file is read-only. Its SHA-256 is unchanged.
- **AI network actions:**
  - One unauthenticated HTTP HEAD request to the GES DISC file URL, which
    returned a 303 and no data. This is outside the listed Stage B actions.
  - Public NASA CMR metadata queries.
  - RONI page fetches on 2026-10-04 16:37Z and 2026-10-05 12:21Z, for
    format design. The 2026-10-04 fetch was omitted from the A.1 record.
    Both copies are byte-identical to the owner's asset and sit in an AI
    scratch directory outside the retention location.
- **Credentials:** no credential was used by an AI, and `.env` was never
  read by an AI.
- **Verification:** `verified_by` `theonlymuffinbot` is the same AI that
  prepared the commands and reviews the gate, under the disclosed-conflict
  arrangement.

**Owner items before the Stage B gate.**
1. **ERA5 job details.** From the CDS "Your requests" page, the submission
   and completion times, the request ID, and whether its API request equals
   `era5-invariants-request-v1`. Any difference needs a new request record
   first.
2. **Ledger identity.** The ledger version and date.
3. **O1.** Freezing the OISST support at Stage B is impossible, because it
   needs every OISST day. The reviewer recommends a new ledger version at
   the Stage C gate. Until O1 is decided, `L-OI-04` stays open and ledger
   1.0.0 covers the two reanalysis paths only.
4. **Scratch copies.** Where the two AI scratch copies of the RONI page go.
   The recommendation is to move them under `/Volumes/WD/gucm-h01/`.
5. **Open RONI items.** The ERSST.v6 attribution details and `L-RONI-01` are
   still open. Record them at the gate or carry them to Stage C.

*Annotation (2026-10-11):* owner item 4 is moot. The AI scratch directory was
cleared by the system's temporary-file cleanup, and a search on 2026-10-11
found no file there with the RONI page's size or content. The owner's
retained asset is the only copy.

### Owner decisions for Stage B (2026-10-11)

> 1.0.0, today's date, and go with your O1 recommendation

Given by Christopher Melhauser on 2026-10-11.
- **Ledger identity:** version `1.0.0`, date `2026-10-11`. This is the
  identity the owner assigned; the freeze uses it even if it runs on a
  later day.
- **O1, accepted as the reviewer recommended.** R5 is amended:
  - The OISST static water set is frozen as a new ledger version at the
    Stage C gate, before Stage D, under the ledger identity row's "new version
    requiring review" rule.
  - Ledger `1.0.0` freezes the two reanalysis paths only.
  - `L-OI-04` stays open until the Stage C gate. This is a decided
    amendment, not a deviation.

The ERA5 asset record, the freeze, and the Stage B gate still wait on owner
item 1 of the progress record: the CDS job details.

### Owner decisions O2--O6 and process choices (2026-10-12)

Given by Christopher Melhauser on 2026-10-12 as selections among the options
the AI listed, each with the reviewer's recommendation first:

| Item | Decision |
|---|---|
| O2 | Confirm: a supported stratum with no BY-surviving association in either fold is `unsupported`, reason "no BY-surviving association" |
| O3 | Keep the sequential detrend (season-adjust, then fit the trend), as the R4 mapping states |
| O4 | Confirm the coverage-fraction max−min as the reported `C3` cross-path spread; valid-area max−min and per-path values are also emitted |
| O5 | Confirm the WGS84 sensitivity scope: support records for all paths at the baseline crosswalk, and the 128 primaries re-estimated as unadjusted sensitivities |
| O6 | Add the start-time source check. Implemented as revision A.2 below |
| `L-RONI-01`, ERSST.v6 attribution | Carried to the Stage C gate; the Stage B gate records them as open |
| Release tag | None for now; `main` and `develop` share the tip without a tag |
| Drafts | The Stage B gate text and the Stage C plan are kept in this manifest as dated drafts, below |
| ERA5 CDS details | The owner will sign in to CDS in Chrome so the AI can read the job page read-only; the AI never enters a login. The built-in browser and Chrome were both signed out on 2026-10-12, and nothing was read |

O1 to O6 are now all decided. Stage D still needs the Stage B and C gates and
the owner's go-ahead.

### Stage A gate revision A.2 (2026-10-12)

**Why the code changed.** Owner decision O6: a Stage D run must refuse to
start unless the running H01 sources match the digest bound at the gate. A
resume across a code change was already refused through the run identity;
this adds a start-time check. It is a bound-code change, so it is a new
Stage A gate.

**What changed (`scripts/h01/runner.py`).**
- `StageDPlan` has a new field `source_sha256`: the SHA-256 of the canonical
  JSON of the `source_sha256` map. The plan file and the owner copy it from
  this gate record.
- `source_digest()` computes it. `run_stage_d` compares it before resolving
  any path or reading any file, and `_identify` compares it again after the
  identity is built, so the recorded identity describes the code that passed.
- The check hashes the files on disk when it runs, not the modules already
  imported; the CLI window between check and import is a few milliseconds.

**Review.** An independent adversarial agent reviewed the commit. It found no
critical or major issue and six minor ones. Fixed: the second check after
input verification (a source edited during verification), the docstring
wording, and tests that demonstrate a changed source map is refused. Noted:
the bound value is only as good as the owner's copy into the plan, which is
the design of O6.

| Binding | A.2 value (supersedes A.1 for the code rows) |
|---|---|
| Code revision | `79842df26ec519f74ad185a1107fabeed09105f4`; H01 `source_sha256` map (17 files) SHA-256 `bd8c8a92d29b95b5386b5a251f53cfb59229de369ec366e8fab363f73387475c`. The A.1 value `27b45d3a…2ee37` is superseded |
| Configuration digest, environment lock, vertex table, seed tables | Unchanged |
| Tests and coverage | 1 478 tests pass. 100% statement and branch coverage: 3 646 statements and 1 024 branches (AWS 36/6). Ruff and mypy are clean. CI passed on Python 3.10--3.12 at the bound revision (run `38333406908`) |

**Reviewer disposition (`theonlymuffinbot`, 2026-10-12): `accept` revision
A.2.** The same AI wrote the change and gives this disposition; the
independent agent's review is the check, and the conflict is the one the owner
accepted on 2026-09-15.

### Stage B gate record — draft (2026-10-12), not a gate

Superseded by the [Stage B gate record (2026-10-14)](#stage-b-gate-record-2026-10-14) below; its `‹pending›` fields are kept as drafted. This is the text the Stage B gate will carry. It is **not** the gate: the ERA5
asset record is not written, the ledger is not frozen, and nothing below binds
until the gate is recorded with the values marked `‹pending›`.

**Bindings to fill at the gate.**

| Binding | Value |
|---|---|
| Stage A code revision | A.2: see the revision A.2 record; source digest `bd8c8a92…475c` |
| Configuration digest | `606a9c0d…dfef`, unchanged |
| Environment lock | `65d50807…1d05`, unchanged |
| Ledger | version `1.0.0`, date `2026-10-11`, covering ERA5 and MERRA-2 only; SHA-256 `‹pending›` (compare with the preview before recording) |
| ERA5 record | `era5-invariants-v1`; `as_of_utc` `‹CDS submission›/‹CDS completion›`; CDS request ID `‹pending›` |
| Assets | The three files of the progress record, with their SHA-256 values |

**Disclosures the gate must state.**
1. The ERA5 response time comes from the CDS job page, not from any file
   stamp; the quarantine stamp 17:16:04Z was rejected.
2. ERA5 came through the CDS web form into `~/Downloads`, then was moved and
   re-hashed (identical hashes).
3. The three MERRA-2 HTTP 500 attempts and the failed repeat, as recorded in
   the progress record; no bytes were retained or changed.
4. One unauthenticated HTTP HEAD request by the AI to the GES DISC file URL,
   and two RONI page fetches (2026-10-04 and 2026-10-05), all outside the
   listed Stage B actions.
5. Lake Nicaragua is retained on the ERA5 path through 8-connectivity; Lake
   Victoria is absent from the dropped list because the elevation guard
   removes it first.
6. The RONI `≥` rule decides 11 of the 108 season-year labels.
7. The AI that verified the assets prepared the commands and reviews the gate,
   under the disclosed-conflict arrangement.
8. `L-OI-04` stays open until the Stage C gate (O1); `L-RONI-01` and the
   ERSST.v6 attribution details stay open until the Stage C gate.

**Reviewer disposition at the gate:** `‹pending›`. The reviewer will not
record `accept` unless the ledger digest is reproduced by a second computation
and the ERA5 job details match `era5-invariants-request-v1`.

### Stage C plan — draft (2026-10-12), not a gate

Nothing here is requested, authorized, or run. It lists what the Stage C
go-ahead would cover, so the owner can review it before giving that go-ahead.
Stage C is "dynamic data" under R5: the owner downloads, an AI hashes and
verifies, and the OISST static water set is frozen as ledger `1.1.0` at the
Stage C gate (O1).

| Source | Scope | Count and size (estimates, to verify) | Access |
|---|---|---|---|
| OISST v2.1 | Final daily files `oisst-avhrr-v02r01.YYYYMMDD.nc`, 1982-01-01 -- 2024-12-31 | 15 706 files; tens of GB | Public NCEI HTTPS; no credential |
| ERA5 winds | Request payload 1 of section 1: `u_component_of_wind`, `v_component_of_wind`, 200/850 hPa, 1982--2024, `time 00:00`, GRIB | 516 months × 4 fields; about 4 GB | CDS, the owner's account; the owner runs the request |
| MERRA-2 winds | `M2IMNPASM` 5.12.4 granules, 516 months, highest `SVv` per month | About 620 GB (owner decision: retain full granules on the WD volume) | GES DISC, owner's Earthdata token (`.env`, `EARTH_DATA_TOKEN`); the owner runs every request |

**Before the go-ahead.**
1. The AI writes a request record for every request, to the retention
   location, before submission (a changed payload is a new `record_id`).
2. Re-check the WD volume: `FileVault: Yes`, `Owners: Enabled`, free space
   against the 1 TB cap, directory mode `700`. A breach of the cap is a stop.
3. The AI prepares the commands: a resumable loop with one file per request,
   atomic rename on success, no overwrite of a retained file, and no
   credential in the command text (the token is read from `.env` inside the
   owner's subshell only).
4. Pre-verification list: exact OISST URL rule and final-versus-preliminary
   name check; ERA5 `expver 0001` on every message; MERRA-2 `SVv` per month
   including the `401` reprocessed months (2019-04, 2020-09, 2021-06 -- 2021-09).

**At the Stage C gate.** The AI hashes every file, writes the asset records,
runs the step 1 checks against the study period, computes the OISST static
water set, and freezes ledger `1.1.0` with it. Open items to close or carry:
`L-OI-04`, `L-RONI-01`, the ERSST.v6 attribution details. The gate then waits
for the owner's Stage D go-ahead.

Stage D stays held. It also needs the run plan with the ledger digest and the
source digest of revision A.2 (or later), the `StageDPlan` `source_sha256`
field, and the owner's go-ahead.

### Stage B gate record (2026-10-14)

Stage B was authorized by the owner's 2026-10-05 go-ahead: the owner downloads
the ERA5 static fields, the MERRA-2 constants file, and the CPC RONI table; an
AI hashes and verifies them, freezes the reanalysis static support in the
ledger, and records this gate. This record fills in the draft above. No
credential was used by an AI, and `.env` was never read.

**ERA5 job details.** The owner signed in to the CDS in the built-in browser
pane on 2026-10-14, and an AI read the "Your requests" page read-only. It
entered no login, used no API key, and downloaded nothing, including the
receipt.
- **Request ID:** `30b90352-fe05-406b-a998-41a2e67f6ce9`; status Successful,
  duration 00:00:22.
- **Times:** submitted 2026-10-05 1:11:51 pm, ended 1:12:14 pm, in the
  browser's `America/New_York` time (UTC−4). In UTC: **17:11:51Z and
  17:12:14Z**. The page shows no zone label. The conversion is consistent
  with the file: it was written 17:16:03Z, four minutes after the job ended,
  and the RONI download followed at 17:17Z. Read as UTC, the job would have
  ended four hours before the file existed.
- **Request:** the page lists dataset "ERA5 monthly averaged data on single
  levels", time 00:00, year 1982, month January, variables geopotential and
  land-sea mask, GRIB, monthly averaged reanalysis, unarchived. It equals
  `era5-invariants-request-v1` on every field, so no new request record was
  needed.

**Records written (read-only, `/Volumes/WD/gucm-h01/records/`).**

| Record | State |
|---|---|
| `era5-invariants-v1` | Written 2026-10-14T12:34:05Z, `verified`; `as_of_utc` `2026-10-05T17:11:51Z/2026-10-05T17:12:14Z`; asset `aa4c2d8a…grib`, 6 229 656 bytes, SHA-256 `59317e94…3bab1a`, re-hashed at verification |
| `merra2-constants-v1`, `roni-table-v1` | As in the progress record |

**Ledger.** `/Volumes/WD/gucm-h01/ledger/h01-basin-mask-ledger-1.0.0.json`,
written once, mode 0400, 2026-10-14T12:34:59Z by
`python -m scripts.h01.runner --stage-b`.

| Binding | Value |
|---|---|
| Ledger | `H01-BASIN-MASK-LEDGER` version `1.0.0`, ledger date `2026-10-11` (the owner's identity), SHA-256 `ed13a38b1723dc9694110ccf69901fd6c877ee83359a495a6bfd05ba23fb99b3`, 32 858 bytes |
| Paths | ERA5 721 × 1440, 686 235 static water cells, support SHA-256 `493f18f5af64a4e18f91ef98b0ce2705a45be061a82cdb9c92c4e778f82d41e8`; MERRA-2 361 × 576, 136 938 cells, support SHA-256 `57d4599b2fb1ab4ca86f2ffb2b24122c8ed6d1fd9f4bbc6f9a4e59a2693ca29d`. OISST is not in this version (O1) |
| Vertex table, configuration digest | `56fc78d1…d369`, `606a9c0d…dfef`, unchanged |
| Code at the freeze | `131645b8233bcaeaff321e49b98079cb9e8bc5a2` (`develop`); `source_sha256` map digest `bd8c8a92d29b95b5386b5a251f53cfb59229de369ec366e8fab363f73387475c` (revision A.2); environment lock `65d50807…1d05` |

**Reproduction.** A second computation from the retained records, run
independently of the freeze, reproduced the progress record's preview:
- the ledger for the 2026-10-07 identity has SHA-256 `c28a5e98…488a`, as
  previewed;
- the water-cell counts and both support digests equal the preview;
- the frozen ledger parses and `check_support` accepts both paths' support
  recomputed from the retained files.

**Disclosures.** All of the draft's items stand, and these are added:
1. The CDS times were read from a signed-in browser session by an AI, not by
   the owner, as the owner chose on 2026-10-12. This differs from "the owner
   runs every provider request" only in being a read of the owner's own job
   page; no request was submitted. The session remains signed in in the
   built-in browser pane until the owner signs out; an AI never signs out.
2. The time zone is inferred from the browser, as stated above.
3. The earlier attempts to read the CDS (2026-10-12 to 2026-10-14) found it
   signed out and read nothing.
4. The AI verifier is the AI that prepared the commands (disclosed conflict).
5. Open, carried to the Stage C gate: `L-OI-04` (the OISST support, O1),
   `L-RONI-01`, and the ERSST.v6 attribution details.

**Reviewer disposition (`theonlymuffinbot`, 2026-10-14): `accept` Stage B.**
The conditions in the draft are met: the ledger digest was reproduced by a
second computation, and the ERA5 job matches `era5-invariants-request-v1`.

Stage B is complete. Stage C, the OISST, ERA5 wind, and MERRA-2 wind
downloads, stays held until the owner gives the go-ahead. The Stage C plan
draft above is the plan to review.

### Stage C go-ahead (2026-10-14)

> Go ahead with Stage C

Given by Christopher Melhauser on 2026-10-14, after the Stage B gate was
recorded. This authorizes R5 Stage C only, and only these actions:
- **The owner** runs the OISST, ERA5-wind, and MERRA-2-wind retrievals into
  `/Volumes/WD/gucm-h01/`, with his own accounts, using commands and request
  payloads the AI prepares and records first. OISST needs no credential. The
  MERRA-2 commands read the Earthdata token from `.env` inside the owner's
  subshell. The ERA5 request is the owner's CDS request.
- **The AI** writes a request record for every request before it is
  submitted, hashes and verifies every retained file, checks the *to verify*
  items, writes the asset records, computes the OISST static water set, and
  records the Stage C gate with ledger `1.1.0` (O1). Closing `L-OI-02`,
  `L-E5-02`, and `L-OI-04`, and re-confirming retention, are gate items.

The Stage C plan draft above stands as the plan. Stage D stays held, and an
AI never uses a credential.

### Stage C progress record (2026-10-14)

**Prepared by the AI, before any request.** No provider request, credential,
or download was made by an AI.
- **Request records.** 16 223 section 4 records, written once and read-only to
  `/Volumes/WD/gucm-h01/records/` by `python -m scripts.h01_stage_c requests`
  (module `scripts/h01_stage_c.py`, outside the bound H01 source set):
  - 15 706 OISST days, `oisst-YYYYMMDD-request-v1`, each a GET of the final
    file `oisst-avhrr-v02r01.YYYYMMDD.nc` from the NCEI HTTPS directory of its
    month;
  - 516 MERRA-2 months, `merra2-YYYYMM-request-v1`, each a GET of the
    granule `MERRA2_<SVv>.instM_3d_asm_Np.YYYYMM.nc4` from GES DISC, with
    `401` for 2019-04, 2020-09, and 2021-06 -- 2021-09; the bearer token is
    named, never recorded;
  - one ERA5 request, `era5-winds-request-v1`: request payload 1 of
    section 1, payload SHA-256
    `35b05b1a631e371a3d9200b16bd886797870d04fa4eb2ea0d3b621fa36e31c20`. If
    the CDS refuses it as too large, the owner stops; a split is a new payload
    and new records first.
- **Owner-run fetch.** `scripts/h01_stage_c_fetch.sh` reads a `URL DESTINATION`
  list and writes each file to `.part`, makes it read-only, then renames it, so
  a file at its final name is complete; a destination that exists is never
  touched. The lists are `/Volumes/WD/gucm-h01/stage-c-oisst.list` (15 706
  lines) and `stage-c-merra2.list` (516 lines).
- **Volume re-check (2026-10-14):** `FileVault: Yes`, `Owners: Enabled`,
  2.0 TB free against the 1 TB cap, `/Volumes/WD/gucm-h01` mode 700.
- **Tests:** the module and the script are covered at 100% statement and
  branch coverage; the script is tested against `file://` URLs.

The URL rules are the owner's to confirm on the first file of each list: a
404 on the first OISST or MERRA-2 file means the rule is wrong, and nothing
else is fetched until the record and list are corrected first.

### Stage A gate revision A.3 (2026-10-14)

**Why the code changed.** Owner decision O1 freezes the OISST static water set
as a new ledger version at the Stage C gate, and Stage D must then run only
under a ledger that froze it. Under this gate that is a bound-code change, so a
new Stage A gate, not an execution-time adjustment.

**What changed** (`scripts/h01/ledger.py`, `scripts/h01/runner.py`):
- `ledger_document` can freeze the OISST path. Its source entry is one digest
  of every study day, its record ID, and its file's SHA-256 (`oisst_source`),
  so any other, missing, added, or changed OISST file is a different source.
  Without OISST days it writes the Stage B ledger unchanged: the real ledger
  `1.0.0` is reproduced byte for byte (SHA-256 `ed13a38b…99b3`).
- `freeze_stage_c_ledger` and `--stage-c` (plan: `StageCPlan`, the Stage B
  fields plus the OISST record IDs). Every record is verified, and the study
  period, final names, and distinct files are checked, before any provider file
  is read.
- Stage D now requires a ledger that freezes all three paths, checks the
  plan's OISST files against it at operator step 1, and checks the OISST
  support recomputed after pass 1 against it before any basin-month.
- The configuration digest does not change: the ledger format is not a
  configuration value.

**Also prepared, outside the bound source set:** `scripts/h01_stage_c.py` now
verifies the retained files (hash, bound-reader check, one verified asset
record per file, ERA5 from the CDS job details) and writes the Stage C plan;
the fetch script logs each file's download start and end in UTC, which become
the records' `as_of_utc`.

**Review.** An independent adversarial agent reviewed the change. It found no
critical issue and no way for Stage D to start under unfrozen OISST files or
support. Fixed: tests that make each of the two new Stage D checks fail,
a strictly-increasing-days check in `oisst_source`, and stale docstrings.
Noted, not changed: `check_support` checks the paths it is given, so
completeness rests on `_static` making both calls (now tested); nothing stops
a plan from reusing a ledger version string, which the bound ledger digest and
the three-path requirement make harmless for Stage D.

| Binding | A.3 value (supersedes A.2 for the code rows) |
|---|---|
| Code revision | `e12fedd5165cc237a13ffa51b866bc16c6b8d71b`; H01 `source_sha256` map (17 files) SHA-256 `6bf6e452ade4507611beb4597c1a54755ec227d0c42b5fa19dcf67b78428f470`. The A.2 value `bd8c8a92…475c` is superseded |
| Configuration digest, environment lock, vertex table, seed tables | Unchanged |
| Tests and coverage | 1 512 tests pass. 100% statement and branch coverage: 3 900 statements and 1 100 branches (AWS 36/6). Ruff and mypy are clean. CI passed on Python 3.10 and 3.12 at the bound revision (run `38598188749`) |

**Reviewer disposition (`theonlymuffinbot`, 2026-10-14): `accept` revision
A.3**, under the same disclosed conflict as A.2 (the author gives it; the
independent agent's review is the check). A Stage D plan binds the A.3
`source_sha256` digest, not the A.2 one.

### Stage C gate record (2026-10-29)

The Stage C gate, recorded by the AI that verified the assets (a disclosed
conflict; see the disclosures below). It binds the values in the table. It
authorizes nothing by itself: Stage D still needs the owner's separate go-ahead.
Stage C is complete: every OISST day, MERRA-2 month, and the ERA5 winds file is
retained and verified, and ledger `1.1.0` is frozen.

**Bindings.**

| Binding | Value |
|---|---|
| Code | Stage A revision A.5 (`299dbe9634d77d1f675f2543aadfe23fd288b3ea`, source digest `0be2d5c7…03bd`), the code that froze the ledger |
| Request records | 16 223, written 2026-10-14 before any request; no new record was needed |
| OISST | 15 706 files (1982-01-01 to 2024-12-31), 15 706 verified records `oisst-YYYYMMDD` (15 705 written 2026-10-21 and the 2026-10-14 sample day); 26 200 569 594 bytes; download times from the fetch log (owner's computer clock, 2026-10-20 13:38Z to 14:39Z) |
| MERRA-2 | 516 granules, 516 verified records `merra2-YYYYMM` (515 written 2026-10-21 and the 2026-10-14 sample month); streams as the section 1 rule (`401` for 2019-04, 2020-09, and 2021-06 -- 2021-09, as the logs show); 645 571 342 392 bytes (about 645.6 GB) |
| ERA5 winds | `era5-winds-v1`, CDS request ID `696fe795-4113-457e-b06d-6ce9e47267a2`; submitted 2026-10-26T14:18:52Z, completed 2026-10-26T14:26:36Z (the CDS page showed 10:18:52 and 10:26:36 US Eastern time, EDT, UTC−4, confirmed by the owner); file `f05ea431af4624ecb31b5fcfc3856472.grib`, 4 286 077 632 bytes, `expver 0001` on every message and exactly the 516 study months in order (the bound reader refuses anything else); the request on the CDS page matched `era5-winds-request-v1` field for field |
| Ledger `1.1.0` | SHA-256 `ded2f169f01ae62d262b1bf130b986253661b280f6428bce83c948f92d93a55b`, dated 2026-10-26 (the day of the freeze); configuration digest `606a9c0d…dfef` and vertex table `56fc78d1…d369` unchanged; ERA5 and MERRA-2 entries equal ledger `1.0.0`'s (`compare-ledgers`: 0 differences, run 2026-10-29); OISST water cells 691 150, support SHA-256 `2ca8c3a4268dea51c5a2b15471065e791e39310644e9fe1263b4d0ad0bc89da3`; dropped components: MED 1 (4 cells, 2 429.6 km², 38.19°N 22.56°E), NA 1 (4 cells, 2 671.9 km², 30.19°N 90.13°W), SA 1 (4 cells, 3 091.1 km², 0.13°S 50.25°W), WNP 1 (4 cells, 3 194.8 km², 34.22°N 133.42°E); none in ENP, NI, SI, SP |
| Second computation | The ledger was computed a second time on 2026-10-29 from the same plan (written to `/Volumes/WD/gucm-h01/ledger-check/`): byte-identical to the first (`cmp`), SHA-256 `ded2f169…a55b` |
| Retention | Volume re-check 2026-10-29: FileVault on, ownership enabled, `gucm-h01` mode `700` (`drwx------`), about 676 GB held under the 1 TB cap, 273 GiB free on the 1.8 TiB volume |

**Items the gate closes.** `L-OI-02` and `L-E5-02` (request and checksum
records) close: every record is verified. `L-OI-04` closes with ledger `1.1.0`.
`L-RONI-01` and the ERSST.v6 attribution details close here: the owner decided on
2026-10-14 to supply the details for the gate record (Huang et al. 2025, Parts 1
and 2, with full author lists and titles; recorded below). The *to verify* items
were confirmed on the files: the OISST `ice` convention for `D1` holds (finite
only where above 0, on the sample day and on 61 days spread over 1982--2024;
8.2 million finite cells, minimum 0.01), the OISST `err` field is finite
wherever `sst` is finite and non-negative (20 sampled days, 0.11 to 1.45), and
the MERRA-2 `401` months are the ones the section 1 rule names. The MERRA-2
`valid_range` reader warning ("invalid value encountered in cast", "valid_range
not used") appeared in all 24 sampled months and changes no value. The reader's
"*to verify* at Stage C" note in `scripts/h01/readers.py` stays as written, since
the bound source is frozen; this record is the confirmation. The owner's check of
the ERSST.v6 citations against the journal pages (the AMS pages refused the
AI) remains open and does not block the gate.

**ERSST.v6 attribution, fetched 2026-10-16 for the gate record** (public
Crossref metadata for each DOI, cross-checked against the NCEI ERSST product
page's citation, read by the AI at the owner's request; the owner confirms
against the journal pages before the gate). The AMS journal pages returned
`403` to the AI, which did not try to get round that. Crossref and the NCEI
page agree on authors (NCEI gives initials: Huang, B., X. Yin, T. Boyer,
C. Liu, M. Menne, Y. D. Rao, T. Smith, R. Vose, H.-M. Zhang), volume, pages,
and year. Differences, none changing the citation: NCEI punctuates the titles
"Version 6 (ERSSTv6): Part I. An Artificial Neural Network Approach" and
"Part II. Upgrades on Quality Control and Large-scale Filter"; OpenAlex spells
some given names with other middle initials (Matthew J. Menne, Thomas M.
Smith, Russell S. Vose) and gives 2025-01-13 as the Part II online date, where
Crossref gives the 15 February 2025 issue date. The owner chose, on 2026-10-16, the NCEI
initials form for the gate record; the Crossref full names below are kept for
identification. Authors, in order,
for both parts: Boyin Huang, Xungang Yin, Tim Boyer, Chunying Liu, Matthew
Menne, Yuhan Douglas Rao, Thomas Smith, Russell Vose, Huai-Min Zhang.

| Part | Title | Citation |
|---|---|---|
| 1 | Extended Reconstructed Sea Surface Temperature, Version 6 (ERSSTv6). Part I: An Artificial Neural Network Approach | *J. Climate* 38(4), 1105--1121, 2025, doi:10.1175/JCLI-D-23-0707.1 |
| 2 | Extended Reconstructed Sea Surface Temperature, Version 6 (ERSSTv6). Part II: Upgrades on Quality Control and Large-Scale Filter | *J. Climate* 38(4), 1123--1136, 2025, doi:10.1175/JCLI-D-24-0185.1 |

**Disclosures to state.**
1. The URL rules were prepared from public documentation and confirmed by the
   owner's first-file checks. Files that needed a second attempt: MERRA-2
   `198504` and `200712` failed in the first run and were fetched on the owner's
   rerun; the two first-file sample days (`oisst 19820101`, `merra2 198201`)
   were fetched again without need, with identical sizes.
2. Download times come from the owner's computer clock through the fetch log,
   not from the providers. The ERA5 job times come from the CDS page (US Eastern
   time, converted to UTC) as the owner reported them.
3. The AI verifier is the AI that prepared the commands (disclosed conflict).
4. Any AI network action. Two so far. On 2026-10-16, at the owner's request,
   the AI read public Crossref, OpenAlex and NCEI product-page metadata for
   the two ERSST.v6 DOIs (no credential, no provider data file; the AMS
   journal pages refused it with `403`). On 2026-10-21, at the owner's request,
   the AI ran the public OISST fetch script (no credential) twice: once in the
   owner's terminal panel, which only skipped files the owner's own run had
   already retained, and once for the single sample day `19820101`, which it
   deleted and fetched again (same size, 1 711 365 bytes) on the mistaken belief
   that `verify` needed a fetch-log line for it; the 2026-10-14 record of that day
   was kept and its hash re-checked. Nothing else is planned.
5. Ledger version `1.1.0` was proposed by the AI; the owner chose the date
   rule. A plan cannot be stopped from reusing a version string, but the bound
   ledger digest makes that harmless.

**Reviewer disposition (`theonlymuffinbot`, 2026-10-29): `accept` Stage C.**
Every record is verified, nothing mismatched, the second computation of the
ledger is byte-identical, and the ERA5 job matches `era5-winds-request-v1`. The
AI verifier is the AI that prepared the commands, so the owner's acceptance
below is the independent check. Stage D stays held until the owner's separate
go-ahead; a Stage D plan binds ledger `1.1.0` (`ded2f169…a55b`) and the A.5
source digest (`0be2d5c7…03bd`).

**Owner acceptance:** Christopher Melhauser accepted this gate on 2026-10-31.

### Stage D plan and runbook — draft (2026-10-14), not a gate

Nothing here is authorized or run. Stage D needs the Stage C gate and the
owner's separate go-ahead.

**What Stage D is.** It runs the frozen code at the bound revision and
configuration digest on the verified, retained assets, and writes the results
and the output hashes under `/Volumes/WD/gucm-h01/`. It reads no provider
site and uses no credential. The results then go to the independent review of
outputs before any report; no result is a finding until then.

**The plan** is a JSON file of exactly the `StageDPlan` fields:

| Field | Value |
|---|---|
| `approved_root`, `records_dir` | `/Volumes/WD/gucm-h01`, `/Volumes/WD/gucm-h01/records` |
| `work_dir`, `output_dir` | Empty directories under the approved root (`work` is deleted at the end; at most 10 GiB) |
| `ledger_path`, `ledger_version`, `ledger_sha256` | Ledger `1.1.0` and its digest, from the Stage C gate record |
| `source_sha256` | The Stage A source digest of the bound revision (A.5: `0be2d5c7…03bd`) |
| `oisst`, `era5_winds`, `merra2_winds` | Record IDs: 15 706 `oisst-YYYYMMDD`, `era5-winds-v1`, 516 `merra2-YYYYMM` |
| `era5_invariants`, `merra2_constants`, `roni` | `era5-invariants-v1`, `merra2-constants-v1`, `roni-table-v1` |

**The run.** From a clean checkout of the bound code (a detached worktree is
the safest; any revision whose H01 `source_sha256` map digest equals the
plan's, such as the commit promoted to `main` at the Stage C gate, runs, and any other is
refused), on the locked environment: `python -m
scripts.h01.runner PLAN.json`. Operator step 1 verifies every record and
file, the ledger, and the source digest before any provider file is read;
the run then streams one day or month at a time, within the 2 GiB ceiling,
writing resumable month files and finally the results and a run record.
A run records its own identity; an interrupted run resumes only under the
same code and inputs, and a recorded run is immutable.

**Decisions the owner makes before the go-ahead.**
1. Whether an AI may run it. It uses no credential and only reads retained
   files; the reviewer recommends that the AI runs it and the owner reads the
   run record.
2. The results record ID, which an accepted interpretation says is registered
   before Stage D.
3. Who performs the independent review of outputs (the named reviewer
   `theonlymuffinbot` is the author, a disclosed conflict) and what happens if
   the owner wants a human or another party instead.
4. Whether `L-RONI-01` and the ERSST.v6 details are closed first.

*Annotation (2026-10-14), after an independent review of the Stage C tools,
before any download:* the fetch script now also refuses an empty reply or one
that does not start with a NetCDF or HDF5 signature (a login page, say), sends
the token only to `https://data.gesdisc.earthdata.nasa.gov/`, through a pipe
and not the command line, sets connect and stall timeouts, and takes 1 to 16
jobs. A bad file is deleted by the owner and fetched again; the log then has
two lines for it and the last one counts. `verify` no longer re-reads files
that already have a record beyond one hash, `plan` is written once, and a
changed ERA5 argument on a rerun is a stop. The ERA5 request carries
`download_format: unarchived`, which payload 1 of section 1 does not list but
the Stage B request also carried; the owner confirms the CDS form's "Show API
request" matches `era5-winds-request-v1` before submitting.

### Owner decisions for Stage C (2026-10-14)

Given by Christopher Melhauser on 2026-10-14 as selections among the options
the AI listed, the reviewer's recommendation first:

| Item | Decision |
|---|---|
| URL rules | The owner's one-file checks passed: OISST 1982-01-01 (retained 17:42:00Z to 17:42:02Z) and MERRA-2 198201 (17:42:10Z to 17:42:41Z). Both are recorded and verified (`oisst-19820101`, `merra2-198201`) from the fetch log's times, and both read correctly with the bound readers |
| Full fetches | OISST and MERRA-2 at 4 jobs each, in separate terminals |
| Ledger `1.1.0` | Its ERA5 and MERRA-2 entries, the configuration digest, and the vertex table are checked equal, by value, to ledger `1.0.0`'s before the gate (`python -m scripts.h01_stage_c compare-ledgers OLD NEW`); the gate states the result. Its date is the day of the freeze |
| `L-RONI-01`, ERSST.v6 attribution | Closed at the Stage C gate: the owner supplies the attribution details and the gate records them |
| Review of Stage D outputs | The named AI reviewer `theonlymuffinbot`, under the disclosed conflict accepted on 2026-09-15, with an independent adversarial agent panel doing the checking |
| Release | v0.2.0 is prepared after the Stage C gate; no tag or release without the owner |
| Notes | The MERRA-2 `valid_range` reader warning and the OISST `ice` convention finding (finite only where above 0, on the sample day) are recorded at the Stage C gate |

### Stage A gate revision A.4 (2026-10-15)

**Why the code changed.** The v0.2.0 release bumps `MODEL_VERSION` in
`scripts/_config.py`, which is part of the bound H01 source set. A bump after
the Stage D run would make the tagged code differ from the code that produced
the results, so the owner decided on 2026-10-15 to bump before Stage D, as a
new Stage A revision.

**What changed.** The version string only: `0.1.2` to `0.2.0` in
`pyproject.toml`, `scripts/_config.py`, `CITATION.cff`, `.zenodo.json`, and
`aws/gucm_aws`, with the policy check and the two version tests. No analysis,
configuration, or ledger code changed; the configuration digest, the ledger
digests, and the environment lock are unchanged. The tag `v0.2.0`, the
changelog rename, and `date-released` follow the Stage C gate.

**Review.** The diff is 17 lines of version strings across 12 files; no
independent agent review was run, because nothing but a string differs and CI
confirms every test. The reviewer states this.

| Binding | A.4 value (supersedes A.3 for the code rows) |
|---|---|
| Code revision | `817c1d971ab2136ff5f3e7ab9ccdbfbc0bd76510`; H01 `source_sha256` map (17 files) SHA-256 `0234c0d9fd493646d4bb5a39db8540230f99b688e9b328a42d7ba3c08965cc55`. The A.3 value `6bf6e452…f470` is superseded |
| Configuration digest, environment lock, vertex table, seed tables | Unchanged |
| Tests and coverage | 100% statement and branch coverage: 3 929 statements and 1 112 branches (AWS 36/6). Ruff and mypy are clean. CI passed on Python 3.10 and 3.12 at the bound revision (run `38747898001`) |

**Reviewer disposition (`theonlymuffinbot`, 2026-10-15): `accept` revision
A.4.** A Stage D plan binds the A.4 `source_sha256` digest. Ledgers `1.0.0` and
`1.1.0` do not depend on it.

### Stage A gate revision A.5 (2026-10-26)

**Why the code changed.** A line-by-line audit of the bound source on 2026-10-22
found one defect and a set of stale comments. The defect: `scripts/_logging.py`
formatted log times with a literal `Z` but used local time (four hours behind UTC
on US Eastern time in summer), so console and file log lines carried a wrong zone
label. Asset-record timestamps come from real UTC and were never affected. The
owner decided on 2026-10-26 to correct it before the Stage D plan binds a digest.

**What changed.** `scripts/_logging.py`: the formatter now converts with
`time.gmtime`, with a test that fails under a non-UTC `TZ`. Comments and
docstrings in `scripts/_config.py` and `scripts/h01/` (`runner.py`, `pipeline.py`,
`readers.py`, `regime.py`, `classify.py`, `records.py`, `transforms.py`,
`__init__.py`) that described past states were corrected: the three ledger and
run entry points, the Stage C ledger that a Stage D plan binds, `read_roni`, the
settled `>=` RONI threshold and the settled CPC asset format, and the reader and
seed notes. No analysis, configuration, or ledger code changed; the configuration
digest, the ledger digests, and the environment lock are unchanged. The dead
helpers the audit listed were left in place, because removing them would change
the digest for no behavioural gain.

**Review.** The diff is one formatter line, one import, a test, and comment
text; no independent agent review was run, as for A.4. The reviewer states this.

| Binding | A.5 value (supersedes A.4 for the code rows) |
|---|---|
| Code revision | `299dbe9634d77d1f675f2543aadfe23fd288b3ea`; H01 `source_sha256` map (17 files) SHA-256 `0be2d5c77f7d6fdead3185b35e0615d026b4843fa6303ab6f88c119e6c5f03bd` |
| Configuration digest, environment lock, vertex table, seed tables | Unchanged |
| Tests and coverage | 100% statement and branch coverage: 3 931 statements and 1 112 branches (AWS 36/6). Ruff, Pylint 10.00/10 and mypy are clean. |

**Reviewer disposition (`theonlymuffinbot`, 2026-10-26): `accept` revision
A.5.** A Stage D plan binds the A.5 `source_sha256` digest. Ledgers `1.0.0` and
`1.1.0` do not depend on it.

### Owner decisions for Stage D (2026-11-04)

Given by Christopher Melhauser on 2026-11-04 as selections among the options the
AI listed, each the reviewer's recommendation. They settle the decisions of the
Stage D draft above; they are **not** the go-ahead, which stays a separate owner
act after Stage C revision C.1 below is closed.

| Item | Decision |
|---|---|
| Who runs Stage D | The AI runs it (no credential; it reads only retained files); the owner reads the run record |
| Results record ID | `h01-results-v1`, registered here before the run |
| Independent review of outputs | A panel of separate AI agents, independent of the agent that runs Stage D, reviews the outputs before any result is a finding. The author conflict of `theonlymuffinbot` stays disclosed; the owner's acceptance of the review is the final check |

`L-RONI-01` and the ERSST.v6 details were closed at the Stage C gate (draft item 4).

### Stage C revision C.1 — evidence rebuild (2026-11-15, closed unfinished 2026-11-30), not a gate

**What happened.** On 2026-11-04 the owner deleted, on purpose, the Stage C working
files under `/Volumes/WD/gucm-h01/`: `records/` (every section 4 record), `ledger/`
(ledgers `1.0.0` and `1.1.0`), `ledger-check/`, the fetch lists and their logs,
and `stage-c-plan.json`. The same deletion removed 78 whole OISST month folders
(2 372 days, 1983-02 to 2024-05) from `assets/stage-c/oisst/`; on 2026-11-15 the
owner said that part was not intended. Every MERRA-2 granule (516), the ERA5 winds
file, and the three Stage B files were untouched. The owner chose on 2026-11-15
to rebuild the evidence from the retained files and to re-download the missing
OISST days.

**Why a rebuild reproduces the gate.** A ledger depends only on its identity
(version and date), the computed static support, and each source record's ID,
DOI, file name and SHA-256 (`scripts/h01/ledger.py`); request records are
deterministic. Download times are the only evidence that cannot be recovered.

**Done (2026-11-15).**
- `records/` and `ledger/` recreated, mode `700`.
- 16 226 request records rewritten: 16 223 by `python -m scripts.h01_stage_c
  requests`, and the three Stage B request records, whose payload SHA-256 values
  equal the October records (`38664d00…aa7b`, `8778b5db…bdf3`, `c1f1f73f…aad2`).
- The Stage B asset records `era5-invariants-v1`, `merra2-constants-v1` and
  `roni-table-v1`, with the October `as_of_utc`, vintage evidence and asset fields
  (recovered from the October session log); each file was re-hashed and the record
  passes operator step 1. `verified_at_utc` is the 2026-11-15 re-verification.
- **Ledger `1.0.0` rebuilt byte-identical**: same plan identity (`1.0.0`,
  `2026-10-11`), SHA-256 `ed13a38b1723dc9694110ccf69901fd6c877ee83359a495a6bfd05ba23fb99b3`,
  32 858 bytes.
- `era5-winds-v1` re-verified with the CDS job times and request ID of the Stage C
  gate record.
- `verify KIND [LOG] --mtime-if-unlogged` added to `scripts/h01_stage_c.py`
  (commit `678da20`, outside the bound source set; the source digest stays
  `0be2d5c7…03bd`): a file with no log line takes its modification time as both
  `as_of_utc` times, and its vintage evidence says so.
- MERRA-2: 516 records by `verify merra2 --mtime-if-unlogged`, run 2026-11-15T13:01Z
  to 2026-11-16T00:42:20Z (516 written, 0 already present, 0 files missing; the
  reader's known `valid_range` cast warning recurred, as at the Stage C gate).

**Still to do.**
1. OISST: the owner fetches the 2 372 missing days with
   `/Volumes/WD/gucm-h01/stage-c-oisst-missing.list` (public, no credential; the
   log gives those days real download times). The 13 334 retained days are then
   recorded with `verify oisst LOG --mtime-if-unlogged`.
2. Ledger `1.1.0` is recomputed with its identity (`1.1.0`, `2026-10-26`). If
   it is byte-identical (`ded2f169…a55b`), the Stage C gate bindings stand unchanged.
   If NCEI now serves different bytes for any re-downloaded day, the OISST source
   digest changes. That becomes a new ledger version for the owner's review, and
   the Stage C gate is re-recorded. The owner chose on 2026-11-15 that, on a
   mismatch, the AI stops, reports which days differ, and writes nothing new to
   the gate.
3. This record is then completed with the counts, disclosures and a reviewer
   disposition.

**Disclosures so far.**
1. Download times of the 13 334 retained OISST days and the 516 MERRA-2 granules
   are file modification times, not fetch-log times, and are labelled so in each
   record. The sample day `19820101` carries 2026-10-21, the AI's re-fetch of
   that day disclosed at the Stage C gate.
2. Records now carry 2026-11-15 and 2026-11-16 `verified_at_utc` values; the October values are
   lost for the Stage C records.
3. The AI verifier is the AI that prepared the commands (disclosed conflict).
4. No AI network action, credential, or `.env` read.

### WD drive erased; H01 data to be downloaded again (2026-11-30), not a gate

**What happened.** On 2026-11-30 the owner erased the WD drive to prepare for
reformatting this computer, and said so in the AI session that day. On that date
`/Volumes/WD` was a new, empty, unencrypted APFS volume (1.1 MB used, created
2026-11-30 15:40 local time). Nothing under `/Volumes/WD/gucm-h01/` survives:
the Stage B assets, every Stage C asset, every section 4 record, the rebuilt
ledger `1.0.0`, the fetch lists and logs, and the plans. No copy of the H01 data
was made to the Seagate drive or anywhere else; the owner chose to download it
again later rather than keep it.

**Owner decision (2026-11-30).**

| Item | Decision |
|---|---|
| Retention location | `/Volumes/WD/gucm-h01/` is withdrawn. It is no longer an approved H01 location, and no file there is retained data. A new location, with the section 4 retention checks (encryption, ownership, mode `700`) passed again, is an owner decision taken before any re-download |
| Data status | Every Stage B and Stage C asset is marked **to be downloaded again** (table below). None is currently retained or verified |
| Revision C.1 | Closed unfinished. Its MERRA-2 and Stage B records went with the drive |

**Data to be downloaded again.**

| Stage | Asset | Count and size (as retained before) | Expected identity |
|---|---|---|---|
| B | ERA5 invariants, MERRA-2 constants, RONI table | 3 files (`era5-invariants-v1`, `merra2-constants-v1`, `roni-table-v1`) | Each file's SHA-256 is in the "Stage B progress record (2026-10-11)" table; ledger `1.0.0` (`ed13a38b…99b3`) |
| C | NOAA OISST v2.1 daily | 15 706 days, 1982-01-01 to 2024-12-31 (public, no credential) | Per-day SHA-256 values were kept only in the erased records; ledger `1.1.0` (`ded2f169…a55b`) digests them |
| C | MERRA-2 monthly granules | 516 months, about 645.6 GB (Earthdata login, run by the owner) | Per-month SHA-256 values were kept only in the erased records; ledger `1.1.0` digests them |
| C | ERA5 winds | 1 file, 4 286 077 632 bytes (CDS request `era5-winds-request-v1`, run by the owner) | Its SHA-256 was kept only in the erased record; ledger `1.1.0` digests it. A new CDS job may return different bytes |

**What still stands.** The recorded gates stay as history, and their bindings
(ledger `1.0.0` `ed13a38b…99b3`, ledger `1.1.0` `ded2f169…a55b`, configuration
digest `606a9c0d…dfef`, source digest `0be2d5c7…03bd`) are what a re-download
must reproduce. For Stage C there is no per-file hash left to check against, so
the test is the rebuilt ledger itself. Ledger `1.0.0` was shown to rebuild byte-identically from the same
files (revision C.1), so matching assets give matching ledgers. If any provider
now serves different bytes, the ledger changes and goes to the owner as a new
version, as revision C.1 set out. The Stage D decisions of 2026-11-04 stand;
Stage D cannot run until the data are retained and verified again and the owner
gives the go-ahead.

**Terms.** The section 1 terms rows set a private five-year retention. Erasing
the data early is within those terms (they set a ceiling, not a minimum), and no
data was redistributed.

**Disclosures.** The AI checked the drive state read-only and wrote no file to
`/Volumes/WD`. It made no network request and used no credential, and it did
not read `.env`.

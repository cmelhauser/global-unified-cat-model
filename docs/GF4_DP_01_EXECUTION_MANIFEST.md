# GF4-DP-01 H01 execution manifest — required pre-execution template

Status: evidence-backed draft with an owner pre-execution review package; not
complete or owner-approved. Decision 0011 permits only the owner's Earthdata
account/terms review; no provider data access, retrieval, or analysis is
authorized
Date: 2026-08-10
Last revised: 2026-10-01 — basin/ocean-mask selection (owner choice 3)
recorded by owner delegation in section 3. Earlier: 2026-09-22 owner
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
all recorded. Any `unresolved` row holds the pairwise restriction in force.

| Arrow ID | Arrow | Required evidence | Reviewer / date | Status |
|---|---|---|---|---|
| `L-OI-01` | OISST input stream -> production branch | Platform/feed inventory, in-situ and satellite bias-adjustment versions, Argo use, sea-ice input/proxy rule, applicability dates | `unresolved` | `unresolved` |
| `L-OI-02` | OISST production branch -> H01 SST asset | Exact v2.1/v2.1a/v2.1b branch, asset listing rule, identifiers, checksums after an authorized request | `unresolved` | `unresolved` — requires authorized request |
| `L-OI-03` | H01 SST asset -> daily-to-monthly transform | Transform ID/version, valid-coverage rule, no-imputation confirmation | `unresolved` | `unresolved` |
| `L-OI-04` | Daily-to-monthly transform -> basin x ocean-mask summary | Ledger ID and crosswalk version from section 3 | `unresolved` | `unresolved` — blocked on ledger |
| `L-E5-01` | ERA5 assimilation lineage -> final pressure-level source | System/version/date range and explicit final vs. ERA5T `expver` evidence | `unresolved` | `unresolved` |
| `L-E5-02` | Final source -> CDS monthly delivery | Exact request payload, response asset identifiers, as-of cutoff, checksums | `unresolved` | `unresolved` — requires authorized request |
| `L-E5-03` | CDS delivery -> U/V difference transform | Transform ID/version, level-pairing rule, component-vs-magnitude role | `unresolved` | `unresolved` |
| `L-E5-04` | Difference transform -> basin x ocean-mask summary | Ledger ID and crosswalk version from section 3 | `unresolved` | `unresolved` — blocked on ledger |
| `L-M2-01` | MERRA-2 GEOS/3D-Var lineage -> M2IMNPASM 5.12.4 | System/version/date range, prescribed SST/sea-ice source and version, reprocessing/filename evidence | `unresolved` | `unresolved` |
| `L-M2-02` | M2IMNPASM 5.12.4 -> U/V difference transform | Transform ID/version and level-pairing rule | `unresolved` | `unresolved` |
| `L-M2-03` | Difference transform -> basin x ocean-mask summary | Ledger ID and crosswalk version from section 3 | `unresolved` | `unresolved` — blocked on ledger |

The prescribed-SST arrow `L-M2-01` is the specific evidence path that could
change the OISST-to-MERRA-2 verdict. Until it is filled with a cited boundary
source and applicability dates, that pair stays `unproven` and no agreement
between the two may be described as independent validation.

## 3. Support, design, and uncertainty lock

The [pre-execution design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md) supplies
proposed ledger fields, forward blocks, purge logic, transform/null boundaries,
UQ axes, and abstention controls. The items below remain unchecked until their
exact manifest values are supplied, independently reviewed, and accepted.

- [ ] Versioned basin × ocean-mask/crosswalk ledger, operator order, area
  weighting, sea-ice/missingness rule, and source-native support are attached.
  Scaffolded 2026-08-22 below with the owner-recorded values carried in. Basin
  names, geometry, CRS, ocean-mask semantics, sea-ice/error rule, and operator
  order were selected on 2026-10-01 by owner delegation (see below). The
  coastline check of the land-path divides, the source-support rows, the
  membership partial-cell rule, the ledger digest, and independent review remain.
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
| P6 | `P6-a` climate regimes out of scope | No regime index conditions or stratifies H01. Regime non-stationarity is recorded as a stated limitation of every result. The source list stays at three and the lineage DAG at its 11 arrows |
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
water assigns every water cell the same way wherever its vertices sit on land,
so vertex placement is a verification detail, not a scientific choice. Treat
the Panama Canal and Lake Nicaragua as land: neither is ocean in the source
masks.

```text
NA/ENP (Pacific side west -> ENP):
(0.0N, 75.0W) -> (7.5N, 76.8W) -> (8.5N, 77.7W) -> (8.8N, 78.3W) ->
(9.2N, 79.7W) -> (8.4N, 81.0W) -> (9.0N, 82.8W) -> (9.9N, 83.7W) ->
(12.5N, 85.5W) -> (14.5N, 87.5W) -> (15.0N, 90.5W) -> (17.0N, 93.5W) ->
(18.5N, 97.0W) -> (20.0N, 99.0W) -> (40.0N, 99.0W)

NI/WNP (Andaman and Malacca side west -> NI):
(30.0N, 100.0E) -> (14.0N, 99.0E) -> (10.2N, 98.85E) -> (7.0N, 100.3E) ->
(4.0N, 101.5E) -> (1.5N, 103.9E), then the Singapore Strait cut south along
104.0E to the equator
```

Required before the ledger digest is assigned: check every divide segment
against a declared public coastline at 0.05° or better, and adjust any vertex
found off land. Because a divide that stays on land does not change
membership, that adjustment is a ledger revision, not a new owner choice. The
strait cuts (Gibraltar, Bab-el-Mandeb, Hormuz, Dardanelles, Singapore) and the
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
| Geometry reference | Repository-declared WGS84 polygons (`A1`), EPSG:4326, `[-180, 180)` with antimeridian splits, 40° cap (MED to 46°N), selected 2026-10-01; no external product, so no terms review | Coastline check of the land-path divides; the immutable vertex table and its digest at the first complete ledger version |
| Ocean-mask identity and role | `C3`: each path's native validity and land-sea semantics; no external mask; cross-path valid-area spread reported per basin × month (selected 2026-10-01) | The exact native land-sea and validity fields per path, cited in the source-support rows |
| Source-support identity | One row required per candidate path (OISST daily; ERA5 monthly 200/850 hPa; MERRA-2 monthly 200/850 hPa); source-native support only, no regridding, imputation, or pooling | Native coordinates, calendar, vertical-level pairing, units, missing/quality semantics, and coverage period per path |
| Membership rule | Fractional-overlap baseline | Partial-cell threshold, antimeridian handling, and invalid-cell behavior. Fixed across an outer-fold comparison unless predeclared |
| Weight and denominator rule | Area/coverage weighting on a valid-area denominator; missing, sea-ice, and outside-support values are never replaced with zero | Exact weight definition per basin x mask x path, using the analytic spherical cell area selected 2026-10-01 |
| Sea-ice and error rule | `D1` any-ice-any-day cell-month exclusion; `D-e1` error field recorded as a diagnostic only; production eras listed as a stated limitation with no adjustment (selected 2026-10-01) | Cite the OISST ice and error field definitions and the era structure (`L-OI-01`); unreviewed handling blocks execution |
| Coverage diagnostic | 90% valid fractional-ocean-area threshold per region x source path x month; a stratum below threshold is abstained, never pooled or imputed | Month-level valid area/count, weighted coverage fraction, and excluded-support reason fields |
| Operator order | Design-lock steps 1-7 adopted unchanged; transforms fitted after the basin-month summary (`E-a`) (selected 2026-10-01) | None beyond review; any reordering is a manifest revision |
| Crosswalk perturbation | Fractional-overlap baseline plus centroid and full-cell-containment sensitivities | Reporting rule for disagreement across the three variants |
| Review record | Independent reviewer: `theonlymuffinbot`, named by owner determination 2026-08-22; disclosed-conflict arrangement accepted by the owner 2026-09-15 | Per-section accept/revise/decline disposition and review date on the completed ledger |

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
  Verified 2026-08-22: `/Volumes/WD/gucm-h01/` exists and is empty; the volume
  reports `FileVault: Yes` and `Owners: Enabled`; the directory is mode `700`,
  owner `melhauserc`. Deletion schedule is five years after independent review.
  No credential, token, raw asset, or derived artifact is present in Git.
- [ ] Chunk/tile dimensions, peak memory, intermediate footprint,
  interruption/resume, and cleanup policy are bounded.
- [x] A synthetic sparse-safety rehearsal passed without a dense global cube:
  [GF4-A rehearsal record](GF4_A_SYNTHETIC_REHEARSAL.md). This is a process
  control only and supplies no H01 data-bearing authority.
- [ ] An independent reproducibility reviewer is named and accepts the review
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
  review plan, which is not yet recorded.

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
  under Decision 0006. It validates only process controls. Its H01-manifest
  binding, code revision, and seed scope are recorded below as of 2026-08-24;
  the independent reviewer is named but has not accepted the review plan, the
  configuration digest remains pending, and the execution per-stratum seeds
  required by the 2026-09-22 `P4` selection are not yet recorded.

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

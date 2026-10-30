# GF4-DP-01 H01 owner pre-execution review package

Status: documentation-only decision aid; execution manifest remains incomplete
and unapproved; no data request, retrieval, cache, or analysis is authorized.
Decision 0011 separately permits only the owner's Earthdata account/terms
review.
Date: 2026-08-11 (ledger refreshed 2026-10-03 against the current manifest state)
Owner: Christopher Melhauser

> **Banner (added 2026-10-18).** This record is as of 2026-10-03/04 (ledger
> refreshed); it is superseded by the manifest's 2026-10-04 acceptance
> ([section 5](GF4_DP_01_EXECUTION_MANIFEST.md)). The present-tense
> statements below (incomplete, unapproved, pending, no-go) describe
> 2026-10-03 and are kept as the historical record.
AI contributor: theonlymuffinbot
Authority: [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
Required decision artifact: [H01 execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md)

## Purpose and hard boundary

This package turns the existing H01 access, lineage, and design evidence into
one owner-review ledger. It is intended to make an eventual execution decision
auditable, not to obtain one by implication. It records owner terms decisions
where supplied, but does not provide a credential or authorize an asset list,
request, retrieval, cache, analysis, or execution. It does not infer a
retention location, crosswalk, numeric threshold, or reviewer that has not
actually been decided.

Decision 0010 fixes only the context-only H01 design. The prospective study
remains limited to 1982-01 through 2024-12 monthly OISST SST anomalies and
monthly 200--850-hPa vector wind-difference anomalies, with ERA5-final as the
reference-context path and MERRA-2 as structural sensitivity. It cannot create
a tropical-cyclone/peril endpoint, prediction, causal claim, validation claim,
production grid/cache, schema, pipeline stage, GF5 handoff, or peril work.

This is **not** the separate accept/revise/decline decision required by
Decision 0010. Until every open item below is resolved in the manifest and an
independent reviewer records a complete review, the only valid disposition is
`revise`; H01 execution must stop.

## Evidence refreshed for this review

The evidence below was inspected from public official pages on 2026-08-11. It
does not constitute a project terms conclusion, and no provider account,
request, asset listing, response, or data was accessed.

| Candidate H01-only role | Official evidence relevant to the later manifest | Review implication |
|---|---|---|
| OISST SST context/diagnostic | The [NCEI metadata record](https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc%3AC01606/html) identifies OISST v2.1, its daily NetCDF distribution, prescribed dataset citation, and its access/use constraints. The [CDR use agreement](https://www.ncei.noaa.gov/pub/data/sds/cdr/CDRs/Sea_Surface_Temperature_Optimum_Interpolation/UseAgreement_01B-09.pdf) says CDR data are non-proprietary, publicly available, and unrestricted, while retaining attribution guidance. | Before any execution decision, record the exact official route, production variant/asset list, citation/access date, local content hashes, storage location, and the owner's written permitted-use/retention/derivative-distribution conclusion. |
| ERA5-final reference context | The official [ERA5 monthly pressure-level catalogue](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels-monthly-means) lists monthly U/V winds, the 0.25-degree regular grid, CC-BY label, and a 2026-08-06 catalogue update. The [CDS Terms of Use](https://cds.climate.copernicus.eu/disclaimer-privacy) require prior registration; any licence accepted with registration applies only to its named holder and the attributed licence can change. | The owner must review the then-current licence/terms as presented to the named holder, decide whether that holder may use the exact H01 request, and record the complete request, final-vintage/as-of rule, citation, retention, and distribution conclusion before any request is submitted. |
| MERRA-2 structural sensitivity | The official [GES DISC collection record](https://disc.gsfc.nasa.gov/datasets/M2IMNPASM_5.12.4/summary) identifies `M2IMNPASM_5.12.4`; NASA's [data-use guidance](https://www.earthdata.nasa.gov/engage/open-data-services-software-policies/data-use-guidance) describes open access while requiring use of any marked restriction/licence and source acknowledgement. | The owner must review the exact collection and account terms available at the time of use, decide whether the named Earthdata holder may use the exact granules/access route, and record their reprocessing state, attribution, retention, and distribution conclusion before access. |

The [access audit](GF4_DP_01_H01_ACCESS_AUDIT.md) remains the detailed source
evidence; the [lineage audit](GF4_DP_01_H01_LINEAGE_AUDIT.md) and
[pre-execution design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md) remain the
authoritative pre-execution control templates.

## Owner choices recorded on 2026-08-11

The following decisions are recorded for manifest completion. They do not
authorize H01 execution and do not replace an independent review.

| Area | Owner-recorded decision | Remaining boundary |
|---|---|---|
| Terms decision-maker | Christopher Melhauser for OISST, ERA5, and MERRA-2. | Do not delegate or accept a provider term without a dated manifest record. |
| OISST | Approved for H01-only use, private five-year retention, no redistribution, and required attribution. | Exact asset list, production-state/as-of rule, citation/access date, and checksums remain required. |
| ERA5 | Christopher Melhauser's existing CDS account is approved for H01-only use under the reviewed current terms, private five-year retention, no redistribution, and required attribution. | Exact current licence/attribution artifact, final-vintage rule, request, response, and checksums remain required. |
| MERRA-2 | Retain the H01 structural-sensitivity role. | [Decision 0011](decisions/0011-gf4dp01-h01-earthdata-terms-review.md) accepts Christopher Melhauser's Earthdata account/terms review only. Evidence recorded 2026-10-03: account created that day; terms [ESDIS Earthdata Login Guidelines, v1.2](https://www.earthdata.nasa.gov/data/earthdata-login/guidance), accepted 2026-10-03; no stated restrictions. No conflict with the H01 use intent the owner recorded the same day. The exception is now closed. No data action is authorized. |
| Retention | `/Volumes/WD/gucm-h01/`; Christopher Melhauser only; encrypted volume and local-account permissions; raw and derived artifacts retained five years after independent review; no distribution outside the approved location. | Verified 2026-08-22: the path existed and was empty, the volume reported `FileVault: Yes` and `Owners: Enabled`, and the directory was mode `700` owner `melhauserc`. A re-check on 2026-10-03 failed (`FileVault: No`, `Owners: Disabled`, directory absent); the owner re-secured the volume the same day. **Re-verified 2026-10-03:** `FileVault: Yes`, `Owners: Enabled`, directory present, empty, mode `700`, owner `melhauserc:staff`. Re-confirm at execution time. Record deletion confirmation when the period ends. |
| Reporting and support | Six initial basins plus separate South Atlantic and Mediterranean; named local seas/sub-basins only when pre-registered with a documented geometry and support, otherwise named unsupported/excluded; source-native summaries, no regridding/imputation/pooling. | Draft and independently review the exact basin/ocean-mask ledger (CRS is part of owner choice 3). |
| Time, transforms, and diagnostics | E1 1982--1996 development; T1 1997--2010 and T2 2011--2024 outer holdouts; three-month minimum purge; UTC DJF/MAM/JJA/SON strata; approved transform and same-month diagnostic families. | Attach exact implementation identifiers and quality rules. |
| UQ and stability | 90% coverage; FDR `q=0.05`; yearly-block resampling (refined 2026-09-22 to season-year blocks under Benjamini--Yekutieli; see below); at least 12 eligible season-years and 10 effective blocks; approved result classes and `0.20` temporal/`0.15` source/crosswalk correlation tolerances; fractional-overlap, centroid, and full-cell crosswalk variants. | The [synthetic rehearsal evidence](GF4_A_SYNTHETIC_REHEARSAL.md) is recorded; attach exact methods and calculations before execution. |
| Resources and environment | External-storage envelope 250 GiB, raised on 2026-10-03 to 1 TB on the WD drive so full MERRA-2 granules can be retained (owner direction; the AI contributor set the figure); one worker, 2 GiB memory ceiling, daily OISST/monthly reanalysis slices; latest-at-lock then immutable Micromamba/Conda policy; dated macOS ARM64 [development lock](ENVIRONMENT_LOCK.md), refreshed 2026-08-22. | The lock hash, exact code revision, and the rehearsal's seed scope (none required) are bound in the [manifest](GF4_DP_01_EXECUTION_MANIFEST.md) section 4 as of 2026-08-24. The configuration digest and the execution per-stratum seeds required by the 2026-09-22 resampling selection remain required. |
| Independent review | Reviewer named 2026-08-22 by owner determination: `theonlymuffinbot`. The manifest records the conflict-of-interest disclosure, since the named reviewer also authored the documents under review. On 2026-09-15 the owner accepted this disclosed-conflict arrangement as sufficient independence. | The reviewer accepted the review plan on 2026-10-03 (owner-recorded). Round 1 (2026-10-03) returned `revise`. The owner decided R1 (adopted), R2 (option (b)), and R5 (accepted). The RONI specifics (2026-10-03) and RONI terms row (2026-10-04) were confirmed; round 2 accepted. **On 2026-10-04 the owner accepted the exact manifest; Stage A only is authorized.** See the manifest, after section 4. |

## Owner choices recorded on 2026-09-22

The statistical lock (required owner choice 4 below) was selected in full from
the [pre-registration option set](GF4_DP_01_H01_PREREGISTRATION_OPTIONS.md).
The exact values are written into
[manifest](GF4_DP_01_EXECUTION_MANIFEST.md) section 3. As with every other
recorded choice, this authorizes no execution and does not replace the
independent review.

| Area | Owner-recorded decision | Remaining boundary |
|---|---|---|
| Inner split | `P1-a`: inner fit 1982-01 -- 1989-09, inner tune 1990-04 -- 1996-12, with the three-month purge and embargo at the inner boundary. | Attach the exact fold-specific transform objects at execution time. |
| Block unit | `P2-a` season-year blocks with `P2-c` complete-season-year eligibility; `DJF` labelled by its January year. | The resulting 13/13/14/14 eligible counts per outer fold leave `DJF` and `MAM` one season-year above the recorded floor. |
| Effective support | `P3-a`: effective blocks are eligible complete season-years after abstention, with no autocorrelation discount; lag-1 autocorrelation is reported as a diagnostic only. | A stratum below the recorded floor of 10 is abstained, never rescued by revisiting the rule. |
| Resampling | Non-overlapping season-year blocks, 10 000 replicates, 95% percentile interval on the Fisher `z` scale, PCG64 generator. | Per-stratum seed values must be recorded in manifest section 4 before execution; they are not an execution-time choice. |
| Multiplicity | `P5-a` primary family of 128 tests, `P5-d` Benjamini--Yekutieli at `q = 0.05`; all other axes reported unadjusted as predeclared sensitivities. | Adding any axis to the family after inspection requires a revised manifest and a new review. |
| Climate regime | `P6-a`: out of scope; regime non-stationarity is a stated limitation (superseded 2026-10-03 by R2 option (b), a RONI regime sensitivity; see the manifest). | A regime question remains a separate future study with its own design and source review. |
| Stability and result classes | Raw correlation differences against the recorded `0.20` and `0.15` tolerances, Fisher `z` difference reported alongside, sign agreement and interval overlap both required; unsupported, exploratory, and replicated-descriptive criteria fixed. | No class is causal, predictive, validating, or generative; ERA5--MERRA-2 agreement remains structural sensitivity. |

## Owner choice recorded on 2026-10-01

Support/crosswalk authority (required owner choice 3 below). The owner asked
the AI contributor to choose from the
[basin ledger option set](GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md) and adopted
the result. The exact selections, their rationale, the corrected geometry, and
a note on the sharpened reviewer conflict are in
[manifest](GF4_DP_01_EXECUTION_MANIFEST.md) section 3.

| Area | Owner-recorded decision (by delegation) | Remaining boundary |
|---|---|---|
| Basins and authority | `A1` repository-declared WGS84 polygons: `NA`, `ENP`, `WNP`, `NI`, `SI`, `SP`, `SA`, `MED`; 40° cap (`MED` to 46°N); marginal seas out; land-path NA/ENP and NI/WNP divides; `SEP` named unsupported. | The immutable vertex table and ledger digest. The divides passed a coastline check on 2026-10-02, after one vertex was added to each. |
| Conventions | EPSG:4326, `[-180, 180)` with antimeridian splits, analytic spherical cell area with R = 6 371 008.8 m, and a WGS84 ellipsoidal-area sensitivity. | None beyond review. |
| Ocean mask | `C3` per-path native validity plus a reported cross-path valid-area spread; no spread abstention. | Native water definitions were recorded on 2026-10-03 (manifest section 3); confirm the *to verify* items. |
| Sea ice and error | `D1` any-ice-any-day exclusion; `D-e1` error field as a diagnostic only; production eras listed as a stated limitation with no adjustment. | Cite the field definitions and the era structure when `L-OI-01` is resolved. |
| Operator order | Design-lock steps 1--7 unchanged; transforms fitted after the basin-month summary (`E-a`). | Any reordering is a manifest revision. |

## Execution-manifest completion ledger

`Fixed` means fixed by Decision 0010; it is not a permission to execute.
`Open` means the manifest cannot receive an execution acceptance yet.

| Manifest section | Current evidence-backed state | What must be supplied before owner execution review | Status |
|---|---|---|---|
| Design identity and result boundary | H01 ID, monthly 1982--2024 interval, source-native support, vector definition, descriptive-only result classes, and exclusions are fixed. | Copy the design unchanged and identify the exact document revisions/digests. | Fixed design / manifest record still required |
| Source, terms, access, and assets | Candidate collections, roles, terms URLs, and broad required fields are documented. H01-only OISST/ERA5 owner terms decisions are recorded; Decision 0011 permits only the owner to record Earthdata account/terms evidence. A 13-field request-payload and checksum recording format was drafted 2026-08-22; the owner confirmed SHA-256 as the checksum algorithm on 2026-09-15. No asset/request set exists. | Exact then-current terms/attribution artifacts and review date; named holder/access route; explicit permitted-use, retention, derivative/distribution decision; exact pre-submission request or asset listing; and response IDs. | Open — owner action required |
| Lineage and independence | OISST-to-ERA5 is `unproven`. OISST-to-MERRA-2 is `dependent` for 1982-01 -- 2006-03 and `unproven` after (owner-confirmed 2026-10-02). ERA5-to-MERRA-2 is structural sensitivity only. The versioned DAG and its 11-row arrow evidence register were instantiated 2026-08-22 in [manifest](GF4_DP_01_EXECUTION_MANIFEST.md) section 2. On 2026-10-01 documentary evidence was drafted for `L-OI-01`, `L-E5-01`, and `L-M2-01`, and transform IDs were proposed for `L-OI-03`, `L-E5-03`, and `L-M2-02`. `L-M2-01` shows that MERRA-2's prescribed SST was NOAA OISST from 1982-01 to 2006-03, so a `dependent` OISST ↔ MERRA-2 verdict was proposed for that span and confirmed by the owner on 2026-10-02, together with the transform IDs. | Reviewer disposition on the six drafted arrows and the confirmed verdict; the owner's 2026-10-02 request that the reviewer assess the MERRA-2 path's contribution in the dependent span; `L-OI-02` and `L-E5-02` after an authorized request; the three summary arrows after the ledger digest. | Open — evidence resolution and independent review required |
| Basin, mask, and support ledger | Required ledger fields are specified, and a 24-row minimum scaffold with owner-recorded seasons, coverage threshold, crosswalk baseline/sensitivities, and no-imputation rule was drafted 2026-08-22. On 2026-10-01 the owner, by delegation, selected the basin IDs and geometry, CRS and conventions, native-validity ocean-mask rule, sea-ice/error rule, and operator order. No external product is used, so no terms review is needed. | The *to verify* provider details; the frozen static water sets, the immutable vertex table, and the ledger digest; independent review. The divides passed a coastline check on 2026-10-02. The source-support rows, membership and weight rules, and the reanalysis elevation guard were recorded on 2026-10-03, by delegation. | Open — ledger completion and independent review required |
| Blocked design and uncertainty | Forward E1/E2/E3 chronology, T1/T2 folds, minimum three-month purge, transform and result-class limits are documented. The owner selected the remaining statistical lock on 2026-09-22: inner split, block unit and eligibility, effective-support rule, resampling and interval method, multiplicity family and procedure, climate-regime treatment, and stability/result-class criteria. The values are in [manifest](GF4_DP_01_EXECUTION_MANIFEST.md) section 3. | Independent review of the selected pre-registration; per-stratum seed values recorded in manifest section 4; production-era treatment, selected 2026-10-01, with the era structure cited when `L-OI-01` is resolved. | Open — independent review required |
| Reproducibility, retention, and resources | Required fields and no-dense constraints are documented; owner retention/resource decisions, the [GF4-A rehearsal record](GF4_A_SYNTHETIC_REHEARSAL.md), and a 2026-08-22-refreshed macOS ARM64 [development lock](ENVIRONMENT_LOCK.md) are present. The lock hash, code revision, and the rehearsal's seed scope are bound (2026-08-24); retention was verified (2026-08-22); the owner confirmed SHA-256 as the checksum algorithm on 2026-09-15; the reviewer is named with a disclosed conflict of interest, accepted by the owner on 2026-09-15. | The execution per-stratum seed values (manifest section 4); the configuration digest; reviewer acceptance of the review plan and a completed review. | Open — owner and reviewer action required |

## Required owner choices before an execution decision can be requested

The following are decisions, not blanks an agent may infer. Record each answer
in the execution manifest with its evidence URL/version and review date.

1. **Terms and named-holder authority.** *Partly answered:* OISST and ERA5 on
   2026-08-11; MERRA-2 awaits the Decision 0011 Earthdata evidence. For each candidate source, decide
   whether the exact then-current terms and attribution permit this narrow H01
   use. For ERA5 and MERRA-2, name the registered/account holder authorized to
   take the provider action. Do not place a credential or token in the manifest
   or repository.
2. **External retention policy.** *Answered 2026-08-11; location verified
   2026-08-22.* Name the approved raw and derived locations
   outside Git, permitted operators, deletion schedule, and whether any output
   may leave that location. A repository `data/` directory, a Git artifact, or
   an unspecified cloud location is not a sufficient retention decision.
3. **Support/crosswalk authority.** *Answered 2026-10-01 by delegation:* the
   owner asked the AI contributor to choose and adopted the result; see above
   and manifest section 3. Approve the exact basin geometry and ocean
   mask source, version, terms, CRS, antimeridian/coastal convention, weights,
   coverage threshold, sea-ice/error treatment, and predeclared perturbations.
   A documentation-only
   [basin ledger option set](GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md), drafted
   2026-09-20, states the candidate alternatives and their trade-offs. It is a
   decision aid only: it selects nothing and records no owner choice; the
   2026-10-01 selection was made from it.
4. **Statistical lock.** *Answered 2026-09-22.* The owner approved the fixed
   inner split, effective-support rule, block-resampling and multiplicity
   method and level, and the numerical stability and abstention tolerances,
   selecting in full from the
   [pre-registration option set](GF4_DP_01_H01_PREREGISTRATION_OPTIONS.md).
   The exact values are recorded above and in manifest section 3. Independent
   review of those values, and the per-stratum seeds the resampling choice
   requires, remain outstanding.
5. **Operational controls and reviewer.** *Partly answered:* the lock is
   dated and bound (2026-08-24); the reviewer was named 2026-08-22 and the
   disclosed-conflict arrangement accepted 2026-09-15; the reviewer's own
   acceptance of the review plan was shown as pending here (the manifest
   records that the reviewer accepted the plan on 2026-10-03). Confirm the dated environment lock
   or approve a replacement manifest revision; complete cleanup/resume
   behavior, the allowed synthetic GF4-A rehearsal record, and an independent reviewer who will
   review the complete manifest without accepting provider terms on the
   owner's behalf.

## Review outcome and safe route to a buildable study

**Outcome as of 2026-10-03: revise / no-go for H01 execution.** The package records many
owner choices: the statistical lock was completed on 2026-09-22 and the
basin/ocean-mask selection on 2026-10-01, and the terms rows on 2026-10-03.
It remained incomplete on that date. No owner-only evidence item remains: the Decision 0011
Earthdata evidence was recorded, and the WD retention volume re-verified, on
2026-10-03. The
completed ledger and quality semantics, review of the six drafted lineage
arrows and resolution of the other five, review of the owner-confirmed
transform identifiers and per-stratum seeds (2026-10-02), the
configuration digest, independent review, and owner acceptance of the complete
manifest also remain required. The [GF4-A rehearsal record](GF4_A_SYNTHETIC_REHEARSAL.md)
is complete but supplies no execution authority. It deliberately
does not ask the owner to accept an incomplete manifest.

Once those evidence records have been documented, the remaining sequence is:

1. attach the exact source/request, lineage, ledger, statistical, retention,
   environment, resource, and GF4-A rehearsal records to the manifest;
2. obtain a recorded independent review with no unresolved item;
3. ask the owner for the exact Decision-0010 response; and only then
4. build and run the manifested, non-production H01 study.

Even an accepted H01 execution manifest would not authorize a hazard model.
GF5 must still receive authorized H01 evidence and independent reproducibility
review, followed by a compatible peril-local D2--D7 package, before any peril
science implementation can begin.

## Owner response template

Use this response only after the execution manifest contains evidence-backed
answers for every item above and the independent review is attached. A partial
or conditional answer is `revise`, not execution approval.

```text
GF4-DP-01-H01 execution manifest: accept exact manifest | revise <named fields> | decline
Terms decision-maker: Christopher Melhauser | <explicitly named delegate and record>
Independent reviewer: <name and dated accept/revise/decline record>
```

Until an exact `accept` response is recorded against a complete manifest, do
not accept provider terms or credentials, issue a request, retrieve or retain
primary data, write H01 data-bearing code, create a cache/artifact, calculate
a diagnostic, advance GF5, or begin D2--D7/peril work.

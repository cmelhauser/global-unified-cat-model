# GF4-DP-01 H01 owner pre-execution review package

Status: documentation-only decision aid; execution manifest remains incomplete
and unapproved; no data request, retrieval, cache, or analysis is authorized.
Decision 0011 separately permits only the owner's Earthdata account/terms
review.
Date: 2026-08-11 (ledger refreshed 2026-09-15 against the current manifest state)
Owner: Christopher Melhauser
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
| MERRA-2 | Retain the H01 structural-sensitivity role. | [Decision 0011](decisions/0011-gf4dp01-h01-earthdata-terms-review.md) accepts Christopher Melhauser's Earthdata account/terms review only. Account evidence remains required; no data action is authorized. |
| Retention | `/Volumes/WD/gucm-h01/`; Christopher Melhauser only; encrypted volume and local-account permissions; raw and derived artifacts retained five years after independent review; no distribution outside the approved location. | Verified 2026-08-22: the path exists and is empty, the volume reports `FileVault: Yes` and `Owners: Enabled`, and the directory is mode `700` owner `melhauserc`. Re-confirm at execution time; record deletion confirmation when the period ends. |
| Reporting and support | Six initial basins plus separate South Atlantic and Mediterranean; named local seas/sub-basins only when pre-registered with a documented geometry and support, otherwise named unsupported/excluded; source-native summaries, no regridding/imputation/pooling. | Draft and independently review the exact WGS84 basin/ocean-mask ledger. |
| Time, transforms, and diagnostics | E1 1982--1996 development; T1 1997--2010 and T2 2011--2024 outer holdouts; three-month minimum purge; UTC DJF/MAM/JJA/SON strata; approved transform and same-month diagnostic families. | Attach exact implementation identifiers and quality rules. |
| UQ and stability | 90% coverage; FDR `q=0.05`; yearly-block resampling; at least 12 eligible season-years and 10 effective blocks; approved result classes and `0.20` temporal/`0.15` source/crosswalk correlation tolerances; fractional-overlap, centroid, and full-cell crosswalk variants. | The [synthetic rehearsal evidence](GF4_A_SYNTHETIC_REHEARSAL.md) is recorded; attach exact methods and calculations before execution. |
| Resources and environment | 250 GiB external-storage envelope, one worker, 2 GiB memory ceiling, daily OISST/monthly reanalysis slices; latest-at-lock then immutable Micromamba/Conda policy; dated macOS ARM64 [development lock](ENVIRONMENT_LOCK.md), refreshed 2026-08-22. | The lock hash, exact code revision, and seed scope are bound in the [manifest](GF4_DP_01_EXECUTION_MANIFEST.md) section 4 as of 2026-08-24. The configuration digest remains required. |
| Independent review | Reviewer named 2026-08-22 by owner determination: `theonlymuffinbot`. The manifest records the conflict-of-interest disclosure, since the named reviewer also authored the documents under review. On 2026-09-15 the owner accepted this disclosed-conflict arrangement as sufficient independence. | The named reviewer has not yet accepted the review plan, and no review is complete. Both remain required before an execution decision. |

## Execution-manifest completion ledger

`Fixed` means fixed by Decision 0010; it is not a permission to execute.
`Open` means the manifest cannot receive an execution acceptance yet.

| Manifest section | Current evidence-backed state | What must be supplied before owner execution review | Status |
|---|---|---|---|
| Design identity and result boundary | H01 ID, monthly 1982--2024 interval, source-native support, vector definition, descriptive-only result classes, and exclusions are fixed. | Copy the design unchanged and identify the exact document revisions/digests. | Fixed design / manifest record still required |
| Source, terms, access, and assets | Candidate collections, roles, terms URLs, and broad required fields are documented. H01-only OISST/ERA5 owner terms decisions are recorded; Decision 0011 permits only the owner to record Earthdata account/terms evidence. A 13-field request-payload and checksum recording format was drafted 2026-08-22; the owner confirmed SHA-256 as the checksum algorithm on 2026-09-15. No asset/request set exists. | Exact then-current terms/attribution artifacts and review date; named holder/access route; explicit permitted-use, retention, derivative/distribution decision; exact pre-submission request or asset listing; and response IDs. | Open — owner action required |
| Lineage and independence | OISST-to-ERA5 and OISST-to-MERRA-2 are `unproven`; ERA5-to-MERRA-2 is structural sensitivity only. The versioned DAG and its 11-row arrow evidence register were instantiated 2026-08-22 in [manifest](GF4_DP_01_EXECUTION_MANIFEST.md) section 2; every arrow is still `unresolved`. | Resolve each arrow against provider documentation, preserving the restrictions, then obtain independent review. | Open — evidence resolution and independent review required |
| Basin, mask, and support ledger | Required ledger fields and operator order are specified, and a 24-row minimum scaffold with owner-recorded seasons, coverage threshold, crosswalk baseline/sensitivities, and no-imputation rule was drafted 2026-08-22. No geometry, basin name, ocean mask, CRS/convention, source-support row, or permitted-use conclusion has been selected. | Select the basin geometry/names/CRS and ocean mask, then complete the immutable ledger including weights, sea-ice/error rules, and provenance/terms review. | Open — scientific/support decision required |
| Blocked design and uncertainty | Forward E1/E2/E3 chronology, proposed T1/T2 folds, minimum three-month purge, transform and result-class limits are documented as proposed locks. | Exact inner split, climate-regime handling, effective-block rule, coverage criterion, resampling method, multiplicity procedure/control level, and inspectable stability/abstention thresholds. | Open — pre-registration required |
| Reproducibility, retention, and resources | Required fields and no-dense constraints are documented; owner retention/resource decisions, the [GF4-A rehearsal record](GF4_A_SYNTHETIC_REHEARSAL.md), and a 2026-08-22-refreshed macOS ARM64 [development lock](ENVIRONMENT_LOCK.md) are present. The lock hash, code revision, and seed scope are bound (2026-08-24); retention was verified (2026-08-22); SHA-256 is proposed as the checksum algorithm; the reviewer is named with a disclosed conflict of interest. | Owner confirmation of the checksum algorithm; the configuration digest; reviewer acceptance of the review plan and a completed review. | Open — owner and reviewer action required |

## Required owner choices before an execution decision can be requested

The following are decisions, not blanks an agent may infer. Record each answer
in the execution manifest with its evidence URL/version and review date.

1. **Terms and named-holder authority.** For each candidate source, decide
   whether the exact then-current terms and attribution permit this narrow H01
   use. For ERA5 and MERRA-2, name the registered/account holder authorized to
   take the provider action. Do not place a credential or token in the manifest
   or repository.
2. **External retention policy.** Name the approved raw and derived locations
   outside Git, permitted operators, deletion schedule, and whether any output
   may leave that location. A repository `data/` directory, a Git artifact, or
   an unspecified cloud location is not a sufficient retention decision.
3. **Support/crosswalk authority.** Approve the exact basin geometry and ocean
   mask source, version, terms, CRS, antimeridian/coastal convention, weights,
   coverage threshold, sea-ice/error treatment, and predeclared perturbations.
   A documentation-only
   [basin ledger option set](GF4_DP_01_H01_BASIN_LEDGER_OPTIONS.md), drafted
   2026-09-20, states the candidate alternatives and their trade-offs. It is a
   decision aid only: it selects nothing and records no owner choice.
4. **Statistical lock.** Approve the fixed inner split, effective-support rule,
   block-resampling/multiplicity method and level, and numerical stability and
   abstention tolerances. The design lock intentionally does not invent these
   values. A documentation-only
   [pre-registration option set](GF4_DP_01_H01_PREREGISTRATION_OPTIONS.md),
   drafted 2026-09-22, states the candidate alternatives and their
   consequences. It is a decision aid only: it selects nothing and records no
   owner choice.
5. **Operational controls and reviewer.** Confirm the dated environment lock
   or approve a replacement manifest revision; complete cleanup/resume
   behavior, the allowed synthetic GF4-A rehearsal record, and an independent reviewer who will
   review the complete manifest without accepting provider terms on the
   owner's behalf.

## Review outcome and safe route to a buildable study

**Current outcome: revise / no-go for H01 execution.** The package records many
owner choices, but it remains incomplete: Christopher must record the narrow
Decision 0011 Earthdata account/terms evidence; the exact WGS84 basin/ocean-mask
ledger, quality semantics, H01 implementation identifiers and environment
binding, and independent review remain required. The [GF4-A rehearsal record](GF4_A_SYNTHETIC_REHEARSAL.md)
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

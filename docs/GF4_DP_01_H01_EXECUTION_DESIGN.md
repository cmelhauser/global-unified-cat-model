# GF4-DP-01 H01 pre-execution design lock

Status: documentation-only draft for completing the H01 execution manifest; not a
completed or owner-approved manifest; no provider access, request, retrieval,
code, analysis, or scientific result is authorized
Date: 2026-08-10
Update 2026-10-22: the owner accepted the H01 execution manifest on 2026-10-04;
Stage A and B are complete, Stage C (data) is in progress with OISST and MERRA-2
verified and ERA5 outstanding, Stage D is held; see the
[manifest](GF4_DP_01_EXECUTION_MANIFEST.md).
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Authority: [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
Accepted design: [GF4-DP-01 H01 review package](GF4_DP_01_REVIEW_PACKAGE.md)
Required approval artifact: [GF4-DP-01 H01 execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md)
Later owner values: the 2026-09-22 statistical pre-registration (inner split,
effective-support rule, resampling, multiplicity level and procedure, result
classes) is recorded in [manifest](GF4_DP_01_EXECUTION_MANIFEST.md) section 3
and fills the corresponding "must fix" slots below; this template is unchanged.

## Purpose, authority, and hard boundary

This document translates the accepted H01 research-design boundary into a
proposed, reviewable pre-execution design. It is a companion to—not a
replacement for—the required execution manifest. It supplies the fields,
proposed locks, review criteria, and stop conditions that the manifest must
resolve before the owner can consider a separate execution decision.

It does not complete any manifest field, select a provider asset, reach a
terms, credential, lineage, or retention conclusion, or authorize a source
request. It creates no code, synthetic fixture, mask, cache, data artifact,
numerical output, or scientific result. The state remains exactly the one set
by [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md): the H01
design is accepted and its execution is held.

The design must remain a context-only, descriptive question:

> Within declared tropical-cyclone-basin × climatological-season strata, how
> stable is the same-month association between monthly SST anomalies and
> monthly mean-flow 200–850-hPa vector wind-difference anomalies across the
> H01 reference and structural-sensitivity paths?

The accepted H01 design fixes the 1982-01 through 2024-12 window, source-native
ocean support, vector wind difference, ERA5–MERRA-2 structural-sensitivity
boundary, and result-class limits. It excludes tropical-cyclone occurrence,
track, intensity, wind footprint, coastal inundation, every other peril
endpoint, prediction, causation, validation, and a generative dependence
claim. See the [accepted H01 package](GF4_DP_01_REVIEW_PACKAGE.md) and the
[GF3 protocol](GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md).

## 1. Completion state and immutable design boundary

The following distinction prevents a future manifest from accidentally
recasting an H01-scoped design role as a global source, method, or data
acceptance.

| Item | State in this document | Required future manifest action |
|---|---|---|
| GF3-H01-ocean-atmosphere-sst-wind-difference-context-v0.1 | Accepted H01 identifier and context-only scope | Copy unchanged; a change requires an owner revision of the design/manifest route. |
| Study period | Accepted: 1982-01 through 2024-12, monthly UTC semantics | State exact inclusive timestamps and demonstrate that no later coverage enters a request or transform. |
| Candidate roles | Accepted within H01 only: OISST SST diagnostic, ERA5 reference context, MERRA-2 structural sensitivity | Record exact future collection/release/asset/request and retain the H01-only role/prohibited-role statements. |
| Candidate source access | Unresolved | Record official terms artifact, access/account requirement, attribution, permitted-use, derivative/distribution, and retention conclusions; obtain the owner's terms decision. |
| Basin, ocean mask, and crosswalk | Unresolved | Attach the versioned ledger in section 2, including immutable geometry/mask references and a reviewable operator order. |
| Transform, null, multiplicity, and uncertainty parameters | Proposed locks only | Resolve every manifest-required field before owner review; do not substitute a post hoc choice. |
| Data, code, cache, grid, schema, or result | Absent and unauthorized | Do not create any. A future execution decision may authorize only the fully manifested non-production study. |

The candidate source relationship restrictions remain unchanged: OISST↔ERA5 and
OISST↔MERRA-2 are unproven for independence (as of 2026-08-10; the owner confirmed `dependent` for OISST ↔ MERRA-2 over 1982-01 -- 2006-03 on 2026-10-02, manifest section 2), while ERA5↔MERRA-2 can be used
only as structural sensitivity. Agreement is never independent validation or
truth. The execution manifest must preserve a versioned lineage DAG and the
pairwise restrictions from the [H01 package](GF4_DP_01_REVIEW_PACKAGE.md).

## 2. Basin × ocean-mask/crosswalk ledger

The execution manifest must attach one immutable ledger row for every
basin ID × ocean-mask ID × source-support ID × crosswalk-version combination
that could enter a reported stratum. A basin is a descriptive stratum and
possible spatial holdout, not a track catalogue, event definition, validation
set, or peril endpoint. No basin polygon, ocean mask, or common analysis grid
is selected by this document.

### Required ledger fields

| Field | Manifest-required content | Lock / stop condition |
|---|---|---|
| Ledger identity | Stable ledger ID, semantic version, date, and immutable digest/reference | Any geometry, mask, operator, or weight change creates a new ledger version and requires review. |
| Basin identity and role | Stable basin ID/name; reporting, conditioning, or holdout role; source authority and version | Do not infer basin boundaries from a source product or TC records. |
| Season definition | Climatological-season mapping, hemisphere/calendar convention, and UTC statement | Fix before evaluation; never construct a data-driven season grouping. |
| Geometry reference | Source, version, CRS, antimeridian/polar/coastline convention, validity interval, immutable asset reference, and provenance/terms review pointer | An unresolved geometry, boundary convention, or permitted-use conclusion blocks execution. |
| Ocean-mask identity and role | Mask source/version, native support, sea/land/coastal semantics, treatment of islands and marginal cells | A mask is not an observation and may not create land, coastal, or event-scale claims. |
| Source-support identity | For each future candidate path: native coordinates, calendar, vertical-level pairing, units, missing/quality semantics, and coverage period | Do not resample to a common production grid or silently treat support mismatch as comparability. |
| Membership rule | Within/intersects/fractional-overlap rule, partial-cell threshold, antimeridian handling, and invalid-cell behavior | The rule remains fixed across an outer-fold comparison unless the sensitivity is predeclared. |
| Weight and denominator rule | Area/coverage weighting, valid-area denominator, and treatment of partial/missing support | Never replace missing, sea-ice, or outside-support values with zero. |
| Sea-ice and error rule | OISST sea-ice/error-field handling, production-era treatment, and resulting uncertainty/sensitivity record | Unreviewed handling of sea ice, uncertainty, or production-era change blocks execution. |
| Operator order | Ordered native-support QC, time aggregation, vector computation, masking, weighting, summary, and development-only transform operations | No operation may be reordered after a result is inspected without a manifest revision. |
| Coverage diagnostic | Month-level valid area/count, weighted coverage fraction, excluded-support reason, and unsupported flag | A stratum below its predeclared coverage criterion is abstained, not pooled or imputed. |
| Crosswalk perturbation | Predeclared plausible boundary/mask/weight sensitivity variants and reporting rule | Do not present one boundary choice as structurally certain. |
| Review record | Reviewer, review date, lineage/terms link, and accept/revise/decline disposition | Missing independent review blocks owner execution approval. |

### Proposed operator-order lock

The manifest must either adopt this order unchanged or identify an explicit
revision before any execution decision. It preserves source-native support and
makes non-commuting operations auditable, consistent with the
[regionalization framework](REGIONALIZATION_FRAMEWORK.md).

1. Verify the future request's exact collection/release/as-of rule and the
   ledger's source-support and geometry versions.
2. Apply source-native validity, quality, missingness, sea-ice, and
   level-pairing rules without filling invalid values.
3. Restrict records to the frozen 1982-01 through 2024-12 UTC period. Aggregate
   OISST daily values to a calendar month only under an approved request and a
   documented valid-coverage rule; preserve provider monthly semantics for the
   reanalysis paths.
4. Align the two wind levels on coincident native monthly support, then calculate
   U200 − U850 and V200 − V850. Treat vector magnitude as the accepted secondary
   diagnostic only; do not substitute it for the primary component-level
   context question.
5. Apply the declared basin × ocean-mask membership and fractional/area-weight
   rules at native support, producing basin-month summaries and coverage
   diagnostics without constructing a common output grid.
6. Fit each seasonal/anomaly/trend transform using only the applicable
   development chronology, then apply the frozen transform to its outer
   holdout. Preserve raw and transformed diagnostic series separately.
7. Compute only predeclared stratum-level diagnostics, uncertainty estimates,
   and abstention flags. No step may materialize a dense global time × variable
   × region array or a dense event cube.

The manifest must state whether a transform is applied before or after a basin
summary where the above order is not specific enough for a field. That choice is
part of the estimand; it cannot be selected after inspection. The sparse and
native-support boundary follows [ARCHITECTURE.md](ARCHITECTURE.md) and
[REGIONALIZATION_FRAMEWORK.md](REGIONALIZATION_FRAMEWORK.md).

## 3. Frozen period, blocked evaluation, and purge/embargo design

### Proposed chronological design

The frozen H01 study window begins in 1982, even though some candidate source
collections have earlier coverage. The first observing-era block therefore
serves as the initial development anchor rather than a pseudo-holdout without
prior H01-window development history. The proposed forward-only outer
evaluation prevents later records from fitting a transform used on an earlier
held-out block.

| Block | Inclusive period | Role in proposed forward evaluation |
|---|---|---|
| E1 | 1982-01 through 1996-12 | Initial development anchor; never described as an out-of-sample test. |
| E2 | 1997-01 through 2010-12 | Outer temporal holdout T1 after the leading P-month embargo; T2 may use eligible E1+E2 development only under the frozen rolling-origin protocol. |
| E3 | 2011-01 through 2024-12 | Outer temporal holdout T2 after the leading P-month embargo; development is eligible E1+E2 records after the T2 boundary purge. |

Before either outer fold is inspected, use a proposed inner forward split inside
E1: 1982-01 through 1989-12 for initial fitting and 1990-01 through 1996-12 for
tuning/checking, with the same two-sided P-month boundary treatment described
below. The owner-approved manifest must fix this inner split or an explicitly
revised, chronological replacement before execution.

For T1, fit seasonal cycle, anomaly reference, trend treatment, scaling,
quality thresholds, coverage criteria, crosswalk choice, and every tuning
decision only from the permitted E1 chronology and its inner split. For T2,
use E1+E2 only as a declared rolling-origin development chronology to refit
already-selected procedures; T1 outcomes may not change the primary transform,
metric, threshold, sensitivity family, effective-support rule, or result-class
criterion. Store every transform/version as a fold-specific manifest object.
No random cell, daily-record, or month split is allowed, and no outer-fold
outcome may select or revise a primary rule.

### Proposed basin holdout design

After the ledger is complete, reserve each eligible whole basin in turn as a
separate spatial-transfer stress test. All months and all source-native cells
of the held basin remain outside fitting/tuning for that test. Basin holdouts
are not license to pool basins, borrow an event label, or treat other basins as
independent validation. If the number of eligible basins or their effective
support cannot satisfy the predeclared rule, record unsupported for spatial
transfer and do not substitute neighbouring-cell splits.

The primary temporal and whole-basin checks must be reported as separate axes.
A fully crossed basin × era evaluation may be added only if its effective
support is documented before inspection; it must not be introduced to rescue a
weak result.

### Purge and embargo lock

For each outer temporal boundary, define a whole-calendar-month purge length:

    P = max(3 months, longest declared lag, longest aggregation window,
            longest smoothing/declustering window)

P is applied on **both sides** of every outer boundary: remove the P complete
calendar months immediately before the boundary from eligible development and
embargo the P complete calendar months immediately after it from that fold's
outer score. Under the accepted zero-lag/no-unannounced-smoothing design,
P = 3 months: T1 excludes 1996-10 through 1996-12 from development and
1997-01 through 1997-03 from the T1 score; T2 excludes 2010-10 through
2010-12 from development and 2011-01 through 2011-03 from the T2 score; the
E1 inner boundary excludes 1989-10 through 1989-12 from inner fitting and
1990-01 through 1990-03 from inner tuning/checking. If a declared lag,
aggregation window, smoothing, or declustering window increases P, enumerate
the revised months before execution and revise the manifest for owner review.
H01's primary association is same-month (lag = 0); a non-zero lag, unannounced
smoothing, or a shorter purge requires manifest revision and owner review. The
requirement implements the GF3 blocked/purged evaluation rule in
[GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md](GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md).

## 4. Transform, null, multiplicity, and uncertainty locks

### Transform and estimand lock

Every future result record must carry these identifiers: ledger version, basin
ID, season ID, source path, wind component, outer fold, transform ID,
association measure, null ID, and multiplicity-family ID. The primary
components are U200 − U850 and V200 − V850; vector magnitude is secondary only.
The future manifest must predeclare the named linear and rank measures, their
treatment of ties/missingness, and whether an uncertainty interval is attached
to each. It may not select a measure after looking at results.

The following diagnostics are distinct estimands and must not be silently
collapsed:

| Transform ID | Required treatment |
|---|---|
| Raw | Retain as a context diagnostic only; it cannot be presented as an unconfounded association. |
| Seasonally adjusted | Fit seasonality only from the fold's development chronology; apply the frozen mapping to its holdout. |
| Trend sensitive | Retain the declared trend/reference treatment and report its sensitivity. |
| Detrended | Fit the declared trend treatment only in development; do not use future or held-out information. |

No imputation may turn missing, masked, sea-ice, or outside-support values into
zero. A change to the seasonal baseline, trend treatment, anomaly convention,
mask, weighting, or summary order is a new transform ID and a predeclared
sensitivity—not a replacement for the primary result.

### Null and comparator lock

For each predeclared stratum, source path, wind component, transform, and outer
fold, the proposed descriptive null is:

> After the declared seasonal/anomaly/trend treatment and source-native support
> rules, the same-month SST anomaly and named wind-difference component have no
> stable descriptive association at the declared support.

This is not a null of causation, predictability, peril relevance, independent
validation, or source truth. The required comparator is the difference between
the ERA5 reference-context diagnostic and the MERRA-2 structural-sensitivity
diagnostic under the same declared ledger version, role-specific source-support
rows, fold, transform, and diagnostic family. It is a robustness comparison
only; no agreement may be reported as validation.

### Multiplicity lock

Before execution review, the manifest must enumerate a fixed family over:

    basin/season × wind component × source path × outer fold × transform
    × association measure × predeclared crosswalk sensitivity

It must name one field-significance or false-discovery-rate procedure and a
spatial-temporal-dependence-preserving null/resampling calibration appropriate
to that family. The procedure, nominal control level, and treatment of
sensitivity diagnostics are manifest-required; this draft does not select a
numeric level. Adding a basin, season, metric, lag, threshold, source path, or
crosswalk after inspection expands the family and requires a revised manifest.
Multiplicity adjustment alone never upgrades a finding to causal, predictive,
or validated status.

### Uncertainty and effective-support lock

The future manifest must state a predeclared block-resampling or
effective-sample-size method and its development-only rule for selecting block
length. It must report effective blocks/support rather than raw grid-cell or
month counts. The following uncertainty axes are compulsory:

| Axis | Required future sensitivity or report |
|---|---|
| Time and observing era | T1 and T2 results, finite-period coverage, and development/holdout provenance. |
| Regionalization | Ledger version plus declared basin/mask/weight perturbations. |
| Source structure | ERA5 reference path versus MERRA-2 structural sensitivity, with no validation inference. |
| OISST support | Error, sea-ice, missingness, production-era handling, and coverage loss. |
| Transform | Raw, seasonally adjusted, trend-sensitive, and detrended diagnostics as separate estimands. |
| Sampling dependence | Block definition, effective support, resampling/interval method, and any failed calibration. |
| Multiple diagnostics | Fixed family, control procedure, and adjusted/unadjusted status. |

The owner-approved manifest must supply a numeric effective-support rule and a
scientific rationale before execution. This document intentionally does not
invent one. Lack of an approved rule is an execution stop, not permission to
use raw sample counts.

## 5. Stability, result classes, and abstention locks

H01 can produce only the GF3 classes unsupported, exploratory, or replicated
descriptive. It can never produce a causal, predictive, validation, hazard, or
generative result. Any future label must state its folds, ledger version, source
paths, transform IDs, uncertainty procedure, and effective support.

| Condition | Required disposition |
|---|---|
| Terms/access, exact source request, retention, lineage, ledger, or independent-review field unresolved | Stop before H01 execution; no H01 data access, data-bearing code, cache, or result. The separate GF4-A synthetic rehearsal remains governed only by Decision 0006. |
| Native support, monthly alignment, basin coverage, or effective support fails the approved criterion | Unsupported; do not fill, pool, or extrapolate. |
| A required outer temporal fold cannot be evaluated as declared | Unsupported for the affected stability claim; state why. |
| Sign, magnitude, support, or interval is unstable across required folds, source paths, or predeclared crosswalk sensitivities | Unsupported or abstain; do not average away disagreement. |
| ERA5 and MERRA-2 agree | At most two-path structural-sensitivity evidence; never independent validation or truth. |
| One or more predeclared diagnostics are available but blocked replication/stability is incomplete | Exploratory only. |
| All predeclared temporal checks, eligible spatial-transfer checks, lineage review, multiplicity/UQ rules, and source-sensitivity conditions meet the owner-approved manifest | May be considered replicated descriptive; it remains context-only and cannot advance GF5 without independent reproducibility review and a separate owner decision. |

Before any execution decision, the manifest must convert the qualitative
stability conditions above into inspectable thresholds/tolerances and identify
which conditions are necessary for each result class. Any unexplained threshold
change after execution begins is a stop and revision trigger.

## 6. Manifest, checksum, retention, environment, and resource requirements

No artifact is created by this section. It specifies what a future,
owner-reviewed manifest would need to identify before a narrow H01 execution
could be considered.

| Control group | Required manifest record | Non-negotiable boundary |
|---|---|---|
| Design identity | H01 ID, Decision 0010, this design-document revision/digest, frozen period, result boundary, and prohibited claims | A mismatch is a manifest revision, not an execution-time choice. |
| Source/request | Exact collection/release/asset IDs, request payloads, variables, levels, calendar/as-of/final-vintage rule, official terms artifacts, terms review date, attribution, and owner decision | Candidate roles do not supply access or permitted-use authority. |
| Lineage | Versioned DAG from source through support, masks, temporal aggregation, transform, diagnostic, and output; pairwise-independence verdicts | Do not call provider separation independent validation. |
| Integrity | Approved checksum algorithm and digest for every future input, ledger, request, environment lock, code revision, output, and manifest; verification time and verifier | Do not assume an algorithm or checksum already exists; never place raw assets in Git. |
| Retention | Owner-approved raw/derived locations outside Git, access controls, encryption/access policy where applicable, retention/deletion schedule, and purge confirmation | No credentials, tokens, raw source data, or derived data artifacts belong in the repository. |
| Environment | Immutable environment-lock reference, interpreter/OS/architecture, package hashes, code revision, deterministic-seed scope, and configuration digest | Do not use an unpinned live environment as reproducibility evidence. |
| Resources | Exact temporal chunk, spatial tile, worker/concurrency cap, peak-memory ceiling, intermediate-footprint ceiling, storage budget, interruption/resume behavior, and cleanup path | No dense global time × variable × region allocation or dense global event cube. |
| Output boundary | Proposed result-table/figure identifiers, output hashes, access class, and deletion/retention policy | No production cache, grid, schema, pipeline stage, or peril output is created. |

### Synthetic sparse-safety rehearsal requirement

Any process rehearsal before execution must remain within the accepted
synthetic/no-primary-data GF4-A boundary in
[Decision 0006](decisions/0006-gf4a-synthetic-protocol-rehearsal.md). The future
manifest must point to a reproducible rehearsal record that demonstrates only
all of the following with demonstrably synthetic, non-provider inputs:

1. The ledger and fold records can be read without a data request.
2. Temporal chunks and spatial tiles remain within declared resource bounds.
3. A streaming/tiled reduction avoids dense global time × variable × region
   allocation and preserves the sparse-event invariant where relevant.
4. The P-month purge, complete-basin holdout, multiplicity-family expansion,
   and abstention paths are mechanically detectable.
5. Interruption, resume, checksum-verification, and cleanup paths do not create
   an undeclared persistent cache.

This document neither creates nor extends authority for that rehearsal:
Decision 0006 alone governs any demonstrably synthetic fixtures or code. A
synthetic pass is a process control only; it is not H01 execution, a data,
scientific, validation, or GF5 result.

## 7. Independent review checklist

The owner should not be asked to decide on execution until an independent
reviewer has checked the completed manifest against this list. The reviewer must
be named in the manifest, have access to the documentary evidence needed for
the review, and record accept, revise, or decline for each section. The
reviewer does not accept provider terms on the owner's behalf unless a separate
owner record explicitly delegates that authority.

### Scope and provenance

- [ ] H01 ID, 1982–2024 period, monthly semantics, vector difference, candidate
  roles, and result exclusions match the accepted H01 package.
- [ ] Exact source assets/requests, final-vintage/as-of rules, terms artifacts,
  attribution, permitted-use, retention, and owner terms decisions are
  complete; no candidate role is presented as a global selection.
- [ ] The lineage DAG includes source, observation/assimilation caveats,
  mask/crosswalk, transform, and comparator lineage; OISST-to-reanalysis
  independence remains unproven and ERA5–MERRA-2 remains sensitivity-only.

### Support and statistical design

- [ ] Every basin × ocean-mask ledger row has immutable provenance, CRS,
  antimeridian/coastal rules, native support, operator order, weights,
  coverage/sea-ice/error handling, perturbations, and abstention behavior.
- [ ] E1, E2, and E3; forward holdouts T1 and T2; whole-basin eligibility; and
  the derived P-month purge are exact and testable.
- [ ] Development-only seasonal/anomaly/trend treatment, no-imputation rule,
  component/magnitude roles, zero-lag primary design, null, comparator,
  diagnostic family, multiplicity procedure, effective-support rule, and UQ
  methods are complete before execution.
- [ ] The required result-class and abstention rules prohibit causal,
  predictive, validation, peril, and generative framing.

### Reproducibility and operations

- [ ] Manifest/request digests, checksum algorithm, environment lock, code
  revision, seed scope, output hashes, retention/deletion locations, and
  resource ceilings are complete and reviewable outside Git.
- [x] The [synthetic GF4-A rehearsal record](GF4_A_SYNTHETIC_REHEARSAL.md)
  demonstrates the no-dense and blocked-split controls using only demonstrably
  synthetic inputs. It is not H01 execution evidence.
- [ ] No credential, raw data, cache, data-derived artifact, production grid,
  schema, pipeline stage, or H01 data-bearing/peril code is present or implied
  by the manifest. Any separate synthetic GF4-A code remains bounded by
  Decision 0006 and cannot imply H01 execution.
- [ ] The reviewer records unresolved items explicitly; any unresolved item is
  a revise or decline, never a conditional execution approval.

## 8. Owner decision and stop condition

Only a completed execution manifest and its independent review may be returned
to Christopher Melhauser for the separate decision mandated by Decision 0010:

> GF4-DP-01-H01 execution manifest: accept exact manifest | revise named
> fields | decline

Until that explicit acceptance exists, stop H01 at documentary review. Do not
accept provider terms or credentials, issue an H01 request, retrieve or retain
H01 data, write H01 data-bearing code, materialize an H01 cache/artifact,
calculate an H01 diagnostic, publish an H01 result, advance GF5, define a grid
or schema, or begin regional/peril D2–D7 work. Decision 0011 separately permits
only Christopher Melhauser's Earthdata account/terms review. The separate GF4-A
rehearsal may use demonstrably synthetic fixtures/code only under Decision 0006;
it does not execute H01. Even a later execution-manifest acceptance would authorize only
the manifested non-production H01 study; it would not authorize a Global
Context Contract, hazard implementation, or data reuse.

## Governing local documents

- [Decision 0010 — H01 design acceptance and execution hold](decisions/0010-gf4dp01-h01-design-acceptance.md)
- [GF4-DP-01 H01 accepted study design](GF4_DP_01_REVIEW_PACKAGE.md)
- [GF4-DP-01 H01 execution-manifest template](GF4_DP_01_EXECUTION_MANIFEST.md)
- [Decision 0005 — GF3 governance](decisions/0005-gf3-descriptive-dependence-governance.md)
- [Global dependence research protocol](GLOBAL_DEPENDENCE_RESEARCH_PROTOCOL.md)
- [Regionalization framework](REGIONALIZATION_FRAMEWORK.md)
- [Architecture and repository structure](ARCHITECTURE.md)
- [Decision 0006 — synthetic GF4-A protocol rehearsal](decisions/0006-gf4a-synthetic-protocol-rehearsal.md)

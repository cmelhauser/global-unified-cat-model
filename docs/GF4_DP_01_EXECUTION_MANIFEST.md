# GF4-DP-01 H01 execution manifest — required pre-execution template

Status: required template; not prepared or owner-approved; no provider access,
retrieval, or analysis is authorized
Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Authority: [Decision 0010](decisions/0010-gf4dp01-h01-design-acceptance.md)
Related design: [GF4-DP-01 H01 package](GF4_DP_01_REVIEW_PACKAGE.md)

## Purpose and hard boundary

Decision 0010 accepts the H01 research design while holding its execution. This
template is the only next documentation artifact that could support a later
request for data-bearing execution. Completing a draft does not authorize a
provider account, terms acceptance, credentials, request, download, cache,
analysis, result, GF5, grid, schema, or peril work.

Do not replace the placeholders below with assumptions. Cite the official
source/terms artifact, record the reviewer and date, and stop at any unresolved
or incompatible conclusion.

## 1. Exact source, access, and terms register

| H01 role | Exact collection/release/asset/request | Final-vintage/as-of rule | Terms URL/version/date and attribution | Permitted-use, retention, derivative/distribution conclusion | Owner-authorized terms decision | Status |
|---|---|---|---|---|---|---|
| OISST v2.1 SST context/diagnostic | `<required>` | `<required>` | `<required>` | `<required>` | Christopher Melhauser / `<date>` | `unresolved` |
| ERA5 final reference context | `<required>` | `<required>` | `<required>` | `<required>` | Christopher Melhauser / `<date>` | `unresolved` |
| MERRA-2 structural sensitivity | `<required>` | `<required>` | `<required>` | `<required>` | Christopher Melhauser / `<date>` | `unresolved` |

## 2. Provenance and lineage

Attach a versioned DAG and pairwise register for every source, requested asset,
mask, transform, and comparator. Preserve these minimum design restrictions:

| Pair | Existing restriction | Required execution-manifest outcome |
|---|---|---|
| OISST ↔ ERA5 final | `unproven`; never independent validation | `<audit shared observations/assimilation/transforms or stop>` |
| OISST ↔ MERRA-2 | `unproven`; never independent validation | `<audit shared observations/assimilation/transforms or stop>` |
| ERA5 final ↔ MERRA-2 | structural sensitivity only; never independent truth | `<confirm scope and any shared lineage>` |

## 3. Support, design, and uncertainty lock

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

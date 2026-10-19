# Product-level data inventory records

This directory holds one Markdown record per research lead or closely related
product family. These records turn cited leads into audited leads without
authorizing retrieval or assigning final modelling roles. Use the authoritative
[data-admission state machine](../DATA_AVAILABILITY.md#data-admission-state-machine)
for any later promotion.

[Decision 0007](../decisions/0007-gf1-global-variable-governance.md) and
[Decision 0008](../decisions/0008-gf2-global-source-role-governance.md) accept
governance only. They do not select a product or source role, accept terms, or
authorize credentials or retrieval. [Decision 0010](../decisions/0010-gf4dp01-h01-design-acceptance.md)
accepts the H01 research
design under a hard pre-execution hold. Only NOAA OISST v2.1, ERA5 monthly
pressure-level means, and MERRA-2 `M2IMNPASM_5.12.4` have H01-scoped candidate
design roles; none is globally selected or accepted. The owner must approve the
[H01 execution manifest](../GF4_DP_01_EXECUTION_MANIFEST.md) (manifest accepted 2026-10-04; Stage D held) before any terms,
credential, access, request, checksum, retention, or retrieval action, apart
from the owner-only Earthdata account/terms review permitted by
[Decision 0011](../decisions/0011-gf4dp01-h01-earthdata-terms-review.md), and the
design decision does not authorize analysis or results.

Each record must include:

- Stable product ID, version/collection, publisher, official landing page, and
  citation.
- Public access route, authentication/terms requirements, and reuse status.
- Native coverage, resolution/cadence, latency/update behavior, and known gaps.
- Candidate role(s), explicitly marked unassigned until a peril-local decision.
- Provenance controls: request/version fields, checksum expectation, and
  retention expectation.
- Linked corpus evidence, validation/leakage considerations, and the decision
  required before use.

Use `proposed data candidate` only in a D4 peril package or a future
data-bearing GF4-DP research decision draft. H01's accepted design does not
promote any record: its three scope-limited candidates remain unselected until
the owner approves the [execution manifest](../GF4_DP_01_EXECUTION_MANIFEST.md)
(accepted 2026-10-04; Stage D held).
Only a separate, explicit owner acceptance of that manifest can authorize H01's
exact, bounded retrieval and manifested descriptive analysis/results. It cannot
authorize a peril cache, grid, schema, validation claim, science stage, data
reuse, GF5, or any peril-local work. An accepted **GF5 plus compatible D2--D7** package is
required before a source can be used in a regional/peril implementation.
`screened out` must state the incompatibility and a possible remedy, if any.

Current records are the cross-peril [recency-pass product audit](recency_products.md),
the [Global Foundation reanalysis comparison](reanalysis_comparison.md), the
[ERA5 hourly single-levels product record](era5_hourly_single_levels.md), and
the peril-family public-data lead records for [TC and hail](tc_hail.md),
[flood and coastal](flood_coastal.md), and
[wildfire and drought](wildfire_drought.md).
All global/peril roles remain unassigned; the comparison identifies the three
H01-only candidates without promoting any of them to a selected or accepted
source.

Legacy labels such as FLOOD-01, Drought D-01--D-04, and Coastal C-01--C-04 are
traceability shorthand only. See the canonical
[all-peril dependency map](../PERIL_DEPENDENCY_MAP.md) before proposing a
source role.

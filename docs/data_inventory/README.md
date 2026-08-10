# Product-level data inventory records

This directory holds one Markdown record per research lead or closely related
product family. These records turn cited leads into audited leads without
authorizing retrieval or assigning final modelling roles. Use the authoritative
[data-admission state machine](../DATA_AVAILABILITY.md#data-admission-state-machine)
for any later promotion.

[Decision 0007](../decisions/0007-gf1-global-variable-governance.md) and
[Decision 0008](../decisions/0008-gf2-global-source-role-governance.md) accept
governance only. They do not select a product or source role, accept terms, or
authorize credentials or retrieval. [Decision 0009](../decisions/0009-gf4dp01-package-preparation-authorization.md)
permits documentation preparation only for the [proposed/unaccepted GF4-DP-01 H01 review package](../GF4_DP_01_REVIEW_PACKAGE.md).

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
data-bearing GF4-DP research decision draft. An accepted **GF4-DP** package can
authorize only its exact, manifested, chunked/tiled global research retrieval
and analysis; it cannot
authorize a peril cache, grid, schema, validation claim, or science stage. An
accepted **GF5 plus compatible D2--D7** package is required before a source can
be used in a regional/peril implementation. `screened out` must state the
incompatibility and a possible remedy, if any.

Current records include the cross-peril [recency-pass product audit](recency_products.md);
the [Global Foundation reanalysis comparison](reanalysis_comparison.md); all of
their roles remain unassigned.

Legacy labels such as FLOOD-01, Drought D-01--D-04, and Coastal C-01--C-04 are
traceability shorthand only. See the canonical
[all-peril dependency map](../PERIL_DEPENDENCY_MAP.md) before proposing a
source role.

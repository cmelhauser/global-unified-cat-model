# Product-level data inventory records

This directory holds one Markdown record per research lead or closely related
product family. These records turn cited leads into audited leads without
authorizing retrieval or assigning final modelling roles. Use the authoritative
[data-admission state machine](../DATA_AVAILABILITY.md#data-admission-state-machine)
for any later promotion.

Each record must include:

- Stable product ID, version/collection, publisher, official landing page, and
  citation.
- Public access route, authentication/terms requirements, and reuse status.
- Native coverage, resolution/cadence, latency/update behavior, and known gaps.
- Candidate role(s), explicitly marked unassigned until a pilot decision.
- Provenance controls: request/version fields, checksum expectation, and
  retention expectation.
- Linked corpus evidence, validation/leakage considerations, and the decision
  required before use.

Use `proposed data candidate` only in a D4 pilot or GF4 research decision
draft. Use `accepted source / retrieval authorized` only after the compatible
D2--D7 pilot package or explicitly scoped GF4 research package is accepted.
`screened out` must state the incompatibility and a possible remedy, if any.

Current records include the cross-peril [recency-pass product audit](recency_products.md);
the [Global Foundation reanalysis comparison](reanalysis_comparison.md); all of
their roles remain unassigned.

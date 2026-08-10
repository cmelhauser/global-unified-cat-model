# 0008 — GF2 global source-role, terms, and lineage governance

Status: accepted
Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Prerequisites: Decisions 0004 and 0007 accepted
Evidence snapshot: `d81493f7a4a9bba7da3cc22b3aa8effa4d1f91cb`
Acceptance: 2026-08-10 — Christopher Melhauser, explicit `1` response to the
plain-language GF2 owner prompt in this task; governance-only acceptance

## Context and corpus evidence

The [Reanalysis and global-source selection protocol](../REANALYSIS_SELECTION_PROTOCOL.md),
[global reanalysis and specialist-source comparison](../data_inventory/reanalysis_comparison.md),
and [Global Foundation owner-review package](../GLOBAL_FOUNDATION_OWNER_REVIEW.md)
define a layered source-role policy. It requires later proposals to identify an
exact product/collection/run/release, terms conclusion, vintage/as-of policy,
native support, source-lineage DAG, provenance plan, and pairwise-independence
verdict before a source can be proposed for use.

The evidence package documents known non-independence and terms warnings,
including ERA5-to-ERA5-Land forcing, IMERG parent lineage, GloFAS forcing and
calibration, CHIRPS parent paths, and unresolved intended-use or delivery terms
for some specialist products. Provider names and public landing pages do not
establish a validation or permitted-use conclusion.

## Options considered

| Option | Description | Consequence |
|---|---|---|
| A | Accept the GF2 layered source-role, terms, vintage, lineage, and independence governance as written | Establishes required source-admission controls without selecting a product or accepting terms |
| B | Revise GF2 | Retains the gate while role or audit requirements are reconsidered |
| C | Defer GF2 | Keeps all products as research leads and blocks data-bearing GF4-DP and GF5 |

## Decision and rationale

**Option A is accepted.** Future work must select source roles rather than a
universal “best” reanalysis. It must distinguish context, structural
sensitivity, specialist diagnostic, calibration, and independent validation;
the latter requires documented non-overlap, not merely a different product
name. It must preserve exact version, final/preliminary state, terms artifact,
lineage, access and retention conclusion, transformations, and provenance.

This decision accepts governance only. ERA5, MERRA-2, JRA-3Q, IMERG, OISST,
ESA CCI Soil Moisture, SMAP, and every other lead remain unselected. No terms,
credential, product, role, source, validation claim, or data request is
accepted by this record.

## Validation and uncertainty consequences

Every later comparison must record a pairwise `dependent`, `unproven`, or
`conditionally viable` independence verdict, including shared forcing,
assimilation, gauges, satellites, calibration, and transformations. Any final
study must stratify or abstain where source support, observing era, version,
or lineage makes an inference unstable.

## Data licence/access consequences

Public discovery is not a permitted-use conclusion. An exact future
data-bearing package must identify the terms URL/version/review date,
authorized terms decision-maker, attribution, access route, derivative and
retention rights, and its signed-off permitted-use conclusion before any
retrieval or analysis.

## Implementation boundary

GF2 closes the source-role governance gate only. It permits preparation of a
review-only, exact GF4-DP-01 package; it does not authorize that study, primary
data retrieval, credential or terms acceptance, caching, a grid, schema,
pipeline stage, peril method, GF5, or any numerical/scientific result.

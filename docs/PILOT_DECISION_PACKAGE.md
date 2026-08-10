# Pilot decision package

Status: generic template; D1 accepted for TC; active proposal is blocked/paused
pending proposed Global Foundation sequencing and conveys no approval
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot

## Purpose

This template turns a bounded pilot intent into one compatible D2--D7 proposal
after any accepted shared Global Context Contract has handed off its permitted
semantics and evidence limits.
It prevents a data source, grid, validation score, or baseline from being
selected in isolation. Complete it only for the D1 pilot; do not use it to
silently expand scope to the other perils.

No primary-data retrieval, credential/terms acceptance, cache creation, schema
writer, or science-stage code is permitted while this package is proposed.
Those activities need owner acceptance of the compatible D2--D7 package.

The active TC-specific proposal is [Decision 0003](decisions/0003-tc-wind-pilot-package-readiness.md).
It is deliberately not acceptance-ready and is paused by the proposed
[Global Foundation re-sequencing](decisions/0004-global-foundation-resequencing.md).
Its independent-validation, terms, support, and complete-baseline gates remain
open.

## 1. D1/D2 — pilot intent and endpoint

Record all of the following before evaluating sources:

| Field | Required statement |
|---|---|
| Peril and endpoint family | One peril and one hazard-only quantity; do not combine related perils or substitute an impact/loss endpoint |
| Geographic domain | Named global, basin, regional, or study-AOI support and exclusions |
| Time mode | Retrospective historical, as-of operational, or a separately stated paired comparison |
| Event/support | Spatial and temporal support, duration/clustering rule, units, threshold, event identity, and rate/return-period semantics |
| Physical boundary | Included processes and explicitly excluded processes (for example, still water level versus inundation) |
| Historical/climate boundary | Study period, stationarity or conditioning assumption, observing-system shifts, and scenario exclusion/scope |
| Decision boundary | Confirm that this is a design/validation draft rather than implementation authorization |

Peril-specific guardrails remain mandatory:

- **TC:** a gridded wind-footprint pilot needs an identified independent wind
  validation route; track evidence alone is insufficient.
- **Hail:** choose a regional observation-constrained target or separately
  justify global transfer; MESH, reports, satellite retrievals, and VLH
  probability are not interchangeable.
- **Flood:** retain `not ready` for extent/depth/discharge claims without an
  eligible driver-specific observed endpoint.
- **Wildfire:** do not call cross-sensor agreement independent validation until
  common algorithms, active-fire inputs, and reference data are mapped.
- **Drought:** do not treat an ERA5-family index as independent truth for an
  ERA5-family model.
- **Coastal:** begin with coastal extreme water level unless a distinct,
  licensed, datum-consistent inundation route is defined.

## 2. D3/D4 — minimum contract and source-lineage map

Before a product is proposed, define coordinate reference, time standard,
units/missingness convention, event/split identity, metadata/checksum fields,
retention boundary, and retrospective versus as-of operational policy. Then
complete one row for every source:

| Product/version and official URL | Role | Native support/latency/revision | Upstream sources and transformations | Licence/access state | Split/lineage overlap | Independence verdict | Manifest/retention fields |
|---|---|---|---|---|---|---|---|
| `<required>` | input / calibration / independent validation / diagnostic | `<required>` | `<required>` | `<required>` | `<required>` | independent / dependent / diagnostic only / unresolved | `<required>` |

An `independent` verdict requires a documented non-overlap in source
observations, calibration, transformations, and event/time/region use. When
that standard cannot be met, the source is diagnostic only. Preserve terms URL,
access date, attribution text, version, query/coverage, checksum or immutable
asset reference, and retrieval/as-of timestamp in the future manifest.

## 3. D5 — validation and uncertainty pre-registration

Pre-register the baseline comparison and each claimed result before fitting.

| Topic | Required statement |
|---|---|
| Final holdout | Event/time/area units, spatial buffer, temporal embargo, and source-lineage rule |
| Baseline and claims | Physics/statistics comparator, primary claim, and claims that are out of scope |
| Metrics | Primary and secondary metrics, units/support alignment, event/area/time weighting, and calibration versus discrimination criteria |
| Uncertainty | Block-bootstrap or other interval method, resampling unit, parameter/structural/product sensitivity, and expected coverage/abstention treatment |
| Model-selection lock | Tuning data, multiplicity rule, frozen preprocessing, and untouched final evaluation policy |
| Strata | Required regime, sensor, coverage, biome/basin/catchment, datum, or observation-quality strata |
| Tolerance and fallback | Pass/fail threshold, no-release action, simpler fallback baseline, and how an inadequate validation result is reported |
| Operational pairing | Final retrospective product versus data actually available as of each operational timestamp; treatment of revisions/reprocessing |

## 4. D6 — technical-contract checklist

The D6 proposal must resolve each item or mark it deliberately unsupported by
the pilot:

- Coordinate reference, grid identity, cell indexing, row/column ordering, and
  dtypes.
- Sparse payload cardinality, duplicate-cell operator, values/units/missingness,
  event ID/order, duration/clustering, and high-occupancy/chunk-memory limits.
- Artifact/run/validation schema versions; schema compatibility and migration
  rule; parent-manifest lineage.
- Checksum algorithm, code revision, environment-lock hash, parameters, RNG
  algorithm/seed scope, product terms/attribution, and as-of state.
- Global Context Contract boundary: name the exact accepted GF5 contract
  version and permitted variables/roles if the pilot uses shared context;
  otherwise explicitly record it as absent. No multi-peril dependence model is
  implied.
- Offline contract tests using synthetic fixtures, including an assertion that
  no dense global allocation occurs and a declared sparse fallback for
  widespread/persistent events.

## 5. D7 — baseline and stage charter

Name one cited physics/statistics baseline, the exact output it produces, its
parameters/assumptions, and its fallback behavior. Before coding, publish a
non-authorizing stage charter:

| Stage ID | Purpose | Inputs/outputs | Prerequisite decision | Owner | Manifest and test gate |
|---|---|---|---|---|---|
| `<assigned after D6>` | `<required>` | `<contract references>` | `<D2--D7>` | `<required>` | `<required>` |

Stage IDs are not inherited from a companion model and are not created merely
to fill a pipeline diagram.

## Acceptance checklist

- [x] D0 is accepted and linked.
- [x] D1 is accepted and linked: [Decision 0002](decisions/0002-global-retrospective-tc-wind-pilot-intent.md).
- [ ] Where the Global Foundation path is accepted, GF5 is linked and the
  pilot states whether it consumes or excludes the shared context contract.
- [ ] The endpoint and scope do not include exposure, vulnerability, loss, or
  out-of-scope perils.
- [ ] Every proposed source has a role and lineage verdict; terms and access
  state are explicit.
- [ ] The final evaluation is held out, support-aligned, and independent or
  explicitly diagnostic-only.
- [ ] Retrospective and as-of operational states are either separated or the
  pilot is expressly retrospective only.
- [ ] UQ, tolerance, no-release action, and fallback are pre-specified.
- [ ] Sparse/contract and reproducibility tests are specified before code.
- [ ] The owner accepts the entire D2--D7 package with an evidence-snapshot
  commit and approval reference.

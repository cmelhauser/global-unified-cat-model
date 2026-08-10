# GF4 controlled-study package request and review

Status: GF4-A accepted by Decision 0006; GF4-DP-01 requested and not acceptance-ready
Date: 2026-08-10
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Authority: [Decision 0004](decisions/0004-global-foundation-resequencing.md)
Prerequisites: GF1--GF3 must be accepted or otherwise resolved before any
data-bearing GF4 authorization

## Decision boundary

GF4 is the narrow gateway for a controlled global **research** study. It is
not a production-data decision and cannot authorize a hazard endpoint, source
for a peril model, production cache, output grid, schema, pipeline stage,
peril science, causal conclusion, or generative dependence model.

This document records two deliberately separate lanes:

| Lane | Status | What it can authorize | What it cannot authorize |
|---|---|---|---|
| GF4-A — synthetic protocol/reproducibility rehearsal | **Accepted by Decision 0006** | Synthetic/no-primary-data checks of manifest completeness, chunk/tile resource logic, blocked/purged split handling, multiplicity workflow, and no-dense-allocation safeguards | A scientific result, source promotion, terms or credential acceptance, data retrieval, cache, grid, schema, peril method, or GF5 evidence |
| GF4-DP-01 — data-bearing descriptive pilot | Requested; **not acceptance-ready** | Nothing until its complete package is accepted | Any primary-data retrieval or numerical analysis |

An acceptance of GF4-A does not resolve the data-bearing GF4-DP-01 gate.

## Review verdict

The GF1--GF3 materials are coherent as research governance, but a data-bearing
GF4 package is not yet ready because:

1. GF1 and GF2 remain proposed/unaccepted in the decision register.
2. No exact source collection/run has a recorded permitted-use conclusion,
   immutable version, full lineage DAG, or pairwise-independence verdict.
3. No `GF3-H-ID` has been pre-registered with an estimand, null, support,
   regional crosswalk, holdouts, purge, and result boundary.
4. No manifest, retention location, resource envelope, reproducibility lock,
   or independent-review plan exists for a data-bearing study.

Those are intentional gates, not omissions to bypass.

## GF4-A — synthetic protocol/reproducibility rehearsal

### Objective

Verify the **process controls**, using only synthetic inputs or existing
repository test fixtures that are demonstrably synthetic and contain no
primary data, before a future data-bearing study is proposed. It must not
estimate, report, or imply any physical relationship.

### Allowed scope (accepted by Decision 0006)

1. Check a sample manifest against the required fields in the
   [Global Context Contract](GLOBAL_CONTEXT_CONTRACT.md).
2. Exercise a documented chunk/tile resource calculation and demonstrate that
   no dense global time-by-variable-by-region or event cube is materialized.
3. Rehearse a synthetic complete-event split, temporal purge/embargo, and
   predeclared multiplicity-family workflow.
4. Produce a short reproducibility/control memo containing only synthetic
   inputs, commands, code/environment identity, expected invariants, and
   pass/fail results.

### Hard exclusions

- No external primary data, credentials, terms acceptance, downloads, or source
  selection.
- No named scientific `GF3-H-ID`, physical effect, correlation, tail result,
  validation claim, or regional finding.
- No persistent data cache, numeric output grid, machine-readable production
  schema, pipeline stage, peril code, or GF5 handoff evidence.

### Stop criteria

Stop and return a no-go result if a rehearsal would require real data, a source
choice, dense allocation, an undeclared manifest field, a post-boundary input,
or a scientific interpretation.

## GF4-DP-01 — required data-bearing package

The smallest permissible future data-bearing study is one pre-registered,
descriptive global-to-regional shared-context relationship. It is not an
all-peril atlas, global correlation matrix, peril model, or source-selection
shortcut.

Before the owner can accept GF4-DP-01, its dated package must contain all of
the following.

### 1. Scientific estimand and scope

- One stable `GF3-H-ID` with a named physical mechanism/interface; either a
  named endpoint/event system or an explicit context-only question.
- Native support, temporal anchor, finite historical period, lag/window,
  conditioning set, response/proxy verdict, null/comparator, expected sign if
  applicable, hypothesis family, and strictly descriptive intended use.
- Explicit exclusions for neighbouring peril components, causation,
  prediction, generation, and output-grid interpretation.

### 2. Exact source and access package

- Every source's publisher/distributor, product/collection/run/release,
  final-vintage/as-of cutoff, official citation, terms URL/version/review date,
  attribution, access method, and named person authorized to accept terms.
- A written permitted-use conclusion for the exact study, including
  redistribution/derivative/retention limits. Public discoverability is not a
  conclusion.
- A versioned lineage DAG and pairwise `dependent`, `unproven`, or
  `conditionally viable` verdict for every input, comparator, calibration, and
  proposed validation element.

### 3. Analysis and validation plan

- Native support, masks/QC, crosswalk-ledger version/operator order, and
  boundary/crosswalk perturbation sensitivity.
- Development-only anomaly/trend/regime/preprocessing policy, outer
  chronological/observing-era/coherent-region holds, inner development split,
  complete-event integrity, purge/embargo, and effective-block support.
- Association/tail diagnostic ladder, threshold sensitivity, multiplicity/null
  procedure, block-resampling uncertainty, stability/abstention rule, and
  result-class criteria.

### 4. Reproducibility, retention, and resource plan

- A manifest/request template, source and derived-output checksums, raw and
  derived retention locations outside Git, deletion/retention rule, code
  revision, environment lock, deterministic seed scope, and run/output hashes.
- Chunk/tile dimensions, resource envelope, interruption/resume behavior, and
  a synthetic dry-run that proves the no-dense-allocation invariant.
- Independent reproducibility review before any result can contribute to GF5.

### Mandatory data-bearing stop criteria

Do not accept or begin GF4-DP-01 if any terms, source version, provenance,
lineage, support, holdout, retention right, reproducibility control, or
effective-support requirement is unresolved. Stop if results would be framed
as causal, predictive, generative, a peril endpoint choice, independent
validation, or a production input.

## Required owner decisions

1. Resolve GF1 and GF2 in dated decision records before a data-bearing GF4
   authorization. GF3 is accepted by Decision 0005.
2. GF4-A is accepted by Decision 0006, but it does not authorize data.
3. After GF4-A, request a fully specified GF4-DP-01 package; do not infer that
   its future source choices, data access, or outputs are approved.

GF5 remains deferred until the data-bearing GF4-DP-01 disposition and any
accepted data-bearing study's results and independent reproducibility review
are complete.

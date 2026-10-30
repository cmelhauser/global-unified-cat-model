# GF4 controlled-study package request and review

Status: GF4-A accepted by Decision 0006 and its synthetic control rehearsal
passed; H01 study design accepted by Decision 0010; H01 execution held pending
a separate execution-manifest acceptance
Date: 2026-08-10
Update 2026-10-18: the status line above is as of 2026-08-10. The review plan and
independent review are complete and the owner accepted the exact H01 execution
manifest on 2026-10-04; execution is staged (Stage D, analysis, is held). See
the [manifest](GF4_DP_01_EXECUTION_MANIFEST.md).
Owner: Christopher Melhauser
AI contributor: theonlymuffinbot
Authority: [Decision 0004](decisions/0004-global-foundation-resequencing.md)
Prerequisites: Decisions 0004, 0005, 0007, and 0008 accepted before review-
package preparation; a separate owner acceptance is required before any
data-bearing GF4 authorization

## Decision boundary

GF4 is the narrow gateway for a controlled global **research** study. It is
not a production-data decision and cannot authorize a hazard endpoint, source
for a peril model, production cache, output grid, schema, pipeline stage,
peril science, causal conclusion, or generative dependence model.

This document records two deliberately separate lanes:

| Lane | Status | What it can authorize | What it cannot authorize |
|---|---|---|---|
| GF4-A — synthetic protocol/reproducibility rehearsal | **Accepted by Decision 0006; [control record passed](GF4_A_SYNTHETIC_REHEARSAL.md)** | Synthetic/no-primary-data checks of manifest completeness, chunk/tile resource logic, blocked/purged split handling, multiplicity workflow, and no-dense-allocation safeguards | A scientific result, source promotion, terms or credential acceptance, data retrieval, cache, grid, schema, peril method, or GF5 evidence |
| GF4-DP-01 — data-bearing descriptive pilot | [H01 study design](GF4_DP_01_REVIEW_PACKAGE.md) accepted with a **hard pre-execution hold** | Decision 0010 fixes the H01 design only; nothing data-bearing until the owner accepts the completed [execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) | Any primary-data retrieval, numerical analysis, source/terms conclusion, or scientific result |

An acceptance of GF4-A does not resolve the data-bearing GF4-DP-01 gate.

## Review verdict

GF1--GF3 are accepted as research governance, and Decision 0010 accepts the
design in the [H01 package](GF4_DP_01_REVIEW_PACKAGE.md). As of 2026-09-22 its
execution remained held because (items 1--3 are historical; settled since: the
basin/ocean-mask ledger was selected 2026-10-01, the terms rows were recorded and
the reviewer accepted the review plan 2026-10-03, and the manifest was accepted
2026-10-04, see the update above):

1. No exact source collection/run has a recorded permitted-use conclusion,
   immutable version, full lineage DAG, or pairwise-independence verdict.
2. The accepted `GF3-H-ID` design in H01 still lacks a complete
   execution-manifest lock. The holdouts, purge, and statistical lock are
   owner-recorded (2026-08-11 and 2026-09-22) but not independently reviewed;
   the support/crosswalk ledger remains unselected.
3. No accepted H01 execution manifest exists for a data-bearing study. The
   owner-recorded retention/resource envelope and the dated macOS ARM64
   [development environment lock](ENVIRONMENT_LOCK.md) are available, and the
   manifest's lock/code-revision binding was recorded 2026-08-24. The
   independent reviewer is named with a disclosed conflict the owner accepted
   on 2026-09-15. Source/request evidence, the per-stratum seeds, the
   configuration digest, the reviewer's acceptance of the review plan, and a
   completed review remain open.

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

### Completion record

The synthetic-only [GF4-A rehearsal record](GF4_A_SYNTHETIC_REHEARSAL.md)
passed its fixed declaration, tiled-resource, split/purge, multiplicity, and
resume controls on 2026-08-11. It records no scientific, source, account, or
H01 execution result and does not alter the data-bearing GF4-DP-01 gate.

## GF4-DP-01 — required execution manifest

The smallest permissible future data-bearing study is one pre-registered,
descriptive global-to-regional shared-context relationship. It is not an
all-peril atlas, global correlation matrix, peril model, or source-selection
shortcut.

Before the owner can authorize H01 execution, its dated
[execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) must contain all of the
following.

The [H01 access audit](GF4_DP_01_H01_ACCESS_AUDIT.md),
[lineage audit](GF4_DP_01_H01_LINEAGE_AUDIT.md), and
[pre-execution design lock](GF4_DP_01_H01_EXECUTION_DESIGN.md) are
documentation-only inputs to that manifest (incomplete when this package was written; accepted 2026-10-04). They do not settle
provider terms, credentials, exact assets, retention, execution, or any GF5
dependency.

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

### Mandatory execution stop criteria

Do not authorize or begin H01 execution if any terms, source version, provenance,
lineage, support, holdout, retention right, reproducibility control, or
effective-support requirement is unresolved. Stop if results would be framed
as causal, predictive, generative, a peril endpoint choice, independent
validation, or a production input.

## Recorded and remaining owner decisions

1. GF1 and GF2 governance are accepted in Decisions 0007 and 0008; neither
   record selects a variable, source, role, terms conclusion, or data access.
2. GF4-A is accepted by Decision 0006 and its [synthetic control record](GF4_A_SYNTHETIC_REHEARSAL.md)
   passed. Decision 0009 authorized review-package preparation, and Decision
   0010 accepts the H01 study design only; none authorizes data access or
   execution.
3. Decision 0011 permits only Christopher Melhauser's Earthdata account/terms
   review. The owner recorded H01-only OISST/ERA5 terms and retention decisions
   on 2026-08-11, the statistical pre-registration on 2026-09-22, and the
   basin/ocean-mask selection (by delegation) on 2026-10-01, and the terms rows
   on 2026-10-03, together with the WD retention re-verification and the
   Decision 0011 evidence. No owner-only evidence item remains.
4. Complete and obtain an explicit accept, revise, or decline decision for the
   [H01 execution manifest](GF4_DP_01_EXECUTION_MANIFEST.md) (done: accepted
   2026-10-04); do not infer that
   the accepted design approves terms, source access, retrieval, or outputs.

GF5 remains deferred until the data-bearing GF4-DP-01 disposition and any
accepted data-bearing study's results and independent reproducibility review
are complete.
